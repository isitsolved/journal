"""Exact finite checks for Roy Choudhury's permutation game, arXiv:2611.28063, Q7.2.
Run with Python 3. All comparisons are between integers or reduced fractions.
"""
from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import comb, factorial, prod


def standardize(window):
    rank = {v: i for i, v in enumerate(sorted(window))}
    return tuple(rank[v] for v in window)


def overlap(first, last, shift):
    shared_left = first[shift:]
    shared_right = last[:-shift]
    if standardize(shared_left) != standardize(shared_right):
        return 0
    left = Counter(sum(u < v for u in shared_left) for v in first[:shift])
    right = Counter(sum(u < v for u in shared_right) for v in last[-shift:])
    return prod(comb(left[g] + right[g], left[g]) for g in left.keys() | right.keys())


def verify_overlap(k, shift):
    patterns = list(permutations(range(k)))
    observed = Counter()
    for p in permutations(range(k + shift)):
        observed[standardize(p[:k]), standardize(p[-k:])] += 1
    for first in patterns:
        for last in patterns:
            exact = overlap(first, last, shift)
            assert exact == observed[first, last]
            assert exact <= comb(2 * shift, shift)


def leading_values(k):
    values = set()
    for a in permutations(range(k)):
        b = a[-1:] + a[:-1]
        leading = overlap(a, a, 1) + overlap(b, a, 1) - overlap(a, b, 1) - overlap(b, b, 1)
        assert leading in (1, 2, 3)
        if b == tuple(range(k)):
            assert leading == 1
        values.add(leading)
    assert min(values) == 1
    return sorted(values)


def normalized_remainders(k):
    # Bounds for k! times D and C^A+C^B after removing both d=0 and d=1.
    r = Fraction(4, k + 1)
    short = 4 * r**2 / (1 - r)
    long = Fraction(8 * (k - 1), factorial(k) - 2 * (k - 1))
    return short + long, short + 2 * long


if __name__ == '__main__':
    for k in range(3, 6):
        for shift in (1, 2):
            verify_overlap(k, shift)
    print('Every overlap count agrees with direct enumeration for k=3..5 and shifts 1,2.')
    for k in range(3, 8):
        print('k =', k, 'distinct first coefficients =', leading_values(k))
    for k in (32, 64, 128, 256, 512):
        delta_error, sum_error = normalized_remainders(k)
        # Illustrative rational checks, separate from the all-k analytic argument.
        assert delta_error < Fraction(75, k*k) and sum_error < Fraction(75, k*k)
    print('Sample rational remainder bounds verified.')
