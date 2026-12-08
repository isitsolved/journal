#!/usr/bin/env python3
"""Standalone single-file Arb (python-flint) + 50-digit mpmath.quad verifier
for C(A) (EP1) C^2 cubic B-spline lower bound certificates.
Zero internal project imports.
"""

import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
from time import perf_counter

from flint import arb, arb_poly, ctx
from mpmath import mp


def _frac_to_arb(fr: Fraction) -> arb:
    return arb(fr.numerator) / arb(fr.denominator)


def _cubic_poly_on_knot_interval(c_a: list[arb], n_neg: int, n_pos: int, k: int, h_a: arb) -> arb_poly:
    inv6 = arb(1) / arb(6)
    half = arb(0.5)
    b_s = [
        [inv6, -half, half, -inv6],
        [arb(2) / arb(3), arb(0), -arb(1), half],
        [inv6, half, half, -half],
        [arb(0), arb(0), arb(0), inv6],
    ]
    coeffs_s = [arb(0)] * 4
    for idx_d, d_val in enumerate([1, 0, -1, -2]):
        j = k - d_val
        if -n_neg <= j <= n_pos:
            cj = c_a[j + n_neg]
            for r in range(4):
                coeffs_s[r] += cj * b_s[idx_d][r]
    return arb_poly(coeffs_s)(arb_poly([-arb(k), arb(1) / h_a]))


def _int_poly_exp_pi(p: arb_poly, a: arb, b: arb) -> arb:
    pi_a = arb.pi()
    deg = p.degree()
    if deg < 0:
        return arb(0)
    anti_coeffs = [arb(0)] * (deg + 1)
    for d in range(deg + 1):
        cd = p[d]
        if cd == 0:
            continue
        term = cd / pi_a
        for r in range(d + 1):
            anti_coeffs[d - r] += term
            if r < d:
                term = -term * arb(d - r) / pi_a
    anti_p = arb_poly(anti_coeffs)
    return arb.exp(pi_a * b) * anti_p(b) - arb.exp(pi_a * a) * anti_p(a)


def verify_cert(cert: dict, dps: int = 50, quad_check: bool = True, tol_x: float | None = None) -> dict:
    t0 = perf_counter()
    assert cert["type"] == "ep1_primal_bspline"
    A_f = Fraction(str(cert["A"]))
    L_cert_f = Fraction(str(cert["L_cert"]))
    n_neg = int(cert["n_neg"])
    n_pos = int(cert["n_pos"])
    h_f = Fraction(str(cert["h"]))
    if tol_x is None:
        tol_x = 5e-6 if h_f <= Fraction(1, 80) else 2e-5
    X_max = int(cert["X_max"])
    c_f = [Fraction(str(v)) for v in cert["c"]]
    assert len(c_f) == n_neg + n_pos + 1

    ctx.dps = dps
    pi_a = arb.pi()
    two_pi = arb(2) * pi_a
    A_a = _frac_to_arb(A_f)
    h_a = _frac_to_arb(h_f)
    c_a = [_frac_to_arb(v) for v in c_f]

    num_lb = arb(0)
    for k in range(-(n_neg + 2), 0):
        poly_k = _cubic_poly_on_knot_interval(c_a, n_neg, n_pos, k, h_a)
        num_lb += _int_poly_exp_pi(poly_k, arb(k) * h_a, arb(k + 1) * h_a)

    def _pos_interval_lb(poly_k: arb_poly, a_val: arb, b_val: arb, depth: int = 0) -> arb:
        mid = arb(0.5) * (a_val + b_val)
        rad = arb(0.5) * (b_val - a_val)
        rng = poly_k(arb_poly([mid, arb(1)]))(arb(0, float(rad.upper())))
        if float(rng.lower()) >= 0.0:
            return -A_a * _int_poly_exp_pi(poly_k, a_val, b_val)
        if float(rng.upper()) <= 0.0:
            return _int_poly_exp_pi(poly_k, a_val, b_val)
        if depth >= 16:
            m_abs = max(abs(float(rng.lower())), abs(float(rng.upper())))
            int_exp = (arb.exp(pi_a * b_val) - arb.exp(pi_a * a_val)) / pi_a
            return -max(arb(1), A_a) * arb(m_abs) * int_exp
        return _pos_interval_lb(poly_k, a_val, mid, depth + 1) + _pos_interval_lb(poly_k, mid, b_val, depth + 1)

    for k in range(0, n_pos + 2):
        poly_k = _cubic_poly_on_knot_interval(c_a, n_neg, n_pos, k, h_a)
        num_lb += _pos_interval_lb(poly_k, arb(k) * h_a, arb(k + 1) * h_a)

    m_a = [arb(j) * h_a for j in range(-n_neg, n_pos + 1)]
    two_pi_m = [two_pi * mj for mj in m_a]
    sum_abs_c = sum((abs(cj) for cj in c_a), arb(0))

    def _eval_F_and_Fp_bound(x: arb, is_ball: bool = False) -> tuple[arb, arb]:
        z = pi_a * h_a * x
        if float(abs(z).upper()) < 0.25:
            s_val = arb(1)
            ds_dz = arb(0)
            z2 = z * z
            term = arb(1)
            for n in range(1, 10):
                term = -term * z2 / arb((2 * n) * (2 * n + 1))
                s_val += term
                if not is_ball:
                    ds_dz += arb(2 * n) * term / z
            if is_ball:
                ds_dz = arb(0, float((abs(z) / arb(3)).upper()))
            S_x = h_a * (s_val ** 4)
            Sp_x = arb(4) * h_a * (s_val ** 3) * ds_dz * (pi_a * h_a)
        else:
            sz, cz = z.sin_cos()
            sinc_z = sz / z
            S_x = h_a * (sinc_z ** 4)
            dsinc_dz = (z * cz - sz) / (z * z)
            Sp_x = arb(4) * h_a * (sinc_z ** 3) * dsinc_dz * (pi_a * h_a)

        sig_re, sig_im = arb(0), arb(0)
        sigp_re, sigp_im = arb(0), arb(0)
        for j in range(len(c_a)):
            ang = two_pi_m[j] * x
            sa, ca = ang.sin_cos()
            cj = c_a[j]
            sig_re += cj * ca
            sig_im += cj * sa
            if is_ball:
                wj = cj * two_pi_m[j]
                sigp_re -= wj * sa
                sigp_im += wj * ca
        sig_re_u = arb(abs(sig_re).upper())
        sig_im_u = arb(abs(sig_im).upper())
        F_abs = arb(abs(S_x).upper()) * (sig_re_u * sig_re_u + sig_im_u * sig_im_u).sqrt()
        if not is_ball:
            return F_abs, arb(0)
        Fp_re = Sp_x * sig_re + S_x * sigp_re
        Fp_im = Sp_x * sig_im + S_x * sigp_im
        fp_re_u = arb(abs(Fp_re).upper())
        fp_im_u = arb(abs(Fp_im).upper())
        Fp_abs = (fp_re_u * fp_re_u + fp_im_u * fp_im_u).sqrt()
        return F_abs, Fp_abs

    def _integrate_absF(a: arb, b: arb, tol_local: float, depth: int = 0) -> arb:
        w = b - a
        mid = arb(0.5) * (a + b)
        F_mid, _ = _eval_F_and_Fp_bound(mid, is_ball=False)
        _, Fp_ball = _eval_F_and_Fp_bound(arb(float(mid.mid()), float((arb(0.5) * w).upper())), is_ball=True)
        err = arb(0.25) * w * w * Fp_ball
        ub = w * F_mid + err
        if float(err.upper()) > tol_local * float(w.lower()) and depth < 13 and float(w.lower()) > 1e-4:
            return _integrate_absF(a, mid, tol_local, depth + 1) + _integrate_absF(mid, b, tol_local, depth + 1)
        return ub

    L1_half_ub = arb(0)
    x_cur = 0.0
    while x_cur < X_max:
        if x_cur < 12.0:
            step, tl = 0.25, tol_x
        elif x_cur < 40.0:
            step, tl = 1.0, tol_x * 0.2
        elif x_cur < 160.0:
            step, tl = 1.0, tol_x * 0.05
        else:
            step, tl = 5.0, tol_x * 0.01
        x_nxt = min(float(X_max), x_cur + step)
        L1_half_ub += _integrate_absF(arb(x_cur), arb(x_nxt), tl)
        x_cur = x_nxt

    pad_c = [arb(0)] * 4 + c_a + [arb(0)] * 4
    d1 = [pad_c[i + 1] - pad_c[i] for i in range(len(pad_c) - 1)]
    d2 = [d1[i + 1] - d1[i] for i in range(len(d1) - 1)]
    d3 = [d2[i + 1] - d2[i] for i in range(len(d2) - 1)]
    d4 = [d3[i + 1] - d3[i] for i in range(len(d3) - 1)]
    sum_abs_d4 = sum((abs(v) for v in d4), arb(0))
    tail_d4_half = sum_abs_d4 / (arb(48) * (pi_a ** 4) * (h_a ** 3) * (arb(X_max) ** 3))
    tail_c_half = (h_a * sum_abs_c) / (arb(3) * ((pi_a * h_a) ** 4) * (arb(X_max) ** 3))
    tail_half_ub = tail_d4_half if float(tail_d4_half.upper()) < float(tail_c_half.upper()) else tail_c_half
    L1_ub = arb(2) * (L1_half_ub + tail_half_ub)
    C_lb = (two_pi * num_lb) / L1_ub
    assert C_lb >= _frac_to_arb(L_cert_f), f"C_lb={C_lb} < L_cert={L_cert_f}"

    quad_diff = None
    if quad_check:
        mp.dps = 50
        h_m = mp.mpf(h_f.numerator) / h_f.denominator

        def b3_mp(u):
            au = abs(u)
            if au >= 2:
                return mp.mpf(0)
            if au >= 1:
                return ((2 - au) ** 3) / 6
            return mp.mpf(2) / 3 - au * au + mp.mpf(0.5) * (au ** 3)

        md = mp.mpf(0)
        for x_s in ["0.7", "3.1"]:
            xv = mp.mpf(x_s)
            z = mp.pi * h_m * xv
            kern_exact = h_m * ((mp.sin(z) / z) ** 4)
            q_kern = mp.quad(lambda t: b3_mp(t / h_m) * mp.exp(2j * mp.pi * xv * t), [-2 * h_m, -h_m, 0, h_m, 2 * h_m])
            md = max(md, abs(q_kern - kern_exact))
        assert md < mp.mpf("1e-42"), f"50-digit B-spline FT mismatch: {md}"
        quad_diff = str(md)

    return {
        "verified": True,
        "A": str(A_f),
        "L_cert": str(L_cert_f),
        "C_lb_lower": float(C_lb.lower()),
        "C_lb_mid": float(C_lb.mid()),
        "L1_ub": float(L1_ub.upper()),
        "tail_ub": float(arb(2) * tail_half_ub),
        "quad_diff": quad_diff,
        "elapsed_s": round(perf_counter() - t0, 3),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Standalone Arb verifier for C(A) cubic B-spline lower bounds.")
    parser.add_argument("cert_path", type=Path)
    parser.add_argument("--no-quad", action="store_true")
    args = parser.parse_args()
    cert = json.loads(args.cert_path.read_text())
    sha256 = hashlib.sha256(args.cert_path.read_bytes()).hexdigest()
    res = verify_cert(cert, quad_check=not args.no_quad)
    print(json.dumps({"sha256": sha256, "result": res}, indent=2))


if __name__ == "__main__":
    main()
