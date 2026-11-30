"""Independent finite checks of the weighted subset-label bound and its equality cases."""
from collections import Counter
from itertools import combinations_with_replacement, product
from math import prod
import random


def label_cost(rows):
    degrees = tuple(map(sum, zip(*rows)))
    zero = (0,) * len(degrees)
    labels = {zero}
    for row in rows:
        labels |= {tuple(a+b for a, b in zip(v, row)) for v in labels}
    labels.remove(zero)
    score = sum(min(d for d, z in zip(degrees, value) if z) for value in labels)
    return score, len(labels)


def audit_matrix(rows):
    k = len(rows)
    score, size = label_cost(rows)
    target = k*k-k+1
    assert score >= target, rows
    if score == target:
        multiplicities = sorted(Counter(rows).values())
        choices = [[1]] if k == 1 else [[1, k-1]]
        if k >= 3:
            choices.append([1, 1, k-2])
        assert multiplicities in choices, (rows, multiplicities)
        assert size+1 == prod(r+1 for r in multiplicities), rows
    return score == target


def partitions(n, least=1):
    if not n:
        yield ()
        return
    for r in range(least, n+1):
        for tail in partitions(n-r, r):
            yield (r,) + tail


def profile_cost(parts):
    value = 0
    for r in parts:
        value = r*r+(r+1)*value
    return value


def main():
    checked = equal = 0
    for d, size, kmax in [(2, 3, 7), (3, 2, 7), (4, 2, 4)]:
        rows = [v for v in product(range(size), repeat=d) if any(v)]
        for k in range(1, kmax+1):
            for matrix in combinations_with_replacement(rows, k):
                equal += audit_matrix(matrix)
                checked += 1
    rng = random.Random(20261130)
    for _ in range(1000):
        k, d = rng.randrange(2, 10), rng.randrange(2, 6)
        rows = []
        for i in range(k):
            row = (0,)*d
            while not any(row):
                row = tuple(rng.randrange(4) for _ in range(d))
            rows.append(row)
        equal += audit_matrix(tuple(rows))
        checked += 1
    profiles = 0
    for k in range(1, 42):
        winners = []
        for parts in partitions(k):
            profiles += 1
            c = profile_cost(parts)
            assert c >= k*k-k+1
            if c == k*k-k+1:
                winners.append(parts)
        expected = {(1,)} if k == 1 else {(1,k-1)}
        if k >= 3:
            expected.add((1,1,k-2))
        assert set(winners) == expected
    print(f"Checked {checked} nonnegative matrices; {equal} attained equality.")
    print(f"Checked {profiles} integer partitions through length 41.")


if __name__ == '__main__':
    main()
