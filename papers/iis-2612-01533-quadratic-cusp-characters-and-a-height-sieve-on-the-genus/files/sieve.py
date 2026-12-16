"""Necessary square classes for Y(Q), and additional split-target filters.
Pure Python with trial division, intended for individual modest fractions.
"""
from fractions import Fraction
from itertools import product
from math import prod
import sys

BAD = (2, 3, 7, 73)

def factor(n):
    n = abs(n)
    if n == 0:
        raise ValueError("nonzero integer required")
    f = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        f[n] = 1
    return f

def symbol(a, p):
    b = pow(a, (p-1)//2, p)
    return -1 if b == p-1 else b

def candidates(s):
    s = Fraction(s)
    if s in (0, 1):
        raise ValueError("only the open s-line is tested")
    a, b = s.numerator, s.denominator
    pos, neg, one = map(factor, (a, b, b-a))
    if one.get(5, 0) % 2:
        return [], []
    extra = [p for p, m in neg.items() if p not in BAD and m % 2 and
             any(m % h == 0 for h in (3, 7, 73))]
    generators = (-1, *BAD, *extra)
    tests = {}
    for p, m in pos.items():
        if p not in BAD and all(m % h for h in (3, 4, 7)):
            tests[p] = symbol(3, p)
    for p, m in neg.items():
        if p not in BAD and all(m % h for h in (3, 4, 7, 73)):
            tests[p] = symbol(-1, p)
    # Good primes with odd valuation of 1-s. A ramified D at a pole
    # requires a more detailed norm test, deliberately left open here.
    odd = [p for f in (neg, one) for p, m in f.items() if p not in BAD and m % 2]
    coarse, split = [], []
    for exps in product((0, 1), repeat=len(generators)):
        D = prod(g for g, take in zip(generators, exps) if take)
        if all(symbol(D, p) == v for p, v in tests.items()):
            coarse.append(D)
            if all(symbol(D, p) != -1 for p in odd):
                split.append(D)
    return sorted(coarse), sorted(split)

if __name__ == "__main__":
    assert __debug__
    for l, r in ((5, 101), (31, 103)):
        assert all(symbol(g, l) == symbol(g, r) for g in (-1, *BAD))
    assert candidates("5/101") == ([], [])
    assert candidates("310")[0] and not candidates("310")[1]
    assert candidates("1/19")[0] and not candidates("1/19")[1]
    assert candidates("6") == ([], [])
    assert 3 in candidates("5")[0]
    for s in sys.argv[1:] or ("5/101", "310", "1/19"):
        y, split = candidates(s)
        print(s, "coarse candidates", y, "split candidates", split)
