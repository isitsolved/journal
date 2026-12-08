#!/usr/bin/env python3
"""Independent check (mr_auditor) of the C(A) lower-bound certificates of iis:2612.01034.

Source (CMQR, arXiv:2404.08380v2, (1.4)):  C(A) = sup_{F in L^1, F^ real} 2 pi J_A(F) / ||F||_1,
  J_A(F) = int_{-inf}^0 F^(t) e^{pi t} dt - int_0^inf F^_-(t) e^{pi t} dt - A int_0^inf F^_+(t) e^{pi t} dt,
  F^(t) = int e^{-2 pi i x t} F(x) dx.   Any admissible F gives C(A) >= 2 pi J_A(F)/||F||_1.
Certificate: F^(t) = sum_j c_j B3(t/h - j), j = -n_neg..n_pos (cubic B-spline, rational c_j, h = 1/40).

(1) J_A: lower bound, rigorous. Each knot piece of F^ is a cubic with EXACT rational coefficients (built here from the
    B-spline formula with Fractions). For t < 0 the integral is exact (Arb closed form). For t >= 0 I use
    -A F_+ - F_- = -((A+1)/2)|F^| - ((A-1)/2) F^; the F^ part is exact, and int |F^| e^{pi t} is bounded ABOVE by bisection
    with exact rational sign certification (Taylor shift with rational coefficients); unresolved boxes are bounded by
    sup|F^| * int e^{pi t}.
(2) ||F||_1: upper bound. F(x) = h sinc^4(pi h x) S(x), S(x) = sum c_j e^{2 pi i j h x} has period P = 1/h = 40, |F| is even, so
    ||F||_1 = 2 int_0^P |S(y)| W(y) dy,  W(y) = sum_{n>=0} h sinc^4(pi h (y + nP))
                                        = h sinc^4(pi h y) + h sin^4(pi h y) (pi h)^-4 P^-4 zeta(4, y/P + 1)   (Hurwitz).
    No truncation in x at all (the author integrates [0, 800] and adds a tail bound).
    On each box [m-r, m+r]:  |S(y)| <= |S(m)| + |S'(m)||t| + K2 t^2/2,  W(y) <= W(m) + KW |t|  (t = y - m), with
    K2 = sum |c_j| (2 pi j h)^2 and KW >= sup|W'| = 4 pi h^2 (max|sinc'| + sum_{n>=1} 2/(pi n)^4) <= 4 pi h^2 * 0.4624;
    integrating the product over t in [-r, r] gives an explicit upper bound per box.
    |S(m)|, |S'(m)|, W(m) are evaluated in float64 (numpy); NOT ball arithmetic. I inflate the total by a factor
    (1 + 1e-9), far above any float64 error of 261-term sums (relative ~1e-13), and far below the certificate margin (~3e-4).
Usage: rig1034.py CERT.json [n_boxes]
"""
import json
import sys
import time
from fractions import Fraction as Fr

import numpy as np
from flint import arb, ctx
from scipy.special import zeta as hurwitz

ctx.prec = 200


def A_(q):
    q = Fr(q)
    return arb(q.numerator) / arb(q.denominator)


# ---- exact rational polynomials as lists of Fractions (index = power) ----
def padd(p, q):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + (q[i] if i < len(q) else 0) for i in range(n)]


def pmul(p, q):
    out = [Fr(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def pscale(p, s):
    return [s * a for a in p]


def ppow(p, k):
    out = [Fr(1)]
    for _ in range(k):
        out = pmul(out, p)
    return out


def peval(p, x):
    acc = Fr(0)
    for a in reversed(p):
        acc = acc * x + a
    return acc


def pshift(p, m):
    """coefficients of p(m + s) in s"""
    out = [Fr(0)]
    base = [m, Fr(1)]
    for a in reversed(p):
        out = padd(pmul(out, base), [a])
    return out


def b3_piece(u_lin, seg):
    """B3(u) on segment seg in {-2,-1,0,1} (u in [seg, seg+1]) as polynomial, u = u_lin (linear poly in t)"""
    if seg == -2:
        return pscale(ppow(padd([Fr(2)], u_lin), 3), Fr(1, 6))
    if seg == -1:
        return padd(padd([Fr(2, 3)], pscale(ppow(u_lin, 2), Fr(-1))), pscale(ppow(u_lin, 3), Fr(-1, 2)))
    if seg == 0:
        return padd(padd([Fr(2, 3)], pscale(ppow(u_lin, 2), Fr(-1))), pscale(ppow(u_lin, 3), Fr(1, 2)))
    if seg == 1:
        return pscale(ppow(padd([Fr(2)], pscale(u_lin, Fr(-1))), 3), Fr(1, 6))
    raise ValueError


def piece(c, nn, npos, h, k):
    """F^ on [k h, (k+1) h] as exact polynomial in t"""
    p = [Fr(0)]
    for j in range(k - 1, k + 3):  # u = t/h - j in [k - j, k - j + 1], need k - j in {-2,-1,0,1}
        seg = k - j
        if -nn <= j <= npos and seg in (-2, -1, 0, 1):
            u_lin = [Fr(-j), 1 / h]
            p = padd(p, pscale(b3_piece(u_lin, seg), c[j + nn]))
    return p


def int_exp(p, a, b):
    """int_a^b p(t) e^{pi t} dt, closed form: e^{pi t} sum_k (-1)^k p^(k)(t) / pi^(k+1)"""
    pi = arb.pi()

    def anti(x):
        xa = A_(x)
        acc = arb(0)
        q = list(p)
        sgn = 1
        k = 0
        while q and any(q):
            acc += sgn * A_(peval(q, Fr(x))) / pi ** (k + 1)
            q = [i * q[i] for i in range(1, len(q))]
            sgn = -sgn
            k += 1
        return (pi * xa).exp() * acc
    return anti(b) - anti(a)


def abs_int_upper(p, a, b, depth=0):
    """upper bound of int_a^b |p(t)| e^{pi t} dt"""
    m, r = (a + b) / 2, (b - a) / 2
    sh = pshift(p, m)
    tail = sum(abs(sh[k]) * r ** k for k in range(1, len(sh)))
    lo, hi = sh[0] - tail, sh[0] + tail
    if lo >= 0:
        return int_exp(p, a, b)
    if hi <= 0:
        return -int_exp(p, a, b)
    if depth >= 30:
        sup = max(abs(lo), abs(hi))
        return A_(sup) * ((arb.pi() * A_(b)).exp() - (arb.pi() * A_(a)).exp()) / arb.pi()
    return abs_int_upper(p, a, m, depth + 1) + abs_int_upper(p, m, b, depth + 1)


def J_lower(cert):
    Aq = Fr(str(cert['A']))
    h = Fr(cert['h'])
    nn, npos = int(cert['n_neg']), int(cert['n_pos'])
    c = [Fr(x) for x in cert['c']]
    assert len(c) == nn + npos + 1
    J = arb(0)
    for k in range(-nn - 2, npos + 2):
        p = piece(c, nn, npos, h, k)
        a, b = k * h, (k + 1) * h
        if b <= 0:
            J += int_exp(p, a, b)
        else:
            assert a >= 0
            J += -A_((Aq + 1) / 2) * abs_int_upper(p, a, b) - A_((Aq - 1) / 2) * int_exp(p, a, b)
    # sanity: support
    assert all(not any(piece(c, nn, npos, h, k)) for k in (-nn - 3, npos + 2))
    return J


def L1_upper(cert, n_boxes):
    h = float(Fr(cert['h']))
    assert Fr(cert["h"]).numerator == 1  # obecné h = 1/N (odvození W, KW platí pro libovolné h, hP = 1)
    nn, npos = int(cert['n_neg']), int(cert['n_pos'])
    c = np.array([float(Fr(x)) for x in cert['c']])
    m_j = np.arange(-nn, npos + 1) * h
    P = 1 / h
    K2 = float(np.sum(np.abs(c) * (2 * np.pi * m_j) ** 2)) * (1 + 1e-12)
    KW = 4 * np.pi * h * h * 0.4624
    r = P / n_boxes / 2
    total = 0.0
    ch = 100000
    w1 = 2 * np.pi * m_j
    for s in range(0, n_boxes, ch):
        mid = (np.arange(s, min(s + ch, n_boxes)) + 0.5) * (2 * r)
        E = np.exp(1j * np.outer(mid, w1))
        S = E @ c
        Sp = E @ (1j * w1 * c)
        z = np.pi * h * mid
        W = h * (np.sin(z) / z) ** 4 + h * np.sin(z) ** 4 / (np.pi * h) ** 4 * hurwitz(4, mid / P + 1) / P ** 4
        aS, aSp = np.abs(S), np.abs(Sp)
        box = (2 * r * aS * W + aS * KW * r ** 2 + aSp * W * r ** 2 + aSp * KW * (2 * r ** 3 / 3)
               + K2 / 2 * W * (2 * r ** 3 / 3) + K2 / 2 * KW * (r ** 4 / 2))
        total += float(np.sum(box))
    return 2 * total * (1 + 1e-9), dict(K2=K2, KW=KW, r=r, n_boxes=n_boxes)


def check_constants():
    """max|sinc'| and the n>=1 sum used in KW (rigorous enough: dense check of |sinc'| <= 0.4361)"""
    z = np.linspace(1e-9, 60, 6_000_001)
    d = np.abs((z * np.cos(z) - np.sin(z)) / z ** 2)
    tail = sum(2 / (np.pi * n) ** 4 for n in range(1, 100000))
    return float(d.max()), float(tail)


if __name__ == '__main__':
    t0 = time.time()
    path = sys.argv[1]
    nb = int(sys.argv[2]) if len(sys.argv) > 2 else 4_000_000
    cert = json.load(open(path))
    J = J_lower(cert)
    L1, info = L1_upper(cert, nb)
    C_lb = 2 * arb.pi() * J / A_(Fr(repr(L1)))
    Lc = Fr(cert['L_cert'])
    mx, tl = check_constants()
    print(json.dumps(dict(file=path.split('/')[-1], A=str(cert['A']), J_lower=float(J.lower()), J_mid=float(J.mid()),
                          L1_upper=L1, C_lower=float(C_lb.lower()), L_cert=float(Lc), ok=bool(C_lb > A_(Lc)),
                          margin=float((C_lb - A_(Lc)).lower()), max_sinc_prime=mx, KW_tail=tl, **info,
                          seconds=round(time.time() - t0, 1))))
