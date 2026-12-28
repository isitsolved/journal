"""Independent checks for qi.md. Requires Python 3, sympy and mpmath.

Run with python verify_qi.py. The symbolic tests use exact arithmetic.
The finite coefficient checks and numerical experiments supplement the proof.
"""

from fractions import Fraction as Q
from math import comb

import mpmath as mp
import sympy as sp


def zero(expr):
    if sp.cancel(expr) != 0:
        raise ArithmeticError(f"Nonzero residual: {sp.factor(expr)}")


def exact_checks():
    a, v, r, s, x, t = sp.symbols("a v r s x t", positive=True)
    f, g = sp.symbols("f g", positive=True)
    kernel = a * t ** (a - 1) / (1 + x**2 * t)
    flux = t**a / (1 + x**2 * t)
    zero(sp.powsimp(x * sp.diff(kernel, x) + 2 * a * kernel
                     - 2 * a * sp.diff(flux, t), force=True))
    S = 2 * x**2 / (1 + x**2)
    zero(x * S.diff(x) - S * (2 - S))
    V = 2 * a / ((1 + x**2) * f)
    zero(x * V.diff(x) + V.diff(f) * f * (V - 2*a) - V * (2*a - S - V))
    P = v**2 + (1 + s - 2*a) * v - 2*a
    zero(P - ((v - 2*a) - v*(2*a - s - v)))
    aroot = (r + r*s/(r+1))/2
    p = r + 1 + s/(r+1)
    zero(P.subs({a: aroot, v: r}))
    zero(P.diff(v).subs({a: aroot, v: r}) - p)
    forcing = r*s/p * (1 - s - s/(r+1)**2)
    dw = v*(2*a - s - v) + r*s*(2-s)/p
    zero((dw - (2*a - s - v - r)*(v-r) - forcing).subs(a, aroot))
    denominator = sp.prod(a + j for j in range(1, 5))
    B = (4*a**3 + 38*a**2 + 120*a + 131) / (8*denominator)
    geometric = sum((1-t)**k / 2**(k+1) for k in range(4))
    zero(1/(1+t) - geometric - (1-t)**4 / (16*(1+t)))
    zero(B - sum(sp.factorial(k) / (2**(k+1) * sp.rf(a+1, k+1)) for k in range(4)))
    positive = 4*a**5 + 32*a**4 + 308*a**3 + 2216*a**2 + 6631*a + 6720
    zero(32 * denominator**2 * ((1+a**2)*B**2 - (1-(a+1)*B)**2) - positive)
    zero((1/a - 1/(a+1+sp.sqrt(1+a**2)))
         - (1-a+sp.sqrt(1+a**2))/(2*a))
    zero(P.subs({s: 1, v: 1/g}) * g**2 - (1 + (2-2*a)*g - 2*a*g**2))
    h = 1/(1+x**2)
    K = sp.diff(sp.log(h), x, 2)
    zero(-x*h.diff(x)/h - S)
    zero(K.diff(x).subs(x, 1) - 1)
    zero(S.diff(x, 2).subs(x, 1) + 1)
    print("Exact checks passed for the ODE, root comparison, endpoint bound and expansion.")


def coefficient_checks():
    # Divide the two original arcsine series directly, without using Kaluza.
    coeff = [Q(comb(2*j, j), (2*j+1)*4**j) for j in range(96)]
    for n in range(32):
        ratios = [Q(1)]
        for k in range(1, 49):
            value = coeff[n+k] / coeff[n]
            value -= sum(ratios[k-j] * coeff[n+1+j] / coeff[n+1]
                         for j in range(1, k+1))
            if value >= 0:
                raise ArithmeticError(f"Unexpected coefficient at n={n}, k={k}")
            ratios.append(value)
    print("Exact arcsine ratio checks passed for 32 orders and 48 coefficients each.")


def power_checks():
    # Direct binomial expansion of G(z)^q, independent of the recurrence for b_j.
    z, q = sp.symbols("z q")
    short = sum(sp.binomial(2*j, j)*z**j / (4**j*(2*j+1)) for j in range(1, 6))
    power = 1
    coefficients = [sp.S.Zero] * 6
    for i in range(6):
        multiplier = sp.ff(q, i) / sp.factorial(i)
        for j in range(6):
            coefficients[j] += multiplier * sp.sympify(power).coeff(z, j)
        power = sp.expand(power * short)
    zero(coefficients[1] - q/6)
    # d = 1 means n = 0. The quartic coefficient in z measures degree 8 in x.
    tail = sum(sp.cancel(coefficients[j+1] / coefficients[1]) * z**j
               for j in range(1, 5))
    log4 = sum((-1)**(i+1) * sp.expand(tail**i).coeff(z, 4) / i for i in range(1, 5))
    polynomial = 67375*q**4 - 156787400*q**2 - 2768673600*q - 12242997584
    zero(251475840000*log4 + polynomial)
    zero(polynomial.subs(q, 56) - 3625162416)
    zero(log4.subs(q, 56) + sp.Rational(25174739, 1746360000))
    zero(log4.subs(q, 100) + sp.Rational(1255276657, 64680000))
    # Polynomial certificates for both coefficient-ratio inequalities.
    j = sp.symbols("j", nonnegative=True)
    ratio = (2*j+1)**2 / ((2*j+2)*(2*j+3))
    for gap in (ratio - 1/(6*(j+1)), (j+sp.Rational(1, 6))/(j+1) - ratio):
        for part in sp.fraction(sp.cancel(gap)):
            if any(c < 0 for c in sp.Poly(part, j).all_coeffs()):
                raise ArithmeticError("Coefficient comparison failed")
    if not (1-Q(3, 512) > Q(49, 50)
            and 1/(1-Q(6, 512)) < Q(51, 50)
            and Q(2, 3)*Q(49, 50)-Q(51, 100) > Q(1, 8)
            and Q(3*33**2, 512) < 8):
        raise ArithmeticError("Bounds in Theorem 2 failed")
    print("Exact power checks passed, including q=56, n=0 and the uniform estimates.")


def curvature(a, x):
    # Differentiate the hypergeometric integral twice, independently of the ODE.
    z = -x*x
    f = mp.hyp2f1(1, a, a+1, z)
    d1 = a/(a+1) * mp.hyp2f1(2, a+1, a+2, z)
    d2 = 2*a/(a+2) * mp.hyp2f1(3, a+2, a+3, z)
    return (-2*d1 + 4*x*x*d2)/f - (2*x*d1/f)**2


def numeric_checks():
    mp.mp.dps = 50
    print("Numerical diagnostics only")
    print("        a       inflection point      2a(xi-1)")
    for value in ("0.0001", "0.1", "0.5", "1", "1.5", "2.5", "5", "20", "100", "1000"):
        a = mp.mpf(value)
        lo, hi = mp.mpf(1), mp.mpf(2)
        if not (curvature(a, mp.mpf("0.5")) < 0 and curvature(a, lo) < 0
                and curvature(a, hi) > 0):
            raise ArithmeticError(f"Curvature check failed for a={a}")
        xi = mp.findroot(lambda x: curvature(a, x), (lo, hi), solver="anderson")
        if not (lo < xi < hi and abs(curvature(a, xi)) < mp.mpf("1e-35")):
            raise ArithmeticError(f"Root check failed for a={a}")
        print(f"{value:>9} {mp.nstr(xi, 16):>22} {mp.nstr(2*a*(xi-1), 9):>14}")


if __name__ == "__main__":
    exact_checks()
    coefficient_checks()
    power_checks()
    numeric_checks()
