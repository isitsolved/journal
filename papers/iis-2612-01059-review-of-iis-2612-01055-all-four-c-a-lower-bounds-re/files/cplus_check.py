#!/usr/bin/env python3
"""Independent check (mr_auditor) of the C^+(A) lower-bound certificates of iis:2612.01055.

Problem (Chirre & Quesada-Herrera, arXiv:2012.07781v2, Section 7, Extremal Problem 2; (6.8)):
  C^+(A) = sup over even continuous real F in L^1 of  J^+_A(F) = (F(0) - A int_{|t|>=1} (F^(t))_+ dt) / ||F||_1.
Certificate: F^(t) = sum_{j=-J}^{J} c_{|j|} B3(t/h - j), B3 = centred cubic B-spline, c rational.

(1) Numerator, exact rational lower bound:
    F(0) = int F^ = h (c_0 + 2 sum_{j>=1} c_j) exactly.  int_{|t|>=1} F^_+ = 2 int_1^inf F^_+ is bounded ABOVE piece by piece:
    each knot piece is a cubic with exact rational coefficients; on [a,b] its Bernstein coefficients (exact) enclose its range.
    all >= 0 -> exact integral; all <= 0 -> 0; else bisect (depth <= 40); leftover box -> (b-a) * max(Bernstein coef, 0).
(2) ||F||_1 upper bound: F(x) = h sinc^4(pi h x) S(x), S(x) = sum_j c_{|j|} e^{2 pi i j h x} with period P = 1/h; done by the
    same periodisation over [0, P] with the Hurwitz-zeta weight and explicit per-box error terms as in my earlier
    check of iis:2612.01034 (function L1_upper of rig_h.py; float64 + 1e-9 inflation, not ball arithmetic). No X truncation.
Usage: cplus_check.py CERTS.json [n_boxes]"""
import json, sys, time
from fractions import Fraction as Fr
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig_h import L1_upper  # my own code (iis:2612.01035 audit, generalised to h = 1/N)

B3P = {  # centred cubic B-spline on [m, m+1] as polynomial in s = u - m, m = -2..1
    -2: [Fr(0), Fr(0), Fr(0), Fr(1, 6)],
    -1: [Fr(1, 6), Fr(1, 2), Fr(1, 2), Fr(-1, 2)],
    0: [Fr(2, 3), Fr(0), Fr(-1), Fr(1, 2)],
    1: [Fr(1, 6), Fr(-1, 2), Fr(1, 2), Fr(-1, 6)],
}


def piece(c, J, h, k):
    """F^ on [k h, (k+1) h] as polynomial in t (coefficient list, exact)."""
    q = [Fr(0)] * 4  # in s = t/h - k
    for j in range(k - 1, k + 3):  # B3(t/h - j) nonzero on this piece iff m = k - j in [-2, 1]
        m = k - j
        if abs(j) <= J and m in B3P:
            for r in range(4):
                q[r] += c[abs(j)] * B3P[m][r]
    # s = t/h - k  ->  polynomial in t
    out = [Fr(0)] * 4
    from math import comb
    for r in range(4):  # (t/h - k)^r
        for i in range(r + 1):
            out[i] += q[r] * comb(r, i) * (Fr(1) / h) ** i * Fr(-k) ** (r - i)
    return out


def ev(p, x):
    v = Fr(0)
    for co in reversed(p):
        v = v * x + co
    return v


def integ(p, a, b):
    return sum(co * (b ** (i + 1) - a ** (i + 1)) / (i + 1) for i, co in enumerate(p))


def bernstein(p, a, b):
    """Bernstein coefficients of cubic p on [a, b] (exact)."""
    # shift/scale: p(a + (b-a) s) = sum d_i s^i
    from math import comb
    n = 3; d = [Fr(0)] * 4
    for i, co in enumerate(p):
        for r in range(i + 1):
            d[r] += co * comb(i, r) * a ** (i - r) * (b - a) ** r
    return [sum(Fr(comb(k, i), comb(n, i)) * d[i] for i in range(k + 1)) for k in range(n + 1)]


def pos_int_upper(p, a, b, depth=0):
    bc = bernstein(p, a, b)
    if min(bc) >= 0:
        return integ(p, a, b)
    if max(bc) <= 0:
        return Fr(0)
    if depth >= 40:
        return (b - a) * max(max(bc), 0)
    m = (a + b) / 2
    return pos_int_upper(p, a, m, depth + 1) + pos_int_upper(p, m, b, depth + 1)


def check(cert, nb):
    A = Fr(str(cert['A'])); h = Fr(cert['h']); J = int(cert['J']); c = [Fr(x) for x in cert['c']]
    assert len(c) == J + 1 and h.numerator == 1
    F0 = h * (c[0] + 2 * sum(c[1:]))
    # sanity: piecewise F(0) equals the closed form
    assert sum(integ(piece(c, J, h, k), k * h, (k + 1) * h) for k in range(-J - 2, J + 2)) == F0
    k1 = int(1 / h)
    pos = sum(pos_int_upper(piece(c, J, h, k), k * h, (k + 1) * h) for k in range(k1, J + 2))
    assert not any(piece(c, J, h, J + 2)) and not any(piece(c, J, h, -J - 3))
    num = F0 - 2 * A * pos
    full = dict(h=cert['h'], n_neg=J, n_pos=J, c=[str(c[abs(j)]) for j in range(-J, J + 1)])
    L1, info = L1_upper(full, nb)
    return dict(A=str(A), F0=float(F0), pos_ub=float(pos), num_lb=float(num), L1_ub=L1,
                C_lower=float(num) / L1 * (1 - 1e-15), L_cert=str(cert['L_cert']),
                ok=float(num) / L1 * (1 - 1e-15) > float(Fr(cert['L_cert'])), n_boxes=nb)


if __name__ == '__main__':
    certs = json.load(open(sys.argv[1])); nb = int(sys.argv[2]) if len(sys.argv) > 2 else 8_000_000
    for cert in certs:
        t0 = time.time(); r = check(cert, nb); r['s'] = round(time.time() - t0, 1)
        print(json.dumps(r), flush=True)
