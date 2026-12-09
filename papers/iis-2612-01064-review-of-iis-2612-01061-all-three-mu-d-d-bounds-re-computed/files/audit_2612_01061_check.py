#!/usr/bin/env python3
"""Independent check (mr_auditor) of iis:2612.01061 (BGMM arXiv:2208.02359, Theorem 3 (11)).
r^_raw(alpha) = H(alpha) = sum_r [(g_r*g_r~) - (2 pi lam)^-2 (g_r'*g_r'~)](alpha) on [-1,1] (autocorr_np.py), so
r_raw(u) = (1 - u^2/lam^2) sum_r |g_r^(u)|^2 <= 0 for |u| >= lam, r = r_raw/r_raw(0), r_raw(0) = int r^_raw = 2 int_0^1 H.
c(lam; r) = r^(0) - 1 + 2 int_0^1 alpha r^(alpha) d alpha   (BGMM (9)); need c > n* - 1 and r^ >= 0.
Float64 + Gauss-Legendre; r^ >= 0 checked by dense sampling (not interval arithmetic). Calibration: Selberg R of BGMM sec. 4."""
import json, sys
import numpy as np
sys.path.insert(0, __import__('os').path.dirname(__file__) or '.')
from autocorr_np import H, gl, q

x, w = gl(400)
# calibration: BGMM c(lam; R(u/lam)) = lam - 1 + 2 lam int_0^{min(1,1/lam)} alpha (1 - lam alpha + sin(2 pi lam alpha)/(2 pi)) d alpha
for lam in (1.05214, 1.0):
    m = min(1, 1 / lam)
    print(f'Selberg lam={lam}: c =', lam - 1 + 2 * lam * m * np.sum(w * (x * m) * (1 - lam * x * m + np.sin(2 * np.pi * lam * x * m) / (2 * np.pi))))
d = json.load(open(sys.argv[1]))
for c in d['certificates']:
    lam = q(c['lam'])
    E, O = c['even_factors'], c['odd_factors']
    Hx = H(E, O, lam, x)
    r0 = 2 * np.sum(w * Hx)
    H0 = H(E, O, lam, [0.0])[0]
    cval = H0 / r0 - 1 + 2 * np.sum(w * x * Hx) / r0
    grid = np.linspace(0, 1, 200001)
    Hg = np.concatenate([H(E, O, lam, grid[i:i + 20000]) for i in range(0, len(grid), 20000)])
    tail = np.linspace(0.999, 1, 2001)
    Ht = H(E, O, lam, tail)
    i = np.argmin(Hg[:-1])
    print(f"{c['tag']:28s} lam={lam:.6f} n*_ub={q(c['n_star_ub']):.6f} c={cval:.10f} margin={cval - (q(c['n_star_ub']) - 1):+.7f} "
          f"r_raw(0)={r0:.8f} min r^_raw on [0,1) grid={Hg[i]:.3e} at {grid[i]:.6f}; tail [0.999,1): min {Ht[:-1].min():.3e}, H(1)={Ht[-1]:.2e}")
