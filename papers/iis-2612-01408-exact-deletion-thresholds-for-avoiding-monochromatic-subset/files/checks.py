"""Optional finite checks of the modular argument in Theorem 1.

Run with Python 3.10 or later without -O. The mathematical proof stands
independently of these examples. No finite threshold for the external
progression theorem is assumed in this script.
"""
from itertools import count
from math import gcd, isqrt


def rotate(mask, shift, q):
    return ((mask << shift) | (mask >> (q - shift))) & ((1 << q) - 1)


def modular_check(q):
    # Values are (attained subset sums, first residue up to sign, count
    # with the canonical positive sign). first = -1 tracks a mixture of
    # different unsigned residues. A period persists under extensions.
    current = {(1, 0, 0)}
    for depth in range(q - 1):
        assert current
        if depth == q - 2:
            for mask, unit, pos in current:
                assert mask.bit_count() == q - 1
                if q > 2:
                    assert unit > 0 and gcd(unit, q) == 1
                    assert (mask >> (((pos + 1) * unit) % q)) & 1 == 0
        nxt = set()
        for mask, base, pos in current:
            for r in range(1, q):
                m = mask | rotate(mask, r, q)
                if any(rotate(m, k, q) == m for k in range(1, q)):
                    continue
                u = min(r, q - r)
                if base in (0, u):
                    nxt.add((m, u, pos + (r == u)))
                else:
                    nxt.add((m, -1, 0))
        current = nxt
    assert not current


def powers(n, r):
    terms = []
    for p in count(2):
        if len(terms) >= r and p > sorted(terms)[r - 1]:
            return sorted(terms)[:r]
        if any(p % d == 0 for d in range(2, isqrt(p) + 1)):
            continue
        q = p
        while n % q == 0:
            q *= p
        terms.append(q)


def illustrate(n, left, right, r):
    qlist = powers(n, r)
    groups = [[] for _ in qlist]
    free = set()
    for x in range(left, right + 1):
        for j, q in enumerate(qlist):
            if x % q == 0:
                groups[j].append(x)
                break
        else:
            free.add(x)
    target = len(free) - sum(q - 2 for q in qlist)
    for j, q in enumerate(qlist):
        h = n % q
        for sign, length in ((1, h - 1), (-1, q - h - 1)):
            chosen = sorted(x for x in free if (x - sign) % q == 0)[:length]
            assert len(chosen) == length
            free.difference_update(chosen)
            groups[j].extend(chosen)
        residues = {0}
        for x in groups[j]:
            residues |= {(t + x) % q for t in residues}
        assert residues == set(range(q)) - {h}
    assert len(free) == target
    print('Example', n, left, right, qlist, 'deletions', target)


if __name__ == '__main__':
    assert __debug__, 'Run Python without -O.'
    for q in range(2, 17):
        modular_check(q)
    print('Aperiodic subset-sum classification verified for 2 through 16.')
    illustrate(100003, 1000, 5000, 3)
    illustrate(300000, 1000, 6000, 3)
    illustrate(720720, 4000, 14000, 4)
