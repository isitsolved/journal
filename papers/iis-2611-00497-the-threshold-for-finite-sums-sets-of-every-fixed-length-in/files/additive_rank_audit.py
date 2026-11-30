"""Audit equality patterns using rational rank recovered from the numeric subset sums."""
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement
from math import gcd
from random import Random


def pattern(values):
    sums = [0]
    for v in values:
        sums += [x+v for x in sums]
    first = {}
    relations = []
    for mask, value in enumerate(sums):
        if value in first:
            relations.append((mask, first[value]))
        else:
            first[value] = mask
    return len(first)-1, tuple(relations)


@lru_cache(maxsize=10000)
def dimension(k, equalities):
    pivots = {}
    for m, n in equalities:
        row = [((m >> i) & 1)-((n >> i) & 1) for i in range(k)]
        for i in range(k):
            if not row[i]:
                continue
            if i not in pivots:
                pivots[i] = row
                break
            a, b = row[i], pivots[i][i]
            row = [b*u-a*v for u, v in zip(row, pivots[i])]
            divisor = 0
            for u in row:
                divisor = gcd(divisor, u)
            if divisor:
                row = [u//divisor for u in row]
    return k-len(pivots)


def audit(values):
    k = len(values)
    m, equalities = pattern(values)
    d = dimension(k, equalities)
    assert 1 <= d <= k
    assert m >= (1 << (d-1))*(k-d+2)-1
    if k >= 4:
        assert d*(2*k-1) <= 2*m
        if d*(2*k-1) == 2*m:
            assert sorted(Counter(values).values()) == [1,k-1] and m == 2*k-1
    else:
        assert d*((1<<k)-1) <= k*m
        if d*((1<<k)-1) == k*m:
            assert d == k and m == (1<<k)-1
    return k,d,m


def main():
    results = Counter()
    for k in range(2,8):
        for v in combinations_with_replacement(range(1,9), k):
            results[audit(v)] += 1
    rng = Random(20261130)
    for k in range(2,9):
        for j in range(160):
            basis = [10**(3*i) for i in range(1 + j%k)]
            v = sorted(sum(rng.randrange(3)*b for b in basis)+1 for _ in range(k))
            results[audit(v)] += 1
        results[audit(tuple(1 << i for i in range(k)))] += 1
        results[audit((11,)*(k-1)+(197,))] += 1
    print(f"Audited {sum(results.values())} tuples in {len(results)} (length, rank, label-count) classes.")
    for k in range(2,9):
        extremal = [(d,m) for kk,d,m in results if k==kk and
                    (d*(2*k-1)==2*m if k>=4 else d*((1<<k)-1)==k*m)]
        print(f"length {k}: {sorted(extremal)}")
    for r in range(2,16):
        for N in range(1,241):
            exact = sum(max(N-r*a,0) for a in range(1,N//r+1))
            q,s = divmod(N,r)
            assert 2*exact == r*q*(q-1)+2*q*s
    print("Checked the exact pair count for 3360 (r,N) pairs.")


if __name__ == '__main__':
    main()
