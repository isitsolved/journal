"""Reproduce the illustrative roots in the note on Gao's Conjecture 2.

Run with Python 3 and mpmath. These floating-point checks are separate
from the analytic proofs of existence, uniqueness and the endpoint rules.
"""
import mpmath as mp


def curvature(q):
    return mp.zeta(0, q, derivative=2) + 2 * mp.zeta(3)


def chord_gap(q):
    return (q - mp.mpf("0.5") - mp.digamma(q) - mp.loggamma(q)
            + mp.log(2 * mp.pi) / 2 - mp.zeta(2))


def lower_gap(q, s):
    return mp.zeta(s, q) - mp.digamma(1 - s) - s


def lower_slope(q, s):
    return mp.zeta(s, q, derivative=1) + mp.psi(1, 1 - s) - 1


def main():
    mp.mp.dps = 50
    Q = mp.findroot(curvature, (mp.e, 3))
    U = mp.findroot(chord_gap, (3, 4))
    L, s_star = mp.findroot((lower_gap, lower_slope), (1, mp.mpf("0.5")))
    residuals = (curvature(Q), chord_gap(U),
                 lower_gap(L, s_star), lower_slope(L, s_star))
    if not (1 < L < mp.euler + mp.mpf("0.5") < mp.e < Q < 3 < U
            and 0 < s_star < 1):
        raise ArithmeticError("Unexpected root locations")
    if max(map(abs, residuals)) > mp.mpf("1e-35"):
        raise ArithmeticError("Large numerical residual")
    for name, value in (("L", L), ("s_star", s_star), ("Q", Q), ("U", U)):
        print(f"{name} = {mp.nstr(value, 25)}")
    print("maximum absolute residual =", mp.nstr(max(map(abs, residuals)), 5))


if __name__ == "__main__":
    main()
