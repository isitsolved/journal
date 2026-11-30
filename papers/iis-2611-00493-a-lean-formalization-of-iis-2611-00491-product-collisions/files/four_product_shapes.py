"""Exhaustively audit reduced relations in sorted positive four-generator tuples."""
from collections import Counter
from itertools import combinations
from math import isqrt, prod
import sys


def classify(values):
    labels = [prod(x for i, x in enumerate(values) if mask & (1 << i))
              for mask in range(16)]
    core = 0
    for left, right in combinations(range(16), 2):
        if labels[left] == labels[right]:
            core |= left ^ right
    constrained = tuple(x for i, x in enumerate(values) if core & (1 << i))
    free_count = 4 - len(constrained)
    distinct = len(set(labels)) - 1
    return constrained, free_count, distinct


def squarefull(n):
    d = 2
    while d*d <= n:
        power = 0
        while n % d == 0:
            n //= d
            power += 1
        if power == 1:
            return False
        d += 1
    return n == 1


def audit(limit):
    counts = Counter()
    for a in range(2, isqrt(isqrt(limit))+1):
        for b in range(a, limit+1):
            if a*b**3 > limit:
                break
            for c in range(b, isqrt(limit//(a*b))+1):
                for d in range(c, limit//(a*b*c)+1):
                    values = (a, b, c, d)
                    core, free, size = classify(values)
                    assert squarefull(prod(core))
                    assert free in (0, 1, 2, 4)
                    if free == 4:
                        assert size == 15
                    if free == 2:
                        assert core[0] == core[1] and size == 11
                    if free == 1:
                        assert size in (7, 9, 13)
                        if size == 7:
                            assert len(set(core)) == 1
                        if size == 9:
                            u, v, w = core
                            assert u == v and w == u*u
                    if free == 0 and size <= 6:
                        u = values[0]
                        assert set(prod(values[i] for i in range(4) if mask & (1 << i))
                                   for mask in range(1, 16)) == {u**k for k in range(1, size+1)}
                    counts[free, size] += 1
    return counts


if __name__ == "__main__":
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 30000
    counts = audit(limit)
    print(f"Product bound {limit}. Checked {sum(counts.values())} unordered tuples.")
    for (free, size), count in sorted(counts.items()):
        print(f"{free} free, {size} distinct products: {count}")
