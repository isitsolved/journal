#!/usr/bin/env python3
"""EP1 primal (CMQR arXiv:2404.08380 (1.4)) by smoothed L-BFGS: maximize 2 pi J_A / ||F||_1 over cubic B-spline F^
(h = 1/40, j = -nn..npos), smoothing |.| and min with eps -> 0 (continuation). Candidate only; certified by rig1034.py.
Usage: lb_ca.py A START.json OUT.json [Ny]"""
import json, sys, time
from fractions import Fraction as Fr
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize
from scipy.special import zeta as hz

A = float(Fr(sys.argv[1])); start = json.load(open(sys.argv[2])); out = sys.argv[3]
Ny = int(sys.argv[4]) if len(sys.argv) > 4 else 16000
nn, npos = int(start['n_neg']), int(start['n_pos'])
h = 1 / 40; P = 1 / h; j = np.arange(-nn, npos + 1)
c0 = np.array([float(Fr(x)) for x in start['c']])

def B3(u):
    u = np.abs(u); return np.where(u < 1, 2/3 - u**2 + u**3/2, np.where(u < 2, (2-u)**3/6, 0.0))

g = np.array([quad(lambda t: float(B3(t / h - jj)) * np.exp(np.pi * t), (jj - 2) * h, min((jj + 2) * h, 0.0),
                   epsabs=1e-15, limit=100)[0] if jj - 2 < 0 else 0.0 for jj in j])
ntq = 32 * (npos + 2); dt = (npos + 2) * h / ntq; tq = (np.arange(ntq) + 0.5) * dt
Bt = B3(tq[:, None] / h - j[None, :]); wt = dt * np.exp(np.pi * tq)
y = (np.arange(Ny) + 0.5) * (P / Ny); z = np.pi * h * y
W = h * (np.sin(z) / z) ** 4 + h * np.sin(z) ** 4 / (np.pi * h) ** 4 * hz(4, y / P + 1) / P ** 4
wy = 2 * W * (P / Ny)
E = np.exp(2j * np.pi * np.outer(y, j * h)); Er, Ei = E.real.copy(), E.imag.copy()

def parts(c, eps):
    Sr, Si = Er @ c, Ei @ c
    m = np.sqrt(Sr * Sr + Si * Si + eps * eps)
    L1 = wy @ m; dL1 = Er.T @ (wy * Sr / m) + Ei.T @ (wy * Si / m)
    f = Bt @ c; a, b = -A * f, f                       # min(a,b) = (a+b)/2 - |a-b|/2, smoothed
    d = a - b; sd = np.sqrt(d * d + eps * eps)
    J = g @ c + wt @ ((a + b) / 2 - sd / 2)
    dmin = (-A + 1) / 2 - (d / sd) * (-A - 1) / 2
    dJ = g + Bt.T @ (wt * dmin)
    return J, dJ, L1, dL1

def true_ratio(c):
    S = E @ c; f = Bt @ c
    return 2 * np.pi * (g @ c + wt @ np.minimum(-A * f, f)) / (wy @ np.abs(S))

c = c0 / np.max(np.abs(c0)); t0 = time.time()
print(f'start ratio {true_ratio(c):.7f}', flush=True)
for eps in [float(e) for e in (sys.argv[5] if len(sys.argv) > 5 else "1e-7,1e-8").split(",")]:
    def fun(x):
        J, dJ, L1, dL1 = parts(x, eps)
        r = 2 * np.pi * J / L1
        return -r, -2 * np.pi * (dJ / L1 - J * dL1 / L1 ** 2)
    res = minimize(fun, c, jac=True, method='L-BFGS-B', options=dict(maxiter=1500, maxcor=30, ftol=1e-15, gtol=1e-12))
    c = res.x / np.max(np.abs(res.x))
    print(f'eps {eps:.0e}: smoothed {-res.fun:.7f}  true {true_ratio(c):.7f}  it {res.nit}  {time.time()-t0:.0f}s', flush=True)
json.dump(dict(type='ep1_primal_bspline', A=sys.argv[1], L_cert='0', n_neg=nn, n_pos=npos, h='1/40', X_max=800,
               c=[str(Fr(float(x)).limit_denominator(10**12)) for x in c]), open(out, 'w'))
print('saved', out, f'ratio~ {true_ratio(c):.7f}')
