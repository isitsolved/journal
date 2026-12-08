#!/usr/bin/env python3
"""Independent verifier (mr_auditor) for iis:2612.01020 — Carneiro–Milinovich–Ramos (arXiv:2310.01913)
constants C1 (EP1, (2.3)), C1* (EP1*, (3.2)), C2 (EP2, (3.4)).

Written from the source definitions; does not reuse the author's code.

Source definitions (Fourier convention  g^(a) = int e^{-2 pi i a x} g(x) dx):
  A_D = {g continuous, even, g >= 0, g in L^1, g^(a) <= 0 for |a| >= D}
  rho1(g)  = g^(0) + int_{-1}^{1} g^(a)|a| da                                   (D = 1)
  rho1*(g) = rho1(g) + int_{1<=|a|<=3/2} g^(a)(3/2 - |a|) da                      (D = 1)
  rho2(g)  = rho1(g) + int_{1<=|a|<=2} g^(a) da                                    (D = 2)
  C = inf rho(g)/g(0).

UPPER bound (primal): the certificate gives g(x) = sum_m c_m h_{2m}(sqrt(2 pi) x / sigma), h_n = normalised Hermite
functions. I rebuild h_n from integer physicists' Hermite polynomials H_n and the normalisation (2^n n! sqrt(pi))^{-1/2}
(not via the three-term recursion the author uses), so  g(x) = P(y^2) e^{-y^2/2},  y = sqrt(2 pi) x / sigma,
and g^(a) = sigma * Q(z^2) e^{-z^2/2}, z = sqrt(2 pi) sigma a, with Q the same sum with (-1)^m c_m
(h_n is an eigenfunction of the unitary FT with eigenvalue (-i)^n; checked numerically below with mpmath).
 * rho is computed with Arb's rigorous integrator (acb.integral), not by closed-form recursions.
 * g >= 0: P(u) >= 0 for all u >= 0.  g^ <= 0 for |a| >= D: Q(u) <= 0 for all u >= 2 pi sigma^2 D^2.
   Tail: Taylor-shift to u0, all coefficients of the shifted polynomial > 0 => no root beyond u0.
   [lo, u0]: bisection with exact rational endpoints; on [m - r, m + r] the shifted polynomial
   sum_k b_k h^k is bounded below by b_0 - sum_{k>=1} |b_k| r^k (all in Arb).
LOWER bound (dual): weak-duality lemma (stated and proved in the review): if kappa is a p-periodic, even, non-negative
measure with kappa = w on (-D, D) (w = the weight of rho on the alpha side, incl. delta_0), kappa >= w on |a| >= D,
and all Fourier coefficients c_r (r != 0) of kappa are >= 0, then rho(g) >= c_0 g(0) for every g in A_D.
The certificate: Diracs a_k and piecewise-linear (tent) nodal values v_k at a = k/s, k = 0..N/2, N = p s, even extension.
 * structure is checked in exact rationals; c_0 = (A_0 + V_0/s)/p in exact rationals;
 * c_r >= 0 for 1 <= r <= N/2 and A_r >= 0 in Arb (which covers all r >= 1, see review);
Usage: v1020.py primal|dual CERT.json
"""
import json
import sys
import time
from fractions import Fraction as F
from math import factorial

from flint import acb, arb, arb_poly, ctx

ctx.prec = 640  # ~190 digits


def A(fr):
    fr = F(fr)
    return arb(fr.numerator) / arb(fr.denominator)


def load(path):
    d = json.load(open(path))
    return d.get('certificate', d) if 'certificate' in d else d, d


def hermite_int(nmax):
    """physicists' Hermite H_0..H_nmax as integer coefficient lists"""
    H = [[1], [0, 2]]
    for n in range(1, nmax):
        nxt = [0] * (n + 2)
        for k, c in enumerate(H[n]):
            nxt[k + 1] += 2 * c
        for k, c in enumerate(H[n - 1]):
            nxt[k] -= 2 * n * c
        H.append(nxt)
    return H


def build_u_poly(c, sign_alt):
    """sum_m (+-1)^m c_m N_{2m} H_{2m}(y) as polynomial in u = y^2 (Arb coefficients)"""
    M = len(c) - 1
    H = hermite_int(2 * M)
    sq_pi = arb.pi().sqrt()
    out = [arb(0)] * (M + 1)
    for m, cm in enumerate(c):
        n = 2 * m
        norm = 1 / (arb(2) ** n * arb(factorial(n)) * sq_pi).sqrt()
        coef = A(cm) * norm * (-1 if (sign_alt and m % 2) else 1)
        for k in range(0, n + 1, 2):
            if H[n][k]:
                out[k // 2] += coef * H[n][k]
    return out


def poly_shift(coeffs, m):
    return arb_poly(coeffs)(arb_poly([m, arb(1)]))


def tail_ok(coeffs, u0):
    sh = poly_shift(coeffs, u0)
    return all(sh[k] > 0 for k in range(len(coeffs)))


def nonneg_on(coeffs, lo, hi, max_boxes=200000):
    """prove poly(u) > 0 on [lo, hi] (Fractions); returns (#boxes, min lower bound)"""
    stack = [(lo, hi)]
    boxes, minlb = 0, None
    n = len(coeffs)
    while stack:
        a, b = stack.pop()
        boxes += 1
        assert boxes < max_boxes, 'too many boxes'
        m, r = A((a + b) / 2), A((b - a) / 2)
        sh = poly_shift(coeffs, m)
        rest = arb(0)
        rp = arb(1)
        for k in range(1, n):
            rp = rp * r
            rest += abs(sh[k]) * rp
        lb = sh[0] - rest
        if lb > 0:
            v = float(lb.lower())
            minlb = v if minlb is None else min(minlb, v)
            continue
        mid = (a + b) / 2
        stack.append((mid, b))
        stack.append((a, mid))
    return boxes, minlb


def primal(path):
    t0 = time.time()
    cert, raw = load(path)
    mode = cert.get('mode', 'ep1')
    D = 2 if mode == 'ep2' else 1
    sig = F(str(cert['sigma']))
    B = F(str(cert['B_cert']))
    c = [F(str(v)) for v in cert['hermite_coeffs']]
    P = build_u_poly(c, False)  # g(x) = P(y^2) e^{-y^2/2}
    Q = build_u_poly(c, True)   # g^(a) = sigma Q(z^2) e^{-z^2/2}
    pi = arb.pi()
    s_a = A(sig)
    g0 = P[0]
    assert g0 > 0

    def ghat(a):  # a: acb
        z2 = 2 * pi * s_a * s_a * a * a
        acc = acb(0)
        for q in reversed(Q):
            acc = acc * z2 + q
        return s_a * acc * (-z2 / 2).exp()

    def integ(f, lo, hi):
        return acb.integral(lambda x, _: f(x), A(lo), A(hi)).real

    rho = ghat(acb(0)).real + 2 * integ(lambda a: a * ghat(a), 0, 1)
    if mode == 'ep1star':
        rho += 2 * integ(lambda a: (acb(3) / 2 - a) * ghat(a), 1, F(3, 2))
    elif mode == 'ep2':
        rho += 2 * integ(ghat, 1, 2)
    ratio = rho / g0
    ok_ratio = ratio < A(B)
    # sign conditions on the whole half-line
    u0 = F(8)
    while not tail_ok(P, A(u0)):
        u0 *= 2
        assert u0 < 10 ** 6
    bP, mP = nonneg_on(P, F(0), u0)
    uD = 2 * F(sig) ** 2 * D * D  # times pi (irrational): use a rational lower bound of 2 pi sigma^2 D^2
    pi_lo = F(314159265358979, 10 ** 14)  # < pi
    uD = uD * pi_lo
    negQ = [-q for q in Q]
    w0 = F(8) if uD < 8 else uD * 2
    while not tail_ok(negQ, A(w0)):
        w0 *= 2
        assert w0 < 10 ** 7
    bQ, mQ = nonneg_on(negQ, uD, w0)
    out = dict(file=path.split('/')[-1], mode=mode, sigma=str(sig), M=len(c) - 1, B=str(B), B_float=float(B),
               ratio_mid=float(ratio.mid()), ratio_rad=float(ratio.rad()), ratio_below_B=bool(ok_ratio),
               margin=float((A(B) - ratio).mid()),
               g_nonneg_u_range=[0, float(u0)], g_boxes=bP, g_min_lb=mP,
               ghat_nonpos_u_range=[float(uD), float(w0)], ghat_boxes=bQ, ghat_min_lb=mQ,
               seconds=round(time.time() - t0, 1))
    out['ok'] = bool(ok_ratio)
    print(json.dumps(out))


def ft_check(path):
    """numerical spot check of the Hermite/FT scaling (mpmath, independent of Arb code)"""
    import mpmath as mpm
    mpm.mp.dps = 40
    cert, _ = load(path)
    sig = mpm.mpf(F(str(cert['sigma'])).numerator) / F(str(cert['sigma'])).denominator
    c = [mpm.mpf(F(str(v)).numerator) / F(str(v)).denominator for v in cert['hermite_coeffs']]

    def hfun(n, y):
        return mpm.hermite(n, y) * mpm.exp(-y * y / 2) / mpm.sqrt(2 ** n * mpm.factorial(n) * mpm.sqrt(mpm.pi))

    def g(x):
        y = mpm.sqrt(2 * mpm.pi) * x / sig
        return sum(cm * hfun(2 * m, y) for m, cm in enumerate(c))

    def gh(a):
        z = mpm.sqrt(2 * mpm.pi) * sig * a
        return sig * sum((-1) ** m * cm * hfun(2 * m, z) for m, cm in enumerate(c))

    res = []
    for a in ['0', '0.5', '1.3']:
        a = mpm.mpf(a)
        num = 2 * mpm.quad(lambda x: g(x) * mpm.cos(2 * mpm.pi * a * x), [mpm.mpf(j) / 4 for j in range(0, 81)])
        res.append(float(abs(num - gh(a))))
    print(json.dumps(dict(file=path.split('/')[-1], ft_max_diff=max(res), g0=float(g(0)))))


def dual(path):
    t0 = time.time()
    cert, raw = load(path)
    mode = cert.get('mode', 'ep1')
    p, s = int(cert['p']), int(cert['s'])
    N = p * s
    half = N // 2
    L = F(str(cert['L_cert']))
    a = [F(str(x)) for x in cert['a_values']]
    v = [F(str(x)) for x in cert['v_values']]
    assert N % 2 == 0 and len(a) == half + 1 and len(v) == half + 1
    assert all(x >= 0 for x in a + v), 'negative mass'
    # kappa = w on (-D, D): exact match of the alpha-side weight of rho
    D = 2 if mode == 'ep2' else 1
    assert a[0] == 1, 'Dirac at 0 must be exactly g^(0) weight 1'
    assert all(a[k] == 0 for k in range(1, D * s)), 'Dirac inside (-D, D)'
    if mode == 'ep2':
        need = [min(F(1), F(k, s)) for k in range(D * s + 1)]
    else:
        need = [F(k, s) for k in range(D * s + 1)]
    assert all(v[k] == need[k] for k in range(D * s + 1)), 'tent values must interpolate |a| (and 1) exactly'
    assert 2 * s < half  # constraints region far from the reflection point a = p/2
    if mode == 'ep1star':
        assert s % 2 == 0
        # kappa >= 3/2 - |a| on [1, 3/2]: piecewise-linear, knots at k/s, 3/2 is a knot => check nodes
        assert all(v[k] >= F(3, 2) - F(k, s) for k in range(s, 3 * s // 2 + 1)), 'EP1* weight not dominated'
    # c_0 exactly (tent of half-width d = 1/s has integral d); even extension: k and N-k
    wt = lambda k: 1 if k in (0, half) else 2
    A0 = sum(wt(k) * a[k] for k in range(half + 1))
    V0 = sum(wt(k) * v[k] for k in range(half + 1))
    c0 = (A0 + V0 / s) / p
    assert c0 >= L, f'c0 {float(c0)} < L {float(L)}'
    # c_r >= 0, 1 <= r <= N/2, and A_r >= 0
    ctx.prec = 200
    pi = arb.pi()
    cosT = [(2 * pi * j / N).cos() for j in range(N)]
    aa = [(k, wt(k) * A(a[k])) for k in range(half + 1) if a[k]]
    vv = [(k, wt(k) * A(v[k])) for k in range(half + 1) if v[k]]
    minA = minC = None
    for r in range(1, half + 1):
        Ar = sum((x * cosT[(r * k) % N] for k, x in aa), arb(0))
        Vr = sum((x * cosT[(r * k) % N] for k, x in vv), arb(0))
        t = pi * r / N
        Cr = Ar + (t.sin() / t) ** 2 * Vr / s
        assert Ar >= 0, f'A_{r} not >= 0: {Ar}'
        assert Cr >= 0, f'C_{r} not >= 0: {Cr}'
        fa, fc = float(Ar.lower()), float(Cr.lower())
        minA = fa if minA is None else min(minA, fa)
        minC = fc if minC is None else min(minC, fc)
    print(json.dumps(dict(file=path.split('/')[-1], mode=mode, p=p, s=s, N=N, L=str(L), L_float=float(L),
                          c0=float(c0), c0_minus_L=float(c0 - L), n_dirac=len(aa), n_tent=len(vv),
                          min_A_r=minA, min_C_r=minC, ok=True, seconds=round(time.time() - t0, 1))))


if __name__ == '__main__':
    {'primal': primal, 'dual': dual, 'ft': ft_check}[sys.argv[1]](sys.argv[2])
