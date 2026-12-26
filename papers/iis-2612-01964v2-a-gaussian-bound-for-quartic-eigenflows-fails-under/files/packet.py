#!/usr/bin/env python3
"""Exact enclosure of the height for a block of 256 LFA modes."""
from collections import defaultdict
from fractions import Fraction as Q
from math import comb


def require(ok, reason):
    if not ok:
        raise ArithmeticError(reason)


def group(m):
    return int((m - 256)**2 % 521 < 36)


def enclose():
    # F_m + i G_m = (v_m/5) (1 + i y_{group(m)}).
    v = {m: m*(-4 if group(m) else 1) for m in range(256, 512)}
    lo = [Q(5875782, 10**8), Q(33301786, 10**8)]
    hi = [x + Q(1, 10**8) for x in lo]
    for j, r in enumerate([1, -4]):
        def polynomial(t):
            return 3*r*r*(1-6*t*t+t**4) - 50*t
        require(0 < lo[j] < hi[j] < Q(2, 5) and polynomial(lo[j]) > 0 > polynomial(hi[j]),
                "invalid LFA bracket")

    # The largest frequency is below three times the smallest, so only
    # two-against-two resonances occur in the fourth moment.
    pairs = defaultdict(int)
    for i, a in v.items():
        for j, b in v.items():
            pairs[i+j, group(i)+group(j)] += a*b
    quartic = [0]*5
    for n in range(2*min(v), 2*max(v)+1):
        for r in range(3):
            for s in range(3):
                quartic[r+s] += pairs[n, r]*pairs[n, s]
    kinetic = [sum(m*m*a*a for m, a in v.items() if group(m) == r) for r in range(2)]
    # Evaluate each imaginary monomial at its appropriate box endpoint.
    def endpoint(sign):
        kinetic_part = -sum(k*(1-y*y) for k, y in zip(kinetic, hi if sign > 0 else lo))/(50*256**4)
        potential = Q(0)
        for r, value in enumerate(quartic):
            for i in range(5-r):
                for j in range(r+1):
                    if (i+j) % 2 == 0:
                        continue
                    unit = 1 if i+j == 1 else -1
                    c = Q(-3*value*comb(4-r, i)*comb(r, j)*unit, 4*5**4*256**4)
                    y, z = hi if sign*c > 0 else lo
                    potential += c*y**i*z**j
        return kinetic_part + potential
    lower, upper = endpoint(-1), endpoint(1)
    require(Q(35790, 100) < lower < upper < Q(35792, 100), "packet sign")
    return kinetic, quartic, lower, upper


if __name__ == "__main__":
    kinetic, quartic, lower, upper = enclose()
    print("Kinetic sums:", kinetic)
    print("Quartic sums:", quartic)
    print("357.90 < H / 256^4 < 357.92")
