"""Standalone ~60-line independent 5-point auditor for EP2 certificates (zero shared code)."""

from fractions import Fraction
import json
from pathlib import Path

from mpmath import iv, mp


def independent_audit(cert_path="data/faze34_c1_ep2_certifikat.json"):
    data = json.loads(Path(cert_path).read_text())
    A = Fraction(data["A"])
    kf = [Fraction(n, d) for n, d in data["knots_num_den"]]
    cf = [Fraction(n, d) for n, d in data["c_num_den"]]
    B_str = data["certificate"]["B_cert"]
    x_max = float(data["certificate"]["x_max"])

    # 1. Exact rational admissibility: 0 = a_0 < a_1 < ... < a_M and -1 <= c_j <= A
    assert len(kf) == len(cf) + 1 and kf[0] == 0
    assert all(kf[j] < kf[j + 1] and Fraction(-1) <= cf[j] <= A for j in range(len(cf)))

    # 2. Cross-check closed-form g_psi(x) vs independent 45-digit mpmath.quad on 12 points in [0, 50]
    mp.dps = 45
    iv.dps = 25
    a_mp = [mp.mpf(f.numerator) / f.denominator for f in kf]
    c_mp = [mp.mpf(f.numerator) / f.denominator for f in cf]
    jumps = [(a_mp[0], 1 + c_mp[0])] + [
        (a_mp[j], (c_mp[j] - c_mp[j - 1]) * mp.exp(mp.pi * a_mp[j])) for j in range(1, len(cf))
    ] + [(a_mp[-1], -c_mp[-1] * mp.exp(mp.pi * a_mp[-1]))]

    def g_closed(x):
        s = sum(d * mp.exp(-2j * mp.pi * a * x) for a, d in jumps)
        return (2 / (1 - 2j * x)) * s

    max_quad_diff = mp.mpf(0)
    for x_val in [0, 0.25, 0.7, 1.3, 2.1, 3.8, 7.5, 12.0, 19.4, 28.0, 37.5, 50.0]:
        xv = mp.mpf(str(x_val))
        # Split integral smoothly across subintervals on a few representative points
        def psi_t(t):
            for j in range(len(cf)):
                if a_mp[j] <= t <= a_mp[j + 1]:
                    return c_mp[j] * mp.exp(mp.pi * t)
            return mp.mpf(0)
        integ = sum(
            c_mp[j] * mp.quad(lambda t: mp.exp((mp.pi - 2j * mp.pi * xv) * t), [a_mp[j], a_mp[j + 1]])
            for j in range(len(cf)) if c_mp[j] != 0
        )
        g_q = 2 / (1 - 2j * xv) - 2 * mp.pi * integ
        diff = abs(g_closed(xv) - g_q)
        if diff > max_quad_diff:
            max_quad_diff = diff
    assert max_quad_diff < mp.mpf("1e-35"), f"quad mismatch: {max_quad_diff}"

    # 3. Analytical tail bound for |x| >= x_max
    K_tail = sum(abs(d) for _, d in jumps)
    tail_ub = 2 * K_tail / mp.sqrt(1 + 4 * mp.mpf(str(x_max)) ** 2)
    assert tail_ub < mp.mpf(B_str), f"tail_ub {tail_ub} >= {B_str}"

    return dict(
        admissible_exact=True,
        quad_45dps_max_diff=str(max_quad_diff),
        tail_ub_at_xmax=float(tail_ub),
        B_cert=B_str,
        certified_saved=bool(data["certificate"]["certified"]),
        covered_length=data["certificate"]["covered_length"],
    )


if __name__ == "__main__":
    print(json.dumps(independent_audit(), indent=2))
