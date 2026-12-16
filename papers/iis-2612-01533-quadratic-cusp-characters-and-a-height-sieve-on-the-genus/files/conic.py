"""Exact rational norm test for each surviving square class of sieve.py.

Use Python 3.10+ without optimization. Factorization uses trial division.
The count is by reduced fraction, never by number of square classes.
"""
from fractions import Fraction
from functools import lru_cache
from math import gcd
import sys

from sieve import candidates, factor, symbol

if not __debug__:
    raise RuntimeError("Run without -O so consistency checks are active")


def unit_part(x, p):
    """Return the unit part and parity of valuation of a nonzero integer."""
    if not x:
        raise ValueError("the Hilbert symbol needs nonzero inputs")
    d = 0
    while x % p == 0:
        d ^= 1
        x //= p
    return x, d


def hilbert(a, b, p):
    """Hilbert symbol on two nonzero integer representatives. None denotes infinity."""
    if not a or not b:
        raise ValueError("the Hilbert symbol needs nonzero inputs")
    if p is None:
        return -1 if a < 0 and b < 0 else 1
    u, i = unit_part(a, p)
    v, j = unit_part(b, p)
    if p == 2:
        t = ((u-1)//2)*((v-1)//2) + i*((v*v-1)//8) + j*((u*u-1)//8)
        return -1 if t % 2 else 1
    s = -1 if (i*j*((p-1)//2)) % 2 else 1
    if j:
        s *= symbol(u, p)
    if i:
        s *= symbol(v, p)
    return s


@lru_cache(maxsize=16384)
def support(x):
    return frozenset(factor(x))


def failures(a, b):
    """All places at which a nondegenerate diagonal ternary form is anisotropic."""
    primes = support(abs(a)) | support(abs(b)) | {2}
    places = [p for p in sorted(primes) if hilbert(a, b, p) == -1]
    if hilbert(a, b, None) == -1:
        places.append("infinity")
    assert len(places) % 2 == 0, (a, b, places)
    return places


def tests(s):
    s = Fraction(s)
    coarse, split = candidates(s)
    # Multiplication by denominator squared does not change the norm condition.
    b = s.denominator
    z = b*(b-s.numerator)
    full = [D for D in split if not failures(D, z)]
    return coarse, split, full


def primitive_mod(a, b, p):
    """Independent finite test for p-adic valuations of a,b in {0,1}."""
    m = 32 if p == 2 else p*p
    assert a % (p*p) != 0 and b % (p*p) != 0
    # In a primitive triple at least one of x,y,z is a unit.
    all_sq = {x*x % m for x in range(m)}
    unit_sq = {x*x % m for x in range(m) if x % p}
    return any((a*y+b*z) % m in X
               for X, Y, Z in ((unit_sq, all_sq, all_sq), (all_sq, unit_sq, all_sq),
                               (all_sq, all_sq, unit_sq))
               for y in Y for z in Z)


def checks():
    # The 8 dyadic square classes and the 4 square classes at each odd p.
    for p in (2, 3, 5, 7, 11, 13):
        units = [1, 3, 5, 7] if p == 2 else [1, next(u for u in range(2, p) if symbol(u, p) == -1)]
        reps = units + [u*p for u in units]
        for a in reps:
            for b in reps:
                assert primitive_mod(a, b, p) == (hilbert(a, b, p) == 1), (a, b, p)
    assert failures(-1, -1) == [2, "infinity"]
    assert failures(-1, 3) == [2, 3]
    assert failures(2, 3) == [2, 3]
    data = [x for x in range(-40, 41) if x]
    for a in data:
        assert not failures(a, -a)
        if a != 1:
            assert not failures(a, 1-a)
        for b in data:
            f = failures(a, b)
            assert failures(b, a) == f == failures(9*a, 16*b)
    for n in range(-22, 23):
        for d in range(1, 23):
            if n == 0 or n == d or gcd(n, d) != 1:
                continue
            c, s, t = tests(Fraction(n, d))
            assert t == [D for D in c if not failures(D, d*(d-n))]
            assert set(t) <= set(s) <= set(c)
    assert tests("5/101") == ([], [], [])
    assert tests(310)[1:] == ([], [])
    assert 1 in tests(125)[2]


def census(heights):
    top = max(heights)
    counts = [[0]*4 for _ in range(top+1)]
    first = None
    for d in range(1, top+1):
        for n in range(-top, top+1):
            if n == 0 or n == d or gcd(n, d) != 1:
                continue
            h = max(abs(n), d)
            c, s, t = tests(Fraction(n, d))
            if s and not t and (first is None or (h, d, n) < first):
                first = (h, d, n)
            counts[h][0] += 1
            counts[h][1] += bool(c)
            counts[h][2] += bool(s)
            counts[h][3] += bool(t)
    print("H  all  coarse  split  full")
    total = [0]*4
    for h in range(1, top+1):
        total = [x+y for x, y in zip(total, counts[h])]
        if h in heights:
            print(h, *total)
    if first is not None:
        h, d, n = first
        print("first strict improvement in order (height, denominator, numerator)")
        report(Fraction(n, d))


def report(s):
    s = Fraction(s)
    n, d = s.numerator, s.denominator
    c, old, full = tests(s)
    print(s, "coarse", c, "split", old, "full", full)
    for D in old:
        print("D =", D, "failures", failures(D, d*(d-n)))


if __name__ == "__main__":
    checks()
    print("Tests passed", flush=True)
    if len(sys.argv) == 1:
        census([50, 100, 250, 500])
    else:
        for s in sys.argv[1:]:
            report(s)
