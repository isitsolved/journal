#!/usr/bin/env python3
"""Zero-import 50-digit closed-form Arb + mpmath.quad standalone verifier
for Zhao (arXiv:2503.15832v2 Theorems 7-8, arXiv:2508.13301v2 eq. 10) certificates.
"""

import argparse
from fractions import Fraction
import json
from time import perf_counter

from flint import arb, ctx
from mpmath import mp


def _frac_to_arb(fr: Fraction) -> arb:
    return arb(fr.numerator) / arb(fr.denominator)


def _poly_trig_coeffs_arb(
    t0_a: arb,
    even_factors_a: list[list[arb]],
    odd_factors_a: list[list[arb]],
) -> tuple[arb, dict[int, tuple[arb, arb, arb, arb]]]:
    pi_a = arb.pi()
    lam = arb(1) / ((arb(2) * pi_a * t0_a) ** 2)
    coeffs: dict[int, list[arb]] = {}

    def _add(k: int, idx: int, val: arb) -> None:
        if k not in coeffs:
            coeffs[k] = [arb(0), arb(0), arb(0), arb(0)]
        coeffs[k][idx] += val

    f0 = arb(0)
    for vec in even_factors_a:
        K_e = len(vec)
        for k1 in range(1, K_e + 1):
            m1 = 2 * k1 - 1
            w1 = arb(m1) * pi_a
            f0 += arb("0.5") * vec[k1 - 1] * vec[k1 - 1] * (arb(1) - lam * w1 * w1)
            for k2 in range(1, K_e + 1):
                m2 = 2 * k2 - 1
                w2 = arb(m2) * pi_a
                ckl = vec[k1 - 1] * vec[k2 - 1]
                lp = lam * w1 * w2
                c_minus = arb("0.5") * ckl * (arb(1) - lp)
                c_plus = arb("0.5") * ckl * (arb(1) + lp)
                if m1 == m2:
                    _add(m2, 0, c_minus)
                    _add(m2, 1, -c_minus)
                else:
                    denom_m = arb(m1 - m2) * pi_a
                    sgn = arb(1) if ((k1 - k2) % 2 == 0) else arb(-1)
                    _add(m1, 2, -c_minus * sgn / denom_m)
                    _add(m2, 2, c_minus * sgn / denom_m)
                denom_p = arb(m1 + m2) * pi_a
                sgn_p = arb(1) if ((k1 + k2 - 1) % 2 == 0) else arb(-1)
                _add(m1, 2, -c_plus * sgn_p / denom_p)
                _add(m2, 2, -c_plus * sgn_p / denom_p)

    for vec in odd_factors_a:
        K_o = len(vec)
        for k1 in range(1, K_o + 1):
            m1 = 2 * k1
            w1 = arb(m1) * pi_a
            f0 += arb("0.5") * vec[k1 - 1] * vec[k1 - 1] * (arb(1) - lam * w1 * w1)
            for k2 in range(1, K_o + 1):
                m2 = 2 * k2
                w2 = arb(m2) * pi_a
                ckl = vec[k1 - 1] * vec[k2 - 1]
                lp = lam * w1 * w2
                c_minus = arb("0.5") * ckl * (arb(1) - lp)
                c_plus = arb("0.5") * ckl * (arb(1) + lp)
                if m1 == m2:
                    _add(m2, 0, c_minus)
                    _add(m2, 1, -c_minus)
                else:
                    denom_m = arb(m1 - m2) * pi_a
                    sgn = arb(1) if ((k1 - k2) % 2 == 0) else arb(-1)
                    _add(m1, 2, -c_minus * sgn / denom_m)
                    _add(m2, 2, c_minus * sgn / denom_m)
                denom_p = arb(m1 + m2) * pi_a
                sgn_p = arb(1) if ((k1 + k2) % 2 == 0) else arb(-1)
                _add(m1, 2, c_plus * sgn_p / denom_p)
                _add(m2, 2, c_plus * sgn_p / denom_p)

    return f0, {k: tuple(v) for k, v in coeffs.items()}


def _int_u_poly_trig(p: int, m: int, is_sin: bool) -> arb:
    if m == 0:
        return arb(0) if is_sin else arb(1) / arb(p + 1)
    w = arb(m) * arb.pi()
    sgn = arb(1) if (m % 2 == 0) else arb(-1)
    ic = arb(0)
    is_ = (arb(1) - sgn) / w
    for k in range(1, p + 1):
        ic, is_ = -(arb(k) / w) * is_, -sgn / w + (arb(k) / w) * ic
    return is_ if is_sin else ic


def verify_cert_arb(cert: dict, dps: int = 50, quad_check: bool = True) -> dict:
    t_start = perf_counter()
    assert cert["type"] == "zhao_autocorr_sdp"
    t0_f = Fraction(str(cert["t0"]))
    assert t0_f > Fraction(1, 2)
    C_cert_f = Fraction(str(cert["C_cert"]))

    even_f = [[Fraction(str(v)) for v in vec] for vec in cert.get("even_factors", [])]
    odd_f = [[Fraction(str(v)) for v in vec] for vec in cert.get("odd_factors", [])]
    assert even_f or odd_f

    ctx.dps = dps
    t0_a = _frac_to_arb(t0_f)
    even_a = [[_frac_to_arb(v) for v in vec] for vec in even_f]
    odd_a = [[_frac_to_arb(v) for v in vec] for vec in odd_f]

    f0_a, coeffs = _poly_trig_coeffs_arb(t0_a, even_a, odd_a)
    assert f0_a > 0, f"F_raw(0)={f0_a} <= 0"
    f0_from_c = sum((v[0] for v in coeffs.values()), arb(0))
    assert abs(f0_a - f0_from_c) < arb("1e-42")

    keys = sorted(coeffs.keys())
    int_u_fraw2 = arb(0)
    for k1 in keys:
        a1, b1, c1, d1 = coeffs[k1]
        for k2 in keys:
            a2, b2, c2, d2 = coeffs[k2]
            p1p2 = (a1 * a2, a1 * b2 + b1 * a2, b1 * b2)
            q1q2 = (c1 * c2, c1 * d2 + d1 * c2, d1 * d2)
            q1p2 = (c1 * a2, c1 * b2 + d1 * a2, d1 * b2)
            p1q2 = (a1 * c2, a1 * d2 + b1 * c2, b1 * d2)
            dm = abs(k1 - k2)
            dp = k1 + k2
            sgn_sin_dm = arb(1) if k1 >= k2 else arb(-1)
            for deg_idx, u_pow in enumerate([1, 2, 3]):
                c_dm = arb("0.5") * (p1p2[deg_idx] + q1q2[deg_idx])
                c_dp = arb("0.5") * (p1p2[deg_idx] - q1q2[deg_idx])
                s_dm = arb("0.5") * (q1p2[deg_idx] - p1q2[deg_idx]) * sgn_sin_dm
                s_dp = arb("0.5") * (q1p2[deg_idx] + p1q2[deg_idx])
                if c_dm != 0:
                    int_u_fraw2 += c_dm * _int_u_poly_trig(u_pow, dm, False)
                if c_dp != 0:
                    int_u_fraw2 += c_dp * _int_u_poly_trig(u_pow, dp, False)
                if s_dm != 0 and dm != 0:
                    int_u_fraw2 += s_dm * _int_u_poly_trig(u_pow, dm, True)
                if s_dp != 0 and dp != 0:
                    int_u_fraw2 += s_dp * _int_u_poly_trig(u_pow, dp, True)

    sig2_a = arb(2) * int_u_fraw2 / (f0_a * f0_a)
    c_prop_a = (arb(2) * t0_a) ** 2 * sig2_a
    assert c_prop_a <= _frac_to_arb(C_cert_f), f"C_prop={c_prop_a} > C_cert={C_cert_f}"

    pi_a = arb.pi()
    g0_sq = arb(0)
    for vec in even_a:
        s_g = arb(0)
        for k in range(1, len(vec) + 1):
            sgn = arb(1) if ((k - 1) % 2 == 0) else arb(-1)
            s_g += vec[k - 1] * arb(2) * sgn / (arb(2 * k - 1) * pi_a)
        g0_sq += s_g * s_g
    f_hat_0_a = g0_sq / f0_a

    quad_diff = None
    if quad_check:
        mp.dps = 50
        t0_m = mp.mpf(t0_f.numerator) / t0_f.denominator
        lam_m = 1 / ((2 * mp.pi * t0_m) ** 2)
        even_m = [[mp.mpf(v.numerator) / v.denominator for v in vec] for vec in even_f]
        odd_m = [[mp.mpf(v.numerator) / v.denominator for v in vec] for vec in odd_f]

        def _fraw_mp(u_m):
            acc = mp.mpf(0)
            for vec in even_m:
                we = [(2 * k - 1) * mp.pi for k in range(1, len(vec) + 1)]
                acc += mp.quad(
                    lambda x: sum(vec[k] * mp.cos(we[k] * x) for k in range(len(vec)))
                    * sum(vec[k] * mp.cos(we[k] * (x + u_m)) for k in range(len(vec)))
                    - lam_m
                    * sum(-vec[k] * we[k] * mp.sin(we[k] * x) for k in range(len(vec)))
                    * sum(-vec[k] * we[k] * mp.sin(we[k] * (x + u_m)) for k in range(len(vec))),
                    [mp.mpf("-0.5"), mp.mpf("0.5") - u_m],
                )
            for vec in odd_m:
                wo = [2 * k * mp.pi for k in range(1, len(vec) + 1)]
                acc += mp.quad(
                    lambda x: sum(vec[k] * mp.sin(wo[k] * x) for k in range(len(vec)))
                    * sum(vec[k] * mp.sin(wo[k] * (x + u_m)) for k in range(len(vec)))
                    - lam_m
                    * sum(vec[k] * wo[k] * mp.cos(wo[k] * x) for k in range(len(vec)))
                    * sum(vec[k] * wo[k] * mp.cos(wo[k] * (x + u_m)) for k in range(len(vec))),
                    [mp.mpf("-0.5"), mp.mpf("0.5") - u_m],
                )
            return acc

        f0_m = mp.mpf(f0_a.mid().str(60, radius=False))
        md = mp.mpf(0)
        for u_s in ["0.25", "0.7"]:
            uv = mp.mpf(u_s)
            cf_val = mp.mpf(0)
            for k, (ak, bk, ck, dk) in coeffs.items():
                cf_val += (
                    mp.mpf(ak.mid().str(60, radius=False))
                    + mp.mpf(bk.mid().str(60, radius=False)) * uv
                ) * mp.cos(k * mp.pi * uv) + (
                    mp.mpf(ck.mid().str(60, radius=False))
                    + mp.mpf(dk.mid().str(60, radius=False)) * uv
                ) * mp.sin(k * mp.pi * uv)
            md = max(md, abs(_fraw_mp(uv) - cf_val))

        def _f_closed_mp(uv):
            cf_val = mp.mpf(0)
            for k, (ak, bk, ck, dk) in coeffs.items():
                cf_val += (
                    mp.mpf(ak.mid().str(60, radius=False))
                    + mp.mpf(bk.mid().str(60, radius=False)) * uv
                ) * mp.cos(k * mp.pi * uv) + (
                    mp.mpf(ck.mid().str(60, radius=False))
                    + mp.mpf(dk.mid().str(60, radius=False)) * uv
                ) * mp.sin(k * mp.pi * uv)
            return cf_val

        c_quad = (2 * t0_m) ** 2 * mp.quad(lambda u: 2 * u * (_f_closed_mp(u) / f0_m) ** 2, [0, 1])
        md = max(md, abs(c_quad - mp.mpf(c_prop_a.mid().str(60, radius=False))))
        assert md < mp.mpf("1e-45"), f"50-digit quad mismatch: {md}"
        quad_diff = str(md)

    res = {
        "verified": True,
        "algebraic_sign_verified": True,
        "theorem": cert.get("theorem", "thm7"),
        "t0": str(t0_f),
        "C_cert": str(C_cert_f),
        "C_prop_ub": float(c_prop_a.upper()),
        "C_over_4_ub": float((c_prop_a / arb(4)).upper()),
        "F_raw_0_lb": float(f0_a.lower()),
        "F_hat_0": float(f_hat_0_a.mid()),
        "quad_diff": quad_diff,
        "elapsed_s": round(perf_counter() - t_start, 3),
    }

    if "beta" in cert and "P_cert" in cert:
        beta_f = Fraction(str(cert["beta"]))
        P_cert_f = Fraction(str(cert["P_cert"]))
        assert t0_f <= beta_f
        beta_a = _frac_to_arb(beta_f)
        if cert.get("theorem") == "thm8":
            x_a = t0_a * f_hat_0_a / beta_a
            assert arb(1) - x_a / arb(2) > 0
            den_a = arb(1) - x_a + arb(2) * (t0_a / beta_a) ** 2 * sig2_a
            p_a = (arb(1) - x_a / arb(2)) ** 2 / den_a
        else:
            p_a = arb(1) / (arb(1) + c_prop_a / (arb(4) * beta_a * beta_a))
        assert p_a >= _frac_to_arb(P_cert_f)
        res["beta"] = str(beta_f)
        res["P_cert"] = str(P_cert_f)
        res["P_lb"] = float(p_a.lower())

    return res


def main():
    parser = argparse.ArgumentParser(description="Standalone 50-digit Arb verifier for Zhao positivity certificates.")
    parser.add_argument("cert_json", help="Path to certificate JSON.")
    parser.add_argument("--no-quad", action="store_true", help="Skip 50-digit mpmath.quad cross-check.")
    args = parser.parse_args()

    with open(args.cert_json, "r", encoding="utf-8") as f:
        data = json.load(f)

    if isinstance(data, dict) and "certificates" in data:
        certs = data["certificates"]
    elif isinstance(data, list):
        certs = data
    else:
        certs = [data]

    results = [verify_cert_arb(c, quad_check=not args.no_quad) for c in certs]
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
