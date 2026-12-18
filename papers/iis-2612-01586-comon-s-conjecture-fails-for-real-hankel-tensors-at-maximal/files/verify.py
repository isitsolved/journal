"""Exact verifier for the decompositions of real Hankel tensors in this submission.

Usage:  python3 verify.py data/*.json

Each data file holds one real Hankel tensor H of order m and dimension n, given by its generating
sequence (h_0, ..., h_{m(n-1)}), with H[i_1, ..., i_m] = h[i_1 + ... + i_m] (0-based indices), and
  "symmetric": [[gamma, v], ...]          meaning  H = sum gamma * v (x) v (x) ... (x) v,
  "cp":        [[coef, a_1, ..., a_m], ...] meaning  H = sum coef * a_1 (x) ... (x) a_m.
All numbers are rationals written as strings; all arithmetic is exact (fractions.Fraction).

The script checks every one of the n^m entries of both decompositions, counts the terms, checks that
the symmetric terms have nonzero weights and pairwise non-proportional vectors, and runs a negative
control (each decomposition must FAIL against the generating sequence shifted by one place).
It also checks the two nodal-polynomial coefficients used in the paper's proofs of the identities.
It verifies upper bounds only. Lower bounds on rank are proved in the paper, not here.
"""

import itertools
import json
import sys
from fractions import Fraction


def load(path):
    with open(path) as f:
        block = json.load(f)
    m, n = block["m"], block["n"]
    h = [Fraction(x) for x in block["generating_sequence"]]
    if len(h) != m * (n - 1) + 1:
        raise ValueError(f"{path}: generating sequence must have m(n-1)+1 entries")
    symmetric = [(Fraction(c), [Fraction(x) for x in v]) for c, v in block["symmetric"]]
    cp = [(Fraction(t[0]), [[Fraction(x) for x in v] for v in t[1:]]) for t in block["cp"]]
    for _, v in symmetric:
        if len(v) != n:
            raise ValueError(f"{path}: symmetric vector of wrong length")
    for _, vs in cp:
        if len(vs) != m or any(len(v) != n for v in vs):
            raise ValueError(f"{path}: cp term of wrong shape")
    return block["name"], m, n, h, symmetric, cp


def count_mismatches(terms, h, m, n):
    """Number of entries (out of n^m) where sum_terms coef * prod_k vecs[k][i_k] differs from h[sum i]."""
    bad = 0
    for idx in itertools.product(range(n), repeat=m):
        value = Fraction(0)
        for coef, vecs in terms:
            prod = coef
            for k, i in enumerate(idx):
                prod *= vecs[k][i]
            value += prod
        bad += value != h[sum(idx)]
    return bad


def proportional(u, v):
    return all(u[i] * v[j] == u[j] * v[i] for i in range(len(u)) for j in range(len(u)))


def check_file(path):
    name, m, n, h, symmetric, cp = load(path)
    M = (m - 1) * (n - 1) + 1
    sym_terms = [(c, [v] * m) for c, v in symmetric]
    sym_bad = count_mismatches(sym_terms, h, m, n)
    cp_bad = count_mismatches(cp, h, m, n)
    weights_nonzero = all(c != 0 for c, _ in symmetric)
    distinct = all(not proportional(u, v) for (_, u), (_, v) in itertools.combinations(symmetric, 2))
    shifted = h[1:] + h[:1]
    control_sym = count_mismatches(sym_terms, shifted, m, n)
    control_cp = count_mismatches(cp, shifted, m, n)
    ok = sym_bad == 0 and cp_bad == 0 and weights_nonzero and distinct and control_sym > 0 and control_cp > 0
    k = h.index(1) if h.count(1) == 1 and sum(h) == 1 else None
    print(f"{name}: m={m} n={n} M={M} entries={n**m} spike at index {k}")
    print(f"  symmetric: {len(symmetric)} terms, mismatches {sym_bad} of {n**m}, weights nonzero {weights_nonzero}, "
          f"vectors pairwise non-proportional {distinct}  ->  s(H) <= {len(symmetric)}")
    print(f"  cp:        {len(cp)} terms, mismatches {cp_bad} of {n**m}  ->  r(H) <= {len(cp)}")
    print(f"  negative control (sequence shifted by one): symmetric fails on {control_sym}, cp fails on {control_cp}")
    return ok


def poly_from_roots(roots):
    coeffs = [Fraction(1)]
    for r in roots:
        coeffs = [Fraction(0)] + coeffs
        for i in range(len(coeffs) - 1):
            coeffs[i] -= r * coeffs[i + 1]
    return coeffs


def check_nodal_coefficients():
    p11 = poly_from_roots(range(-5, 6))
    p9 = poly_from_roots(range(-4, 5))
    print(f"nodal polynomial at -5..5: [t^5] = {p11[5]}, [t^6] = {p11[6]}  (paper: -7645 and 0)")
    print(f"nodal polynomial at -4..4: [t^3] = {p9[3]}, [t^4] = {p9[4]}  (paper: -820 and 0)")
    return (p11[5], p11[6], p9[3], p9[4]) == (-7645, 0, -820, 0)


def main(paths):
    if not paths:
        print(__doc__)
        return 2
    ok = all([check_file(p) for p in paths])
    ok &= check_nodal_coefficients()
    print("UPPER BOUNDS ONLY: lower bounds on rank are proved in the paper, not checked here.")
    print("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
