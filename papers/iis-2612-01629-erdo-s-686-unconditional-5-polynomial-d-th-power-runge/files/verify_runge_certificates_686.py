#!/usr/bin/env python3
"""
Independent exact rational-arithmetic verifier for Theorem 2 (Unified d-th Power
Runge Closure for Erdős Problem #686 across 48 (N, k) pairs).

For each (N = t^d, k = d*r):
  1. Computes the exact rational polynomial V(n) of degree r such that
     Q(n) := V(n)^d - P_k(n) has degree <= (d-1)r - 1.
  2. Computes the exact lattice spacing s > 0 such that V(Z) subset s*Z
     via exact finite differences (binomial basis).
  3. Certifies the threshold n0 by verifying in EXACT rational arithmetic that
     all coefficients of the 5 shifted polynomials at n = n0 + u are strictly > 0:
       - V(n0 + u) - s/t
       - W(n0 + u) := P_k(n0 + u) - (V(n0 + u) - s/t)^d
       - Q(n0 + u)
       - Q'(n0 + u) (when deg Q >= 1)
       - H(n0 + u) := t^d * Q(n0 + u) - Q(c * (n0 + u + k)), with rational c^r >= t.
  4. Independently sweeps ALL finite ranges with n0 <= 250,000 using exact Python
     arbitrary-precision integer binary search (zero floating point).
"""

import json
import math
from fractions import Fraction
import sympy as sp

CASES = [
    # N = 4 (2^2)
    (4, 2, 2, 4, 0),
    (4, 2, 2, 6, 13),
    (4, 2, 2, 8, 7),
    (4, 2, 2, 10, 8108),
    (4, 2, 2, 12, 38),
    (4, 2, 2, 14, 5887704),
    (4, 2, 2, 16, 173),
    (4, 2, 2, 20, 15873),
    (4, 2, 2, 24, 12879),
    (4, 2, 2, 28, 10252974),
    (4, 2, 2, 32, 2534168),
    # N = 8 (2^3)
    (8, 3, 2, 3, 0),
    (8, 3, 2, 6, 2),
    (8, 3, 2, 9, 35),
    (8, 3, 2, 12, 52),
    (8, 3, 2, 15, 3970),
    (8, 3, 2, 18, 167),
    (8, 3, 2, 21, 3705974),
    # N = 9 (3^2)
    (9, 2, 3, 4, 0),
    (9, 2, 3, 6, 21),
    (9, 2, 3, 8, 2),
    (9, 2, 3, 10, 12164),
    (9, 2, 3, 12, 48),
    (9, 2, 3, 16, 213),
    (9, 2, 3, 20, 19443),
    (9, 2, 3, 24, 15776),
    (9, 2, 3, 28, 12557281),
    # N = 16 (2^4)
    (16, 4, 2, 4, 1),
    (16, 4, 2, 8, 13),
    (16, 4, 2, 12, 316),
    (16, 4, 2, 16, 127),
    (16, 4, 2, 20, 226011),
    (16, 4, 2, 24, 804),
    (16, 4, 2, 32, 6742),
    # N = 25 (5^2)
    (25, 2, 5, 4, 0),
    (25, 2, 5, 6, 37),
    (25, 2, 5, 8, 3),
    (25, 2, 5, 10, 20276),
    (25, 2, 5, 12, 64),
    (25, 2, 5, 16, 278),
    (25, 2, 5, 20, 25103),
    (25, 2, 5, 24, 20371),
    # N = 27 (3^3)
    (27, 3, 3, 3, 0),
    (27, 3, 3, 6, 1),
    (27, 3, 3, 9, 18),
    (27, 3, 3, 12, 33),
    (27, 3, 3, 15, 5959),
    (27, 3, 3, 18, 123),
]


def exact_pk(n, k):
    p = 1
    for i in range(1, k + 1):
        p *= (n + i)
    return p


def exact_python_sweep(N, k, n0):
    """Exact arbitrary-precision integer binary-search sweep over 0 <= n < n0."""
    for n in range(n0):
        target = N * exact_pk(n, k)
        # Binary search for m >= n + k with P_k(m) >= target
        lo = n + k
        hi = max(lo + 1, int(round((N ** (1.0 / k)) * (n + k))) + 5)
        while exact_pk(hi, k) < target:
            hi *= 2
        while lo < hi:
            mid = (lo + hi) // 2
            if exact_pk(mid, k) < target:
                lo = mid + 1
            else:
                hi = mid
        if exact_pk(lo, k) == target:
            return (n, lo)
    return None


def verify_case(N, d, t, k, n0):
    assert t**d == N and k % d == 0
    r = k // d
    x, s_sym, n, u = sp.symbols("x s n u")

    F = sp.Integer(1)
    for i in range(1, k + 1):
        F *= (x - (k + 1 - 2 * i))
    F = sp.expand(F)
    Fs = sp.expand(F.subs(x, 1 / s_sym) * s_sym**k)
    ser = sp.series(Fs ** sp.Rational(1, d), s_sym, 0, r + 2).removeO()
    poly_s = sp.Poly(ser, s_sym)
    U = sum(poly_s.nth(j) * x ** (r - j) for j in range(r + 1))
    U = sp.expand(U)

    P = sp.Integer(1)
    for i in range(1, k + 1):
        P *= (n + i)
    P = sp.expand(P)
    V = sp.expand(U.subs(x, 2 * n + k + 1) / sp.Integer(2**r))
    Q = sp.expand(V**d - P)

    # Verify deg(Q) <= (d-1)*r - 1
    deg_Q = sp.Poly(Q, n).degree()
    assert deg_Q <= (d - 1) * r - 1

    # Exact finite-difference binomial-basis step s
    vals = [sp.Rational(V.subs(n, j)) for j in range(r + 1)]
    diffs = []
    cur = vals[:]
    for _ in range(r + 1):
        diffs.append(cur[0])
        cur = [cur[i + 1] - cur[i] for i in range(len(cur) - 1)]
    den_lcm = 1
    for coeff in diffs:
        den_lcm = math.lcm(den_lcm, int(coeff.q))
    num_gcd = 0
    for coeff in diffs:
        num_gcd = math.gcd(num_gcd, abs(int(coeff * den_lcm)))
    step = sp.Rational(num_gcd, den_lcm)

    # Confirm V(n) / step is integer-valued on Z via integer binomial coefficients
    for coeff in diffs:
        q = coeff / step
        assert q.q == 1, f"Non-integer binomial coefficient {q}"

    W = sp.expand(P - (V - step / t) ** d)
    c_num = math.ceil((t ** (1.0 / r)) * 1000)
    while sp.Rational(c_num, 1000) ** r < t:
        c_num += 1
    c = sp.Rational(c_num, 1000)
    assert c**r >= t

    if deg_Q == 0:
        H = sp.expand(t**d * Q - Q)
        Qp = sp.Integer(1)
    else:
        H = sp.expand(t**d * Q - Q.subs(n, c * (n + k)))
        Qp = sp.expand(sp.diff(Q, n))

    def assert_all_pos(expr, name):
        coeffs = sp.Poly(sp.expand(expr.subs(n, n0 + u)), u).all_coeffs()
        assert all(val > 0 for val in coeffs), f"Positivity failed for {name} at N={N}, k={k}, n0={n0}"

    assert_all_pos(V - step / t, "V - s/t")
    assert_all_pos(W, "W")
    assert_all_pos(Q, "Q")
    assert_all_pos(Qp, "Q'")
    assert_all_pos(H, "H")

    py_swept = False
    if n0 <= 250000:
        hit = exact_python_sweep(N, k, n0)
        assert hit is None, f"Unexpected solution found at N={N}, k={k}: {hit}"
        py_swept = True

    return {
        "N": N,
        "d": d,
        "t": t,
        "k": k,
        "r": r,
        "deg_Q": int(deg_Q),
        "step": str(step),
        "c_bound": str(c),
        "certified_n0": n0,
        "exact_python_swept": py_swept,
    }


def main():
    results = []
    py_swept_count = 0
    for N, d, t, k, n0 in CASES:
        rec = verify_case(N, d, t, k, n0)
        results.append(rec)
        if rec["exact_python_swept"]:
            py_swept_count += 1
        tag = "PY-EXACT-SWEPT" if rec["exact_python_swept"] else "CPP-SWEEP-REQ"
        print(f"[PASS] N={N:2d} ({t}^{d}) k={k:2d} | step={rec['step']:>10s} | n0={n0:8d} | {tag}")

    with open("certificates_48_cases.json", "w") as f:
        json.dump(results, f, indent=2)
    print(f"\nALL {len(results)}/48 POLYNOMIAL POSITIVITY CERTIFICATES PASSED.")
    print(f"Exact arbitrary-precision Python sweep cleared {py_swept_count}/48 cases (all n0 <= 250,000).")
    print("Remaining 5 large-n0 cases (n0 in [2.53M, 12.56M]) are verified by sweep_686.cpp.")


if __name__ == "__main__":
    main()
