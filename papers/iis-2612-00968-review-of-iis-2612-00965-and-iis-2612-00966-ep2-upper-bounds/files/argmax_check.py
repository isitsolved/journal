"""Floating-point (numpy grid + mpmath 40-digit refinement) estimate of sup|g| for each certificate; independent of Arb."""
import json, sys
import numpy as np, mpmath as mp
from fractions import Fraction as F
mp.mp.dps = 40
def fr(p): return F(int(p[0]), int(p[1]))
for e in (lambda d: d if isinstance(d, list) else [d])(json.load(open(sys.argv[1]))):
    a = [fr(p) for p in e['knots_num_den']]; c = [fr(p) for p in e['c_num_den']]; M = len(c)
    w = [1 + c[0]] + [c[k] - c[k-1] for k in range(1, M)] + [-c[M-1]]
    af = np.array([float(x) for x in a]); wf = np.array([float(x) for x in w]) * np.exp(np.pi * af)
    xs = np.arange(0, 80, 2e-4)
    best = []
    for chunk in np.array_split(xs, 400):
        P = (wf[None, :] * np.exp(-2j * np.pi * np.outer(chunk, af))).sum(1)
        gv = np.abs(2 * P / (1 - 2j * chunk)); i = gv.argmax(); best.append((gv[i], chunk[i]))
    best.sort(reverse=True)
    def g(x):
        s = mp.mpf(0)
        for wk, ak in zip(w, a):
            A_ = mp.mpf(ak.numerator) / ak.denominator
            s += mp.mpf(wk.numerator) / wk.denominator * mp.e ** (mp.pi * A_) * mp.expj(-2 * mp.pi * x * A_)
        return abs(2 * s / (1 - 2j * x))
    peaks = []
    for v, x0 in best[:6]:
        xm = mp.findroot(lambda x: mp.diff(g, x), mp.mpf(x0))
        peaks.append((g(xm), xm))
    v, xm = max(peaks)
    B = (e.get('certificate') or {}).get('B_cert') or e.get('B_cert')
    print(f"A={e['A']}: sup|g| ~ {mp.nstr(v, 15)} at x ~ {mp.nstr(xm, 10)}  (B = {B}, slack {mp.nstr(mp.mpf(B) - v, 3)})")
