#!/usr/bin/env python3
"""Standalone single-file Arb (python-flint) + 50-digit mpmath.quad verifier for EP1
(Montgomery pair correlation constant C_1, arXiv:2310.01913).
Zero internal project imports; supports both Primal upper bound and Periodic Dual lower bound JSONs.
"""

import argparse
from fractions import Fraction
import hashlib
import heapq
import json
from pathlib import Path
from time import perf_counter

from flint import arb, arb_poly, ctx
from mpmath import mp


def _frac_to_arb(fr: Fraction) -> arb:
    return arb(fr.numerator) / arb(fr.denominator)


def _hermite_to_monomials_arb(c_a: list[arb]) -> list[arb]:
    m_max = len(c_a) - 1
    pi_m14 = arb.pi() ** arb(-0.25)
    poly_prev = [pi_m14]
    poly_cur = [arb(0), arb(2).sqrt() * pi_m14]
    acc = [arb(0)] * (2 * m_max + 1)
    acc[0] = c_a[0] * pi_m14
    for n in range(1, 2 * m_max + 1):
        if n % 2 == 0:
            m = n // 2
            for k, val in enumerate(poly_cur):
                acc[k] = acc[k] + c_a[m] * val
        if n < 2 * m_max:
            a1 = (arb(2) / arb(n + 1)).sqrt()
            a2 = (arb(n) / arb(n + 1)).sqrt()
            nxt = [arb(0)] + [a1 * v for v in poly_cur]
            for k, v in enumerate(poly_prev):
                nxt[k] = nxt[k] - a2 * v
            poly_prev, poly_cur = poly_cur, nxt
    return [acc[2 * k] for k in range(m_max + 1)]


def verify_primal(cert: dict, dps: int = 180, quad_check: bool = True, max_nodes: int = 40000) -> dict:
    t0 = perf_counter()
    mode = cert.get("mode", "ep1")
    assert mode in ("ep1", "ep1star", "ep2")
    alpha_cut = 2 if mode == "ep2" else 1
    sigma_f = Fraction(str(cert["sigma"]))
    B_cert_f = Fraction(str(cert["B_cert"]))
    c_f = [Fraction(str(v)) for v in cert["hermite_coeffs"]]
    m_max = len(c_f) - 1
    assert sigma_f > 0 and m_max >= 1 and m_max % 2 == 1 and c_f[-1] > 0

    ctx.dps = dps
    pi_hi = arb.pi()
    sig_hi = _frac_to_arb(sigma_f)
    c_hi = [_frac_to_arb(v) for v in c_f]
    alt_c_hi = [v if m % 2 == 0 else -v for m, v in enumerate(c_hi)]

    p_w_hi = _hermite_to_monomials_arb(c_hi)
    q_w_hi = _hermite_to_monomials_arb(alt_c_hi)
    g0_hi = p_w_hi[0]
    assert g0_hi > arb(0)

    def _int_al_exp(Va: arb, Vb: arb) -> arb:
        ea, eb = arb.exp(-Va), arb.exp(-Vb)
        Ik = ea - eb
        Va_p, Vb_p, p2 = arb(1), arb(1), arb(1)
        acc = arb(0)
        for k, qk in enumerate(q_w_hi):
            if k > 0:
                Va_p *= Va
                Vb_p *= Vb
                Ik = arb(k) * Ik + Va_p * ea - Vb_p * eb
                p2 *= arb(2)
            acc += qk * p2 * Ik
        return acc / (pi_hi * sig_hi)

    def _int_const_exp(al1: Fraction, al2: Fraction) -> arb:
        y1 = (arb(2) * pi_hi).sqrt() * sig_hi * _frac_to_arb(al1)
        y2 = (arb(2) * pi_hi).sqrt() * sig_hi * _frac_to_arb(al2)
        s2 = arb(2).sqrt()
        e1, e2 = arb.exp(-arb(0.5) * y1 * y1), arb.exp(-arb(0.5) * y2 * y2)
        J_k = (pi_hi / arb(2)).sqrt() * (arb.erf(y2 / s2) - arb.erf(y1 / s2))
        y1_p, y2_p = y1, y2
        acc = q_w_hi[0] * J_k
        for k in range(1, len(q_w_hi)):
            J_k = arb(2 * k - 1) * J_k + y1_p * e1 - y2_p * e2
            y1_p *= y1 * y1
            y2_p *= y2 * y2
            acc += q_w_hi[k] * J_k
        return arb(2) * acc / (arb(2) * pi_hi).sqrt()

    V1 = pi_hi * sig_hi * sig_hi
    rho_hi = sig_hi * q_w_hi[0] + _int_al_exp(arb(0), V1)
    if mode == "ep1star":
        V15 = pi_hi * sig_hi * sig_hi * _frac_to_arb(Fraction(9, 4))
        rho_hi = rho_hi + arb(1.5) * _int_const_exp(Fraction(1), Fraction(3, 2)) - _int_al_exp(V1, V15)
    elif mode == "ep2":
        rho_hi = rho_hi + _int_const_exp(Fraction(1), Fraction(2))

    ratio_hi = rho_hi / g0_hi
    assert ratio_hi <= _frac_to_arb(B_cert_f), f"{ratio_hi} > {B_cert_f}"

    def _tail_pos(coeffs_w: list[arb], w0: arb) -> bool:
        shifted = arb_poly(coeffs_w)(arb_poly([w0, arb(1)]))
        return all(shifted[k] > arb(0) for k in range(len(coeffs_w)))

    X_max_int = int(cert.get("X_max", 6))
    A_max_int = int(cert.get("A_max", 6))
    while not _tail_pos(p_w_hi, arb(2) * pi_hi * (_frac_to_arb(Fraction(X_max_int)) / sig_hi) ** 2):
        X_max_int += 1
        assert X_max_int <= 40
    neg_q_w_hi = [-v for v in q_w_hi]
    while not _tail_pos(neg_q_w_hi, arb(2) * pi_hi * (sig_hi * _frac_to_arb(Fraction(A_max_int))) ** 2):
        A_max_int += 1
        assert A_max_int <= 40

    quad_max_diff = None
    if quad_check:
        mp.dps = 50
        sig_m = mp.mpf(sigma_f.numerator) / sigma_f.denominator
        c_m = [mp.mpf(v.numerator) / v.denominator for v in c_f]

        def eval_s(c_vec, y):
            p0 = mp.pi ** mp.mpf("-0.25")
            p1 = mp.sqrt(2) * y * p0
            acc = c_vec[0] * p0
            for n in range(1, 2 * m_max + 1):
                if n % 2 == 0:
                    acc += c_vec[n // 2] * p1
                if n < 2 * m_max:
                    p2 = mp.sqrt(mp.mpf(2) / (n + 1)) * y * p1 - mp.sqrt(mp.mpf(n) / (n + 1)) * p0
                    p0, p1 = p1, p2
            return acc * mp.exp(-0.5 * y * y)

        alt_c_m = [v if m % 2 == 0 else -v for m, v in enumerate(c_m)]
        g_mp = lambda x: eval_s(c_m, mp.sqrt(2 * mp.pi) * x / sig_m)
        ghat_mp = lambda al: sig_m * eval_s(alt_c_m, mp.sqrt(2 * mp.pi) * sig_m * al)
        md = mp.mpf(0)
        for al_s in ["0", "0.7", "2.3"]:
            al = mp.mpf(al_s)
            md = max(md, abs(2 * mp.quad(lambda x: g_mp(x) * mp.cos(2 * mp.pi * al * x), [0, 5, 15]) - ghat_mp(al)))
        assert md < mp.mpf("1e-38"), f"quad mismatch: {md}"
        quad_max_diff = str(md)

    def _bnb(coeffs_w: list[arb], sf_f: Fraction, s_f: Fraction, e_f: Fraction):
        sf_a = _frac_to_arb(sf_f)
        p_poly = arb_poly(coeffs_w)

        def lb(af: Fraction, bf: Fraction) -> float:
            wa = arb(2) * pi_hi * ((_frac_to_arb(af) * sf_a) ** 2)
            wb = arb(2) * pi_hi * ((_frac_to_arb(bf) * sf_a) ** 2)
            wm = (wa + wb) * arb(0.5)
            wr = (wb - wa) * arb(0.5)
            return float(p_poly(arb_poly([wm, arb(1)]))(arb(0, float(wr.upper()))).lower())

        pq = []
        n_init = 256
        step = (e_f - s_f) / n_init
        for i in range(n_init):
            ai = s_f + i * step
            bi = s_f + (i + 1) * step if i + 1 < n_init else e_f
            heapq.heappush(pq, (lb(ai, bi), ai, bi))
        nodes, segs = n_init, []
        while pq:
            v, ai, bi = heapq.heappop(pq)
            if v >= 0.0:
                segs.append((ai, bi))
                while pq:
                    _, ar, br = heapq.heappop(pq)
                    segs.append((ar, br))
                break
            assert nodes < max_nodes
            mid = (ai + bi) / 2
            heapq.heappush(pq, (lb(ai, mid), ai, mid))
            heapq.heappush(pq, (lb(mid, bi), mid, bi))
            nodes += 2
        segs.sort(key=lambda x: x[0])
        assert segs[0][0] == s_f and segs[-1][1] == e_f
        for i in range(len(segs) - 1):
            assert segs[i][1] == segs[i + 1][0]
        return len(segs), nodes

    iP, nP = _bnb(p_w_hi, Fraction(1) / sigma_f, Fraction(0), Fraction(X_max_int))
    iQ, nQ = _bnb(neg_q_w_hi, sigma_f, Fraction(alpha_cut), Fraction(A_max_int))
    return {
        "type": "primal",
        "mode": mode,
        "verified": True,
        "continuity_verified": True,
        "B_cert": str(B_cert_f),
        "ratio_mid": float(ratio_hi.mid()),
        "quad_45dps_max_diff": quad_max_diff,
        "X_max": X_max_int,
        "A_max": A_max_int,
        "intervals_P": iP,
        "intervals_Q": iQ,
        "nodes_P": nP,
        "nodes_Q": nQ,
        "elapsed_s": round(perf_counter() - t0, 3),
    }


def verify_periodic_dual(cert: dict, dps: int = 50) -> dict:
    t0 = perf_counter()
    mode = cert.get("mode", "ep1")
    assert mode in ("ep1", "ep1star", "ep2")
    p = int(cert["p"])
    s = int(cert["s"])
    N = p * s
    half = N // 2
    d = Fraction(1, s)
    L_cert_f = Fraction(str(cert["L_cert"]))
    a_f = [Fraction(str(v)) for v in cert["a_values"]]
    v_f = [Fraction(str(v)) for v in cert["v_values"]]
    assert len(a_f) == half + 1 and len(v_f) == half + 1
    assert a_f[0] == 1
    if mode == "ep1":
        assert all(a_f[k] == 0 for k in range(1, s))
        assert all(v_f[k] == Fraction(k, s) for k in range(s + 1))
    elif mode == "ep1star":
        assert s % 2 == 0
        assert all(a_f[k] == 0 for k in range(1, s))
        assert all(v_f[k] == Fraction(k, s) for k in range(s + 1))
        assert all(v_f[k] >= Fraction(3, 2) - Fraction(k, s) for k in range(s + 1, 3 * s // 2))
    else:
        assert all(a_f[k] == 0 for k in range(1, 2 * s))
        assert all(v_f[k] == min(Fraction(1), Fraction(k, s)) for k in range(2 * s + 1))
    assert all(x >= 0 for x in a_f) and all(x >= 0 for x in v_f)

    ctx.dps = dps
    pi_a = arb.pi()
    w_a = [arb(1 if k in (0, half) and (k == 0 or N % 2 == 0) else 2) for k in range(half + 1)]
    a_a = [_frac_to_arb(x) for x in a_f]
    v_a = [_frac_to_arb(x) for x in v_f]
    d_a = _frac_to_arb(d)

    A0 = sum((w_a[k] * a_a[k] for k in range(half + 1)), arb(0))
    V0 = sum((w_a[k] * v_a[k] for k in range(half + 1)), arb(0))
    L_arb = (A0 + d_a * V0) / arb(p)
    assert L_arb >= _frac_to_arb(L_cert_f), f"{L_arb} < {L_cert_f}"

    min_Ar, min_Cr = float("inf"), float("inf")
    for r in range(1, half + 1):
        Ar, Vr = arb(0), arb(0)
        for k in range(half + 1):
            if a_f[k] == 0 and v_f[k] == 0:
                continue
            cs = arb.cos(arb(2) * pi_a * arb(r * k) / arb(N))
            if a_f[k] != 0:
                Ar += w_a[k] * a_a[k] * cs
            if v_f[k] != 0:
                Vr += w_a[k] * v_a[k] * cs
        s_arg = pi_a * arb(r) / arb(N)
        sinc2 = (arb.sin(s_arg) / s_arg) ** 2
        Cr = Ar + d_a * sinc2 * Vr
        assert Ar >= arb(0) and Cr >= arb(0), f"Failed at r={r}"
        min_Ar = min(min_Ar, float(Ar.lower()))
        min_Cr = min(min_Cr, float(Cr.lower()))

    return {
        "type": "periodic_dual",
        "mode": mode,
        "verified": True,
        "p": p,
        "s": s,
        "N": N,
        "L_cert": str(L_cert_f),
        "L_mid": float(L_arb.mid()),
        "min_A_r": min_Ar,
        "min_C_r": min_Cr,
        "elapsed_s": round(perf_counter() - t0, 3),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Standalone Arb verifier for EP1 certificates.")
    parser.add_argument("cert_path", type=Path)
    parser.add_argument("--no-quad", action="store_true")
    args = parser.parse_args()
    raw = json.loads(args.cert_path.read_text())
    cert = raw.get("certificate", raw)
    sha256 = hashlib.sha256(args.cert_path.read_bytes()).hexdigest()
    if "hermite_coeffs" in cert:
        res = verify_primal(cert, quad_check=not args.no_quad)
    else:
        res = verify_periodic_dual(cert)
    print(json.dumps({"sha256": sha256, "result": res}, indent=2))


if __name__ == "__main__":
    main()
