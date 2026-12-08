#!/usr/bin/env python3
"""Zero-import 50-digit Arb + mpmath.quad standalone verifier
for Bui-Goldston-Milinovich (arXiv:2208.02359 Corollary 1, mu_{D_d}) certificates.
"""

import argparse
from fractions import Fraction
import heapq
import json
from time import perf_counter

from flint import arb, ctx
from mpmath import mp


def _frac_to_arb(fr: Fraction) -> arb:
    return arb(fr.numerator) / arb(fr.denominator)


def _poly_trig_coeffs_arb(
    lam_a: arb,
    even_factors_a: list[list[arb]],
    odd_factors_a: list[list[arb]],
) -> tuple[arb, dict[int, tuple[arb, arb, arb, arb]]]:
    pi_a = arb.pi()
    k_lam = arb(1) / ((arb(2) * pi_a * lam_a) ** 2)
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
            f0 += arb("0.5") * vec[k1 - 1] * vec[k1 - 1] * (arb(1) - k_lam * w1 * w1)
            for k2 in range(1, K_e + 1):
                m2 = 2 * k2 - 1
                w2 = arb(m2) * pi_a
                ckl = vec[k1 - 1] * vec[k2 - 1]
                lp = k_lam * w1 * w2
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
            f0 += arb("0.5") * vec[k1 - 1] * vec[k1 - 1] * (arb(1) - k_lam * w1 * w1)
            for k2 in range(1, K_o + 1):
                m2 = 2 * k2
                w2 = arb(m2) * pi_a
                ckl = vec[k1 - 1] * vec[k2 - 1]
                lp = k_lam * w1 * w2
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


def _int_poly_trig(p: int, m: int, is_sin: bool) -> arb:
    if m == 0:
        return arb(0) if is_sin else arb(1) / arb(p + 1)
    w = arb(m) * arb.pi()
    sgn = arb(1) if (m % 2 == 0) else arb(-1)
    ic = arb(0)
    is_ = (arb(1) - sgn) / w
    for k in range(1, p + 1):
        ic, is_ = -(arb(k) / w) * is_, -sgn / w + (arb(k) / w) * ic
    return is_ if is_sin else ic


def verify_cert_arb(cert: dict, dps: int = 50, quad_check: bool = True, max_nodes: int = 50000) -> dict:
    t_start = perf_counter()
    assert cert["type"] == "bgm_autocorr_sdp"
    lam_f = Fraction(str(cert["lam"]))
    n_star_f = Fraction(str(cert["n_star_ub"]))
    assert lam_f > Fraction(1, 2)

    even_f = [[Fraction(str(v)) for v in vec] for vec in cert.get("even_factors", [])]
    odd_f = [[Fraction(str(v)) for v in vec] for vec in cert.get("odd_factors", [])]
    assert even_f or odd_f

    ctx.dps = dps
    lam_a = _frac_to_arb(lam_f)
    even_a = [[_frac_to_arb(v) for v in vec] for vec in even_f]
    odd_a = [[_frac_to_arb(v) for v in vec] for vec in odd_f]

    rhat0_raw, coeffs = _poly_trig_coeffs_arb(lam_a, even_a, odd_a)
    assert rhat0_raw > 0

    int_rhat = arb(0)
    int_alpha_rhat = arb(0)
    for k, (ak, bk, ck, dk) in coeffs.items():
        int_rhat += ak * _int_poly_trig(0, k, False) + bk * _int_poly_trig(1, k, False)
        int_rhat += ck * _int_poly_trig(0, k, True) + dk * _int_poly_trig(1, k, True)
        int_alpha_rhat += ak * _int_poly_trig(1, k, False) + bk * _int_poly_trig(2, k, False)
        int_alpha_rhat += ck * _int_poly_trig(1, k, True) + dk * _int_poly_trig(2, k, True)

    r0_raw = arb(2) * int_rhat
    assert r0_raw > 0
    c_val_a = rhat0_raw / r0_raw - arb(1) + arb(2) * int_alpha_rhat / r0_raw
    margin_a = c_val_a - (_frac_to_arb(n_star_f) - arb(1))
    assert margin_a > 0

    pi_a = arb.pi()
    d1_bound = arb(0)
    d2_bound = arb(0)
    for k, (ak, bk, ck, dk) in coeffs.items():
        w = arb(k) * pi_a
        p_ub = abs(ak) + abs(bk)
        q_ub = abs(ck) + abs(dk)
        d1_bound += abs(bk) + abs(dk) + w * (p_ub + q_ub)
        d2_bound += (w ** 2) * (p_ub + q_ub) + arb(2) * w * (abs(bk) + abs(dk))
    d1_flt = float(d1_bound.upper())

    def _eval_rhat_raw(a: arb) -> arb:
        acc = arb(0)
        for k, (ak, bk, ck, dk) in coeffs.items():
            if k == 0:
                acc += ak + bk * a
            else:
                s, c = (arb(k) * pi_a * a).sin_cos()
                acc += (ak + bk * a) * c + (ck + dk * a) * s
        return acc

    neg_r1_at_1 = arb(0)
    for k, (ak, bk, ck, dk) in coeffs.items():
        w = arb(k) * pi_a
        sgn = arb(1) if (k % 2 == 0) else arb(-1)
        neg_r1_at_1 -= sgn * (bk + w * (ck + dk))
    assert neg_r1_at_1 > 0
    eps_end = min(Fraction(1, 200), Fraction(int(float((arb(2) * neg_r1_at_1 / d2_bound).lower()) * 10**6), 10**6))
    assert eps_end > 0
    a_cut = Fraction(1) - eps_end

    pq = []
    n_init = 256
    step = a_cut / n_init
    for i in range(n_init):
        ai, bi = i * step, (i + 1) * step
        mid_a = _frac_to_arb((ai + bi) / 2)
        hw = float((bi - ai) / 2)
        lb = float(_eval_rhat_raw(mid_a).lower()) - hw * d1_flt
        heapq.heappush(pq, (lb, ai, bi))

    nodes = n_init
    segs = [(a_cut, Fraction(1))]
    min_lb = float("inf")
    while pq:
        lb, ai, bi = heapq.heappop(pq)
        if lb >= 0.0:
            min_lb = min(min_lb, lb)
            segs.append((ai, bi))
            while pq:
                _, ar, br = heapq.heappop(pq)
                segs.append((ar, br))
            break
        if nodes >= max_nodes:
            raise RuntimeError(f"Exceeded max_nodes={max_nodes}; lb={lb} < 0 on [{float(ai)}, {float(bi)}]")
        mid_f = (ai + bi) / 2
        for x0, x1 in [(ai, mid_f), (mid_f, bi)]:
            m_a = _frac_to_arb((x0 + x1) / 2)
            hw = float((x1 - x0) / 2)
            lb_c = float(_eval_rhat_raw(m_a).lower()) - hw * d1_flt
            heapq.heappush(pq, (lb_c, x0, x1))
        nodes += 2

    segs.sort(key=lambda x: x[0])
    assert segs[0][0] == 0 and segs[-1][1] == 1
    for i in range(len(segs) - 1):
        assert segs[i][1] == segs[i + 1][0]

    quad_diff = None
    if quad_check:
        mp.dps = 50
        lam_m = mp.mpf(lam_f.numerator) / lam_f.denominator
        k_lam_m = 1 / ((2 * mp.pi * lam_m) ** 2)
        even_m = [[mp.mpf(v.numerator) / v.denominator for v in vec] for vec in even_f]
        odd_m = [[mp.mpf(v.numerator) / v.denominator for v in vec] for vec in odd_f]

        def _rhat_closed(av):
            acc = mp.mpf(0)
            for k, (ak, bk, ck, dk) in coeffs.items():
                acc += (
                    mp.mpf(ak.mid().str(60, radius=False))
                    + mp.mpf(bk.mid().str(60, radius=False)) * av
                ) * mp.cos(k * mp.pi * av) + (
                    mp.mpf(ck.mid().str(60, radius=False))
                    + mp.mpf(dk.mid().str(60, radius=False)) * av
                ) * mp.sin(k * mp.pi * av)
            return acc

        def _rhat_direct_mp(a_m):
            acc = mp.mpf(0)
            for vec in even_m:
                we = [(2 * k - 1) * mp.pi for k in range(1, len(vec) + 1)]
                acc += mp.quad(
                    lambda x: sum(vec[k] * mp.cos(we[k] * x) for k in range(len(vec)))
                    * sum(vec[k] * mp.cos(we[k] * (x + a_m)) for k in range(len(vec)))
                    - k_lam_m
                    * sum(-vec[k] * we[k] * mp.sin(we[k] * x) for k in range(len(vec)))
                    * sum(-vec[k] * we[k] * mp.sin(we[k] * (x + a_m)) for k in range(len(vec))),
                    [mp.mpf("-0.5"), mp.mpf("0.5") - a_m],
                )
            for vec in odd_m:
                wo = [2 * k * mp.pi for k in range(1, len(vec) + 1)]
                acc += mp.quad(
                    lambda x: sum(vec[k] * mp.sin(wo[k] * x) for k in range(len(vec)))
                    * sum(vec[k] * mp.sin(wo[k] * (x + a_m)) for k in range(len(vec)))
                    - k_lam_m
                    * sum(vec[k] * wo[k] * mp.cos(wo[k] * x) for k in range(len(vec)))
                    * sum(vec[k] * wo[k] * mp.cos(wo[k] * (x + a_m)) for k in range(len(vec))),
                    [mp.mpf("-0.5"), mp.mpf("0.5") - a_m],
                )
            return acc

        md = max(
            abs(_rhat_direct_mp(mp.mpf("0.25")) - _rhat_closed(mp.mpf("0.25"))),
            abs(_rhat_direct_mp(mp.mpf("0.7")) - _rhat_closed(mp.mpf("0.7"))),
        )
        r0_m = 2 * mp.quad(_rhat_closed, [0, 1])
        c_m = _rhat_closed(mp.mpf(0)) / r0_m - 1 + 2 * mp.quad(lambda a: a * _rhat_closed(a) / r0_m, [0, 1])
        md = max(md, abs(c_m - mp.mpf(c_val_a.mid().str(60, radius=False))))
        assert md < mp.mpf("1e-45"), f"50-digit quad mismatch: {md}"
        quad_diff = str(md)

    return {
        "verified": True,
        "continuity_verified": True,
        "algebraic_tail_sign_verified": True,
        "lam": str(lam_f),
        "n_star_ub": str(n_star_f),
        "c_lb": float(c_val_a.lower()),
        "margin_above_nstar_minus_1": float(margin_a.lower()),
        "r0_raw_lb": float(r0_raw.lower()),
        "rhat_min_lb": min_lb,
        "a_cut_endpoint": float(a_cut),
        "nodes_evaluated": nodes,
        "quad_diff": quad_diff,
        "elapsed_s": round(perf_counter() - t_start, 3),
    }


def main():
    parser = argparse.ArgumentParser(description="Standalone 50-digit Arb verifier for BGM mu_{D_d} certificates.")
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
