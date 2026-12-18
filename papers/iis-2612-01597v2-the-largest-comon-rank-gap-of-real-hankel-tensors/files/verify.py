"""Exact verifier for the delta family of real Hankel tensors.

Usage:  python3 verify.py            (default cases)
        python3 verify.py 5 3 6 4    (pairs m n)

For order m and dimension n write d = n-1, D = m*d, M = (m-1)*d + 1, and let H be the real Hankel tensor with
generating sequence h_k = 1 if k = 2d and 0 otherwise:  H[i_1, ..., i_m] = 1 exactly when i_1 + ... + i_m = 2d
(0-based indices).  For each case the script

  1. builds the CP decomposition with M terms of Proposition 6 (Lagrange interpolation at M integer nodes) and checks
     all n^m entries in exact rational arithmetic;
  2. builds the symmetric decomposition with D terms of Proposition 7 (integer nodes symmetric about 0, plus one term
     at infinity when D is even) and checks all n^m entries, nonzero weights and pairwise non-proportional vectors;
  3. runs a negative control (both decompositions must fail against the sequence shifted by one place);
  4. computes the catalecticant ranks rho_j = rank of the pairing L(fg) on P_j x P_{D-j}, L(f) = [t^{2d}] f, which
     the lower-bound proof uses: rho_j = min(j, 2d, D-j) + 1, and rho_{2d} = 2d+1.

It verifies upper bounds and the catalecticant ranks only.  The lower bound s(H) >= D is proved in the note.
Standard library only (fractions.Fraction).
"""

import itertools
import sys
from fractions import Fraction

DEFAULT_CASES = [(5, 3), (5, 4), (6, 3), (6, 4), (7, 3)]


def poly_mul(p, q):
    out = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def poly_from_roots(roots):
    p = [Fraction(1)]
    for r in roots:
        p = poly_mul(p, [Fraction(-r), Fraction(1)])
    return p


def lagrange_basis(nodes):
    """Coefficient lists (lowest degree first) of the Lagrange polynomials of the nodes."""
    basis = []
    for j, xj in enumerate(nodes):
        others = [x for k, x in enumerate(nodes) if k != j]
        p = poly_from_roots(others)
        scale = Fraction(1)
        for x in others:
            scale *= xj - x
        basis.append([c / scale for c in p])
    return basis


def coeff(p, k):
    return p[k] if 0 <= k < len(p) else Fraction(0)


def moment_vector(x, d):
    return [Fraction(x) ** i for i in range(d + 1)]


def centered_nodes(count):
    return [Fraction(k - (count - 1) // 2) for k in range(count)]


def cp_decomposition(m, n):
    """H = sum_j v(x_j)^{(x)(m-1)} (x) b_j with (b_j)_i = [t^{2d-i}] L_j(t), at M nodes."""
    d = n - 1
    M = (m - 1) * d + 1
    nodes = centered_nodes(M)
    terms = []
    for x, L in zip(nodes, lagrange_basis(nodes)):
        b = [coeff(L, 2 * d - i) for i in range(d + 1)]
        terms.append((Fraction(1), [moment_vector(x, d)] * (m - 1) + [b]))
    return terms


def symmetric_decomposition(m, n):
    """H = sum_j c_j v(x_j)^{(x)m} (+ c_inf e_d^{(x)m} when D is even), with c_j = [t^{2d}] L_j."""
    d = n - 1
    D = m * d
    count = D if D % 2 else D - 1
    nodes = [Fraction(k) for k in range(-(count // 2), count // 2 + 1)]
    assert len(nodes) == count
    terms = [(coeff(L, 2 * d), moment_vector(x, d)) for x, L in zip(nodes, lagrange_basis(nodes))]
    if D % 2 == 0:
        nodal = poly_from_roots(nodes)
        infinity = [Fraction(0)] * d + [Fraction(1)]
        terms.append((coeff(nodal, 2 * d - 1), infinity))
    return terms


def count_mismatches(terms, h, m, n):
    bad = 0
    for idx in itertools.product(range(n), repeat=m):
        value = Fraction(0)
        for c, vecs in terms:
            prod = c
            for k, i in enumerate(idx):
                prod *= vecs[k][i]
                if prod == 0:
                    break
            value += prod
        bad += value != h[sum(idx)]
    return bad


def proportional(u, v):
    return all(u[i] * v[j] == u[j] * v[i] for i in range(len(u)) for j in range(len(u)))


def matrix_rank(rows):
    rows = [list(r) for r in rows]
    rank, col = 0, 0
    ncols = len(rows[0]) if rows else 0
    while rank < len(rows) and col < ncols:
        pivot = next((r for r in range(rank, len(rows)) if rows[r][col] != 0), None)
        if pivot is None:
            col += 1
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for r in range(len(rows)):
            if r != rank and rows[r][col] != 0:
                f = rows[r][col] / rows[rank][col]
                rows[r] = [a - f * b for a, b in zip(rows[r], rows[rank])]
        rank += 1
        col += 1
    return rank


def catalecticant_ranks(m, n):
    d = n - 1
    D = m * d
    return [matrix_rank([[Fraction(int(i + k == 2 * d)) for k in range(D - j + 1)] for i in range(j + 1)])
            for j in range(D + 1)]


def check_case(m, n):
    d = n - 1
    D, M = m * d, (m - 1) * d + 1
    h = [Fraction(int(k == 2 * d)) for k in range(D + 1)]
    shifted = h[1:] + h[:1]
    cp = cp_decomposition(m, n)
    sym = symmetric_decomposition(m, n)
    sym_terms = [(c, [v] * m) for c, v in sym]
    cp_bad = count_mismatches(cp, h, m, n)
    sym_bad = count_mismatches(sym_terms, h, m, n)
    weights_nonzero = all(c != 0 for c, _ in sym)
    distinct = all(not proportional(u, v) for (_, u), (_, v) in itertools.combinations(sym, 2))
    control = (count_mismatches(cp, shifted, m, n), count_mismatches(sym_terms, shifted, m, n))
    rho = catalecticant_ranks(m, n)
    rho_expected = [min(j, 2 * d, D - j) + 1 for j in range(D + 1)]
    ok = (len(cp) == M and len(sym) == D and cp_bad == 0 and sym_bad == 0 and weights_nonzero and distinct
          and min(control) > 0 and rho == rho_expected)
    print(f"m={m} n={n}: spike at index {2 * d}, M={M}, D={D}, entries={n ** m}")
    print(f"  cp:        {len(cp)} terms, mismatches {cp_bad}  ->  r(H) <= {len(cp)}")
    print(f"  symmetric: {len(sym)} terms, mismatches {sym_bad}, weights nonzero {weights_nonzero}, "
          f"pairwise non-proportional {distinct}  ->  s(H) <= {len(sym)}")
    print(f"  negative control (shifted sequence): cp fails on {control[0]}, symmetric fails on {control[1]}")
    print(f"  catalecticant ranks rho_0..rho_D = {rho}  (formula min(j, 2d, D-j)+1: {rho == rho_expected})")
    return ok


def main(argv):
    nums = [int(a) for a in argv]
    cases = list(zip(nums[::2], nums[1::2])) if nums else DEFAULT_CASES
    ok = all([check_case(m, n) for m, n in cases])
    print("UPPER BOUNDS AND CATALECTICANT RANKS ONLY: the lower bound s(H) >= m(n-1) is proved in the note.")
    print("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
