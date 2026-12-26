#!/usr/bin/env python3
"""Reproduce the sign tests in note.pdf using only Python's rational arithmetic.

A field is a sparse map of coefficients in e_k = sqrt(2) sin(k pi t).
The reported numbers use x = pi exp(i pi/4)(F+iG), H = h / pi^4.
"""
from fractions import Fraction as Q
from itertools import product
from collections import defaultdict
import json
import sys


def require(condition, reason):
    if not condition:
        raise ArithmeticError(reason)


def add(*fields):
    result = defaultdict(Q)
    for field in fields:
        for k, value in field.items():
            result[k] += value
    return {k: v for k, v in result.items() if v}


def delta(new, old):
    return add(new, {k: -v for k, v in old.items()})


def triple(x, y, z):
    """Exact sine product. Negative frequencies are odd and mode zero vanishes."""
    result = defaultdict(Q)
    for (i, a), (j, b), (k, c) in product(x.items(), y.items(), z.items()):
        term = Q(a * b * c, 2)
        for n in (i + j - k, i + k - j, j + k - i, -i - j - k):
            if n:
                result[abs(n)] += term if n > 0 else -term
    return {k: v for k, v in result.items() if v}


def inner(x, y):
    return sum((v * y.get(k, 0) for k, v in x.items()), Q(0))


def kinetic(x):
    return {k: k*k*v for k, v in x.items()}


def lfa():
    # Enclose tan(theta) on the small positive branch of Eq. (25).
    f = {1: Q(1, 10), 100: Q(3, 5), 201: Q(3, 5)}
    brackets = {1: (Q(14, 1000), Q(15, 1000)),
                100: (Q(53, 10**6), Q(55, 10**6)),
                201: (Q(13, 10**6), Q(14, 10**6))}
    cubic = triple(f, f, f)
    require([1000*cubic[k] for k in f] == [Q(-213, 2), 882, 936], "resonant modes")
    upper = Q(0)
    g_size = Q(0)
    for m, a in f.items():
        lo, hi = brackets[m]
        def equation(y):
            return 3*a*a*(1 - 6*y*y + y**4) - 2*m*m*y
        require(0 < lo < hi < Q(1, 5) and equation(lo) > 0 > equation(hi), "root bracket")
        upper += cubic[m]*a*(hi if cubic[m] > 0 else lo)
        g_size += a*hi
    require(g_size < Q(16, 10000), "imaginary part")
    # Discard the positive G kinetic term. Bound both signs of 2 integral F G^3.
    lower = -2*upper - 8*sum(f.values())*Q(16, 10000)**3
    require(lower > Q(1, 5000), "linear ansatz sign")
    return lower


def ordered(steps, cutoff=1, ceiling=None):
    """Coefficient of epsilon^6 relative to the axial free comparison.

    steps are (frequency, signed projected increment / epsilon). The band
    applies to dependent harmonics as well. There is no upper cutoff by default.
    """
    f, g, u = {}, {}, {}
    previous = 0
    for m, a in steps:
        if not (type(m) is int and m > previous and m >= cutoff
                and (ceiling is None or m <= ceiling) and a):
            raise ValueError("steps require increasing active frequencies in the band")
        previous = m
        f1 = add(f, {m: Q(a)})
        change = delta(triple(f1, f1, f1), triple(f, f, f))
        g1 = add(g, {k: 2*v/(k*k+m*m) for k, v in change.items()
                     if k >= cutoff and (ceiling is None or k <= ceiling)})
        change = delta(triple(f1, f1, g1), triple(f, f, g))
        u = add(u, {k: 6*v/(m*m-k*k) for k, v in change.items()
                    if k != m and k >= cutoff and (ceiling is None or k <= ceiling)})
        f, g = f1, g1
    return (-inner(kinetic(f), u), inner(kinetic(g), g)/2, -2*inner(triple(f, f, f), g))


def remainder():
    """Norm and Cauchy estimates justified in the note, limited to the specified case."""
    rho, eps, M = Q(1, 200), Q(1, 10**9), 3002
    contraction = 10368*rho**2
    bound = Q(39, 2)*M**2*rho**2 + 8*(6*rho)**4
    require(contraction < 1 and bound < 5000, "analytic disk bounds")
    tail = 5000*(eps/rho)**10 / (1 - eps/rho) / eps**6
    require(tail < Q(6, 10**10), "remainder after dividing by epsilon^6")
    return tail


CASES = {"all": (1, None, 37986), "high": (1000, None, 43986),
         "band": (1000, 3002, 34438)}
STEPS = [(1000, 1), (3001, 1), (3002, Q(1, 30))]


def report():
    lower, tail = lfa(), remainder()
    # Eq. (22) uses arc length. Its extra term is (9/10)||g||^2 at m=1.
    axis = sum(ordered([(1, 1)]))
    require(axis == -Q(343, 100) and axis + Q(9, 10)*Q(113, 50) == -Q(349, 250),
            "one-mode coefficient from Eq. (22)")
    result = {"lfa_lower": str(lower), "tail_over_eps6": str(tail)}
    for label, (minimum, maximum, floor) in CASES.items():
        terms = ordered(STEPS, minimum, maximum)
        value = sum(terms)
        require(floor < 10**9*value < floor+1 and value > tail, label)
        result[label] = [str(x) for x in (*terms, value)]
    return result


if __name__ == "__main__":
    output = report()
    if sys.argv[1:] == ["--json"]:
        print(json.dumps(output, indent=2))
    else:
        print("Linear ansatz, certified lower bound:", output["lfa_lower"])
        for label in CASES:
            print(f"{label:5}  10^6 times [real kinetic, imaginary kinetic, potential, total]")
            print("       " + "  ".join(f"{float(Q(x)*10**6):.9f}" for x in output[label]))
        print("Tail / epsilon^6 < 6e-10. All sign checks passed using exact fractions.")
