#!/usr/bin/env python3
"""Independent check (mr_auditor) of upper bounds C+(A) <= U (nm001 phase 83), C+(A) from Chirre-Quesada-Herrera
arXiv:2012.07781 Extremal Problem 2:  C+(A) = sup_F (F(0) - A int_{|t|>1} (F^)_+) / ||F||_1, F even, continuous, L^1.
Weak duality (proved in the paper text): if psi is even, bounded, in L^1, psi = 1 on [-1,1] and 1-A <= psi <= 1 on |t|>1, then
  F(0) - A int_{|t|>1} F^_+ <= int F^ psi = int F psi^ <= ||F||_1 sup|psi^|,  so  C+(A) <= sup_x |psi^(x)|.
Certificate: psi = 1 on [0,1), then piecewise linear through (t_i, p_i), t_0 = 1, ..., t_n = 40, p_n = 0; psi = 0 beyond 40.
psi^(x) = 2 int_0^40 psi(t) cos(2 pi x t) dt in closed form.  Bound on [0, X0]: grid boxes [m-r, m+r] with
|psi^(m+h)| <= |psi^(m)| + r |psi^'(m)| + r^2 M2/2,  M2 = 8 pi^2 int_0^40 t^2 |psi| (exact for PWL, via Fractions);
beyond X0:  |psi^(x)| <= TV/(pi x), TV = total variation of psi on [0, inf) (one integration by parts).
float64 + inflation 1e-9 relative (not ball arithmetic).   Usage: check_cplus_dual.py CERTS.json"""
import json, sys
from fractions import Fraction as Fr
import numpy as np


def pieces(t, p):
    T = [Fr(0)] + t; P = [Fr(1)] + p  # piece 0: [0,1] constant 1 (P at right is replaced below)
    segs = [(Fr(0), Fr(1), Fr(1), Fr(1))]
    for i in range(len(t) - 1):
        segs.append((t[i], t[i + 1], p[i], p[i + 1]))
    return segs


def int_t2_abs(segs):
    s = Fr(0)
    for a, b, pa, pb in segs:
        # |linear| on [a,b]: split at root
        if pa * pb < 0:
            c = a + (b - a) * pa / (pa - pb)
            parts = [(a, c, pa, Fr(0)), (c, b, Fr(0), pb)]
        else:
            parts = [(a, b, pa, pb)]
        for u, v, pu, pv in parts:
            sl = (pv - pu) / (v - u) if v != u else Fr(0)
            al = pu - sl * u  # p(t) = al + sl t
            I = al * (v ** 3 - u ** 3) / 3 + sl * (v ** 4 - u ** 4) / 4
            s += abs(I)
    return s


def psihat(segs, x):
    x = np.asarray(x, float); w = 2 * np.pi * x
    out = np.zeros_like(x); d = np.zeros_like(x)
    small = w == 0
    ws = np.where(small, 1.0, w)
    for a, b, pa, pb in segs:
        a, b, pa, pb = float(a), float(b), float(pa), float(pb)
        sl = (pb - pa) / (b - a); al = pa - sl * a
        # int (al + sl t) cos(w t) dt = [(al+sl t) sin(wt)/w + sl cos(wt)/w^2]
        F = lambda tt: (al + sl * tt) * np.sin(ws * tt) / ws + sl * np.cos(ws * tt) / ws ** 2
        val = F(b) - F(a)
        val = np.where(small, al * (b - a) + sl * (b * b - a * a) / 2, val)
        out += 2 * val
        # derivative wrt x: d/dx int psi cos(2 pi x t) = -2 pi int t psi sin(w t)
        # int (al t + sl t^2) sin(w t) dt
        G = lambda tt: (-(al * tt + sl * tt ** 2) * np.cos(ws * tt) / ws + (al + 2 * sl * tt) * np.sin(ws * tt) / ws ** 2
                        + 2 * sl * np.cos(ws * tt) / ws ** 3)
        dv = np.where(small, 0.0, G(b) - G(a))
        d += 2 * (-2 * np.pi) * dv
    return out, d


d = json.load(open(sys.argv[1]))
for c in d['certificates']:
    A = Fr(c['A']); U = Fr(c['U_cert'])
    t = [Fr(x) for x in c['t_knots']]; p = [Fr(x) for x in c['p_values']]
    assert t[0] == 1 and t[-1] == 40 and p[-1] == 0 and all(t[i] < t[i + 1] for i in range(len(t) - 1))
    assert all(1 - A <= v <= 1 for v in p), 'constraint 1-A <= psi <= 1 violated'
    segs = pieces(t, p)
    M2 = float(8 * np.pi ** 2) * float(int_t2_abs(segs)) * 1.000001
    TV = float(abs(1 - p[0]) + sum(abs(p[i + 1] - p[i]) for i in range(len(p) - 1)))
    Uf = float(U) / (1 + 1e-9)
    X0 = TV / (np.pi * Uf) * 1.0001
    worst = 0.0; argw = None; nbox = 0
    # adaptive: start with coarse boxes, refine failing ones
    r = 1e-3
    mids = np.arange(r, X0 + r, 2 * r)
    while len(mids):
        f, fp = psihat(segs, mids)
        mx = np.abs(f)
        b = mx + r * np.abs(fp) + r * r * M2 / 2
        nbox += len(mids)
        ok = b <= Uf
        i = np.argmax(mx); 
        if mx[i] > worst: worst, argw = float(mx[i]), float(mids[i])
        bad = mids[~ok]
        if len(bad) == 0:
            break
        r /= 4
        mids = (bad[:, None] + np.array([-3, -1, 1, 3])[None, :] * r).ravel()
        if r < 1e-12:
            raise SystemExit(f'A={c["A"]}: cannot certify near x={bad[:5]}')
    print(f"A={c['A']:>3}  U={float(U):.5f}  psi^(0)={psihat(segs, [0.0])[0][0]:.9f}  max|psi^| sampled={worst:.9f} at x={argw:.5f}  "
          f"certified sup|psi^| <= U on [0,{X0:.2f}] ({nbox} boxes), tail TV/(pi x) with TV={TV:.3f}; M2={M2:.3g}  OK", flush=True)
