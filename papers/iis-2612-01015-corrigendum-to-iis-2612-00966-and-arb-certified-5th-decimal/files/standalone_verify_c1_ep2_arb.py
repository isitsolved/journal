#!/usr/bin/env python3
"""Standalone single-file Arb (python-flint) + 45-digit mpmath.quad verifier for EP2 certificates.
Zero internal project imports; verifies single-constant or multi-constant JSON files.
"""

import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
from time import perf_counter

import flint
from flint import arb, ctx
from mpmath import mp


def _frac_to_arb(fr: Fraction) -> arb:
    return arb(fr.numerator) / arb(fr.denominator)


def verify_single_arb(entry: dict, dps: int = 25, quad_check: bool = True) -> dict:
    t0 = perf_counter()
    ctx.dps = dps

    A_f = Fraction(entry["A"])
    kf = [Fraction(n, d) for n, d in entry["knots_num_den"]]
    cf = [Fraction(n, d) for n, d in entry["c_num_den"]]
    B_str = entry["certificate"]["B_cert"]
    x_max = float(entry["certificate"]["x_max"])

    # 1. Exact rational admissibility
    assert len(kf) == len(cf) + 1 and kf[0] == 0
    assert all(kf[j] < kf[j + 1] and Fraction(-1) <= cf[j] <= A_f for j in range(len(cf)))

    # 2. 45-digit mpmath.quad cross-audit on 3 test points
    max_quad_diff = None
    if quad_check:
        mp.dps = 45
        a_mp = [mp.mpf(f.numerator) / f.denominator for f in kf]
        c_mp = [mp.mpf(f.numerator) / f.denominator for f in cf]
        j_mp = [(a_mp[0], 1 + c_mp[0])] + [
            (a_mp[j], (c_mp[j] - c_mp[j - 1]) * mp.exp(mp.pi * a_mp[j])) for j in range(1, len(cf))
        ] + [(a_mp[-1], -c_mp[-1] * mp.exp(mp.pi * a_mp[-1]))]
        max_qd = mp.mpf(0)
        for x_val in [0, 1.3, 7.5]:
            xv = mp.mpf(str(x_val))
            g_cf = (2 / (1 - 2j * xv)) * sum(d * mp.exp(-2j * mp.pi * a * xv) for a, d in j_mp)
            integ = sum(
                c_mp[j] * mp.quad(lambda t: mp.exp((mp.pi - 2j * mp.pi * xv) * t), [a_mp[j], a_mp[j + 1]])
                for j in range(len(cf)) if c_mp[j] != 0
            )
            g_q = 2 / (1 - 2j * xv) - 2 * mp.pi * integ
            max_qd = max(max_qd, abs(g_cf - g_q))
        assert max_qd < mp.mpf("1e-40"), f"45-digit quad mismatch: {max_qd}"
        max_quad_diff = str(max_qd)

    # 3. Arb jumps & analytical tail bound
    pi_a = arb.pi()
    a_arb = [_frac_to_arb(a) for a in kf]
    c_arb = [_frac_to_arb(c) for c in cf]
    jumps = [(a_arb[0], arb(1) + c_arb[0])]
    for j in range(1, len(cf)):
        jumps.append((a_arb[j], (c_arb[j] - c_arb[j - 1]) * (pi_a * a_arb[j]).exp()))
    jumps.append((a_arb[-1], -c_arb[-1] * (pi_a * a_arb[-1]).exp()))
    jumps = [(a, d) for a, d in jumps if float(abs(d).upper()) > 0.0]

    two_pi = arb(2) * pi_a
    K0 = K1 = K2 = arb(0)
    for a_j, d_j in jumps:
        ad = abs(d_j)
        K0 += ad
        c1 = two_pi * a_j
        K1 += c1 * ad
        K2 += (c1 * c1) * ad
    half_M2 = arb("0.5") * (arb(16) * K0 + arb(8) * K1 + arb(2) * K2)

    B_arb = arb(B_str)
    X_arb = arb(str(x_max))
    tail_ub = (arb(2) * K0) / (arb(1) + arb(4) * (X_arb * X_arb)).sqrt()
    assert tail_ub < B_arb, f"Tail {float(tail_ub.upper())} >= {B_str}"

    # 4. Gap-free 2nd-order Taylor Arb branch-and-bound + explicit continuity check
    x_max_f = Fraction(str(x_max))
    n_init = max(250, int(x_max * 20))
    step = x_max_f / n_init
    stack = [(i * step, (i + 1) * step) for i in range(n_init - 1, -1, -1)]
    covered = []
    nodes = 0
    max_ub = 0.0
    min_w = Fraction(1, 10**12)

    while stack:
        u_f, v_f = stack.pop()
        nodes += 1
        m_f = (u_f + v_f) / 2
        h_f = (v_f - u_f) / 2
        m_a, h_a = _frac_to_arb(m_f), _frac_to_arb(h_f)

        s_re = s_im = sp_re = sp_im = arb(0)
        for a_j, d_j in jumps:
            if a_j == 0:
                s_re += d_j
            else:
                ang = (-two_pi * a_j) * m_a
                sa, ca = ang.sin_cos()
                s_re += d_j * ca
                s_im += d_j * sa
                w_j = (-two_pi * a_j) * d_j
                sp_re += -w_j * sa
                sp_im += w_j * ca

        denom = arb(1) + arb(4) * (m_a * m_a)
        denom2 = denom * denom
        phi_re, phi_im = arb(2) / denom, (arb(4) * m_a) / denom
        phip_re = (arb(-16) * m_a) / denom2
        phip_im = (arb(4) * (arb(1) - arb(4) * (m_a * m_a))) / denom2
        g_re = phi_re * s_re - phi_im * s_im
        g_im = phi_re * s_im + phi_im * s_re
        gp_re = (phip_re * s_re - phip_im * s_im) + (phi_re * sp_re - phi_im * sp_im)
        gp_im = (phip_re * s_im + phip_im * s_re) + (phi_re * sp_im + phi_im * sp_re)

        c0 = g_re * g_re + g_im * g_im
        c1 = arb(2) * (g_re * gp_re + g_im * gp_im)
        c2 = gp_re * gp_re + gp_im * gp_im
        qp = (c0 + c1 * h_a + c2 * (h_a * h_a)).max(arb(0))
        qm = (c0 - c1 * h_a + c2 * (h_a * h_a)).max(arb(0))
        ub_arb = qp.sqrt().max(qm.sqrt()) + half_M2 * (h_a * h_a)

        if ub_arb < B_arb:
            max_ub = max(max_ub, float(ub_arb.upper()))
            covered.append((u_f, v_f))
            continue
        assert v_f - u_f >= min_w, f"min_width reached at [{float(u_f)}, {float(v_f)}]"
        stack.append((m_f, v_f))
        stack.append((u_f, m_f))

    covered.sort(key=lambda ivl: (ivl[0], ivl[1]))
    assert covered[0][0] == 0 and covered[-1][1] >= x_max_f
    for k in range(len(covered) - 1):
        assert covered[k + 1][0] <= covered[k][1], f"Gap at {k}"

    return dict(
        A=str(A_f),
        B_cert=B_str,
        certified=True,
        continuity_verified=True,
        backend=f"python-flint {flint.__version__} (Arb)",
        tail_ub_at_xmax=float(tail_ub.upper()),
        max_ub_on_0_xmax=max_ub,
        nodes_evaluated=nodes,
        intervals_count=len(covered),
        quad_45dps_max_diff=max_quad_diff,
        elapsed_s=round(perf_counter() - t0, 2),
    )


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("cert_path", nargs="?", default="data/faze35_cmqr5_certifikaty.json")
    ap.add_argument("--no-quad", action="store_true")
    args = ap.parse_args()
    raw = Path(args.cert_path).read_bytes()
    data = json.loads(raw)
    sha = hashlib.sha256(raw).hexdigest()
    entries = data if isinstance(data, list) else [data]
    results = [verify_single_arb(e, quad_check=not args.no_quad) for e in entries]
    print(json.dumps({"sha256": sha, "results": results}, indent=2))


if __name__ == "__main__":
    main()
