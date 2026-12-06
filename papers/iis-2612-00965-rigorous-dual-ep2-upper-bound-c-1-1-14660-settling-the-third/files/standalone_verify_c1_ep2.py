#!/usr/bin/env python3
"""Standalone 100% rigorous interval-arithmetic verifier for EP2 upper bounds on C(A).
Zero internal project imports; depends only on Python stdlib and mpmath.
"""

import argparse
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
import hashlib
import json
from pathlib import Path
from time import perf_counter

from mpmath import iv, mp


def _frac_to_iv(fr: Fraction):
    return iv.mpf(fr.numerator) / iv.mpf(fr.denominator)


def _build_jumps(kf, cf):
    a_iv = [_frac_to_iv(a) for a in kf]
    c_iv = [_frac_to_iv(c) for c in cf]
    jumps = [(a_iv[0], iv.mpf(1) + c_iv[0])]
    for j in range(1, len(cf)):
        jumps.append((a_iv[j], (c_iv[j] - c_iv[j - 1]) * iv.exp(iv.pi * a_iv[j])))
    jumps.append((a_iv[-1], -c_iv[-1] * iv.exp(iv.pi * a_iv[-1])))
    return [(a, d) for a, d in jumps if not (d.a == 0 and d.b == 0)]


def _eval_g_gp_iv(x_iv, jumps):
    two_pi = iv.mpf(2) * iv.pi
    s_re = s_im = sp_re = sp_im = iv.mpf(0)
    for a_j, d_j in jumps:
        if a_j.a == 0 and a_j.b == 0:
            s_re += d_j
        else:
            ang = (-two_pi * a_j) * x_iv
            ca, sa = iv.cos(ang), iv.sin(ang)
            s_re += d_j * ca
            s_im += d_j * sa
            w_j = (-two_pi * a_j) * d_j
            sp_re += -w_j * sa
            sp_im += w_j * ca
    denom = iv.mpf(1) + iv.mpf(4) * (x_iv ** 2)
    denom2 = denom ** 2
    phi_re, phi_im = iv.mpf(2) / denom, (iv.mpf(4) * x_iv) / denom
    phip_re = (iv.mpf(-16) * x_iv) / denom2
    phip_im = (iv.mpf(4) * (iv.mpf(1) - iv.mpf(4) * (x_iv ** 2))) / denom2
    g_re = phi_re * s_re - phi_im * s_im
    g_im = phi_re * s_im + phi_im * s_re
    gp_re = (phip_re * s_re - phip_im * s_im) + (phi_re * sp_re - phi_im * sp_im)
    gp_im = (phip_re * s_im + phip_im * s_re) + (phi_re * sp_im + phi_im * sp_re)
    return g_re, g_im, gp_re, gp_im


def _m2_and_k0(jumps):
    two_pi = iv.mpf(2) * iv.pi
    K0 = K1 = K2 = iv.mpf(0)
    for a_j, d_j in jumps:
        ad = abs(d_j)
        K0 += ad
        c1 = two_pi * a_j
        K1 += c1 * ad
        K2 += (c1 * c1) * ad
    return iv.mpf(16) * K0 + iv.mpf(8) * K1 + iv.mpf(2) * K2, K0


def _worker_batch(args):
    kf, cf, B_target_str, dps, slabs_str = args
    iv.dps = dps
    mp.dps = dps
    jumps = _build_jumps(kf, cf)
    M2_iv, _ = _m2_and_k0(jumps)
    B_target = mp.mpf(B_target_str)
    mw = mp.mpf("1e-12")
    stack = [(mp.mpf(u_s), mp.mpf(v_s)) for u_s, v_s in reversed(slabs_str)]
    covered = []
    nodes = 0
    max_ub = mp.mpf(0)
    while stack:
        u, v = stack.pop()
        nodes += 1
        m = (u + v) / 2
        h = iv.mpf((v - u) / 2)
        g_re, g_im, gp_re, gp_im = _eval_g_gp_iv(iv.mpf(m), jumps)
        c0 = g_re ** 2 + g_im ** 2
        c1 = iv.mpf(2) * (g_re * gp_re + g_im * gp_im)
        c2 = gp_re ** 2 + gp_im ** 2
        qp = c0 + c1 * h + c2 * (h ** 2)
        qm = c0 - c1 * h + c2 * (h ** 2)
        if qp.a < 0:
            qp = iv.mpf([0, qp.b])
        if qm.a < 0:
            qm = iv.mpf([0, qm.b])
        ub = max(mp.mpf(iv.sqrt(qp).b), mp.mpf(iv.sqrt(qm).b)) + mp.mpf((iv.mpf("0.5") * M2_iv * (h ** 2)).b)
        if ub < B_target:
            if ub > max_ub:
                max_ub = ub
            covered.append((str(u), str(v)))
            continue
        if v - u < mw:
            raise RuntimeError(f"min_width reached at [{float(u)}, {float(v)}] with ub={float(ub)}")
        stack.append((m, v))
        stack.append((u, m))
    return nodes, str(max_ub), covered


def verify_certificate(cert_path, B_override=None, workers=4, dps=20, quad_check=True):
    t0 = perf_counter()
    raw = Path(cert_path).read_bytes()
    data = json.loads(raw)
    sha = hashlib.sha256(raw).hexdigest()
    A = Fraction(data["A"])
    kf = [Fraction(n, d) for n, d in data["knots_num_den"]]
    cf = [Fraction(n, d) for n, d in data["c_num_den"]]
    B_str = B_override or data["certificate"]["B_cert"]
    x_max = float(data["certificate"]["x_max"])

    # (a) Exact rational admissibility
    assert len(kf) == len(cf) + 1 and kf[0] == 0
    assert all(kf[j] < kf[j + 1] and Fraction(-1) <= cf[j] <= A for j in range(len(cf)))

    # (b) 45-digit cross-check vs mpmath.quad on 5 points
    max_quad_diff = None
    if quad_check:
        mp.dps = 45
        a_mp = [mp.mpf(f.numerator) / f.denominator for f in kf]
        c_mp = [mp.mpf(f.numerator) / f.denominator for f in cf]
        j_mp = [(a_mp[0], 1 + c_mp[0])] + [
            (a_mp[j], (c_mp[j] - c_mp[j - 1]) * mp.exp(mp.pi * a_mp[j])) for j in range(1, len(cf))
        ] + [(a_mp[-1], -c_mp[-1] * mp.exp(mp.pi * a_mp[-1]))]
        max_qd = mp.mpf(0)
        for x_val in [0, 0.5, 2.1, 7.5, 25.0]:
            xv = mp.mpf(str(x_val))
            g_cf = (2 / (1 - 2j * xv)) * sum(d * mp.exp(-2j * mp.pi * a * xv) for a, d in j_mp)
            integ = sum(
                c_mp[j] * mp.quad(lambda t: mp.exp((mp.pi - 2j * mp.pi * xv) * t), [a_mp[j], a_mp[j + 1]])
                for j in range(len(cf)) if c_mp[j] != 0
            )
            g_q = 2 / (1 - 2j * xv) - 2 * mp.pi * integ
            max_qd = max(max_qd, abs(g_cf - g_q))
        assert max_qd < mp.mpf("1e-35"), f"quad mismatch: {max_qd}"
        max_quad_diff = str(max_qd)

    # (c) Analytical interval tail bound for |x| >= x_max
    iv.dps = dps
    mp.dps = dps
    jumps = _build_jumps(kf, cf)
    _, K0_iv = _m2_and_k0(jumps)
    X_iv = iv.mpf(str(x_max))
    B_iv = iv.mpf(B_str)
    tail_ub = (iv.mpf(2) * K0_iv) / iv.sqrt(iv.mpf(1) + iv.mpf(4) * (X_iv ** 2))
    assert tail_ub.b < B_iv.a, f"tail_ub {float(tail_ub.b)} >= {B_str}"

    # (d) Gap-free interval B&B + explicit continuity check on [0, x_max]
    x_m = mp.mpf(str(x_max))
    n_init = max(250, int(x_max * 20))
    step = x_m / n_init
    slabs = [(str(mp.mpf(i) * step), str(mp.mpf(i + 1) * step)) for i in range(n_init)]
    slabs[-1] = (slabs[-1][0], str(x_m))
    batches = [slabs[i : i + 8] for i in range(0, len(slabs), 8)]
    B_target_str = str(mp.mpf(B_iv.a))
    tasks = [(kf, cf, B_target_str, dps, b) for b in batches]
    if workers > 1:
        with ProcessPoolExecutor(workers) as pool:
            parts = list(pool.map(_worker_batch, tasks))
    else:
        parts = [_worker_batch(t) for t in tasks]

    nodes = sum(p[0] for p in parts)
    max_ub = max(mp.mpf(p[1]) for p in parts)
    intervals = sorted(((mp.mpf(u), mp.mpf(v)) for p in parts for u, v in p[2]), key=lambda ivl: (ivl[0], ivl[1]))
    assert len(intervals) > 0 and intervals[0][0] == mp.mpf(0), "Cover does not start at 0"
    for k in range(len(intervals) - 1):
        assert intervals[k + 1][0] <= intervals[k][1], f"Gap at index {k}: {intervals[k]} -> {intervals[k+1]}"
    assert intervals[-1][1] >= x_m, f"Cover ends at {intervals[-1][1]} < {x_m}"

    return dict(
        certified=True,
        sha256=sha,
        A=str(A),
        B_cert=B_str,
        x_max=x_max,
        tail_ub_at_xmax=float(tail_ub.b),
        max_ub_on_0_xmax=float(max_ub),
        nodes_evaluated=nodes,
        intervals_count=len(intervals),
        continuity_verified=True,
        quad_45dps_max_diff=max_quad_diff,
        elapsed_s=round(perf_counter() - t0, 2),
    )


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("cert_path", nargs="?", default="data/faze34_c1_ep2_certifikat.json")
    ap.add_argument("--B", default=None)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--no-quad", action="store_true")
    args = ap.parse_args()
    print(json.dumps(verify_certificate(args.cert_path, B_override=args.B, workers=args.workers, quad_check=not args.no_quad), indent=2))
