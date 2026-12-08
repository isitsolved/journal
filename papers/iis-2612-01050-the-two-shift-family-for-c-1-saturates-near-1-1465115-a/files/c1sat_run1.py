import sys, json, time, numpy as np
sys.path.insert(0, '.')
from hp import *
from fe import ND
from decimal import Decimal, ROUND_HALF_EVEN, getcontext
getcontext().prec = 90
def dec30(sx):
    d = Decimal(sx); return format(d.quantize(Decimal('1e-30')), 'f')
scale, c, m = sys.argv[1], sys.argv[2], int(sys.argv[3])
n = np.arange(2, m+1)
t0 = time.time(); S = setup(scale, c, n); t1 = time.time()
val, w, st = solve(S); t2 = time.time(); print('cvx', val, st, 'YT max', np.abs(S['YT']).max(), 'lT max', np.abs(S['lT']).max(), flush=True)
xs = coeffs(S, w)
p = len(n)
L = ['0'] + [dec30(x) for x in xs[:p]]; R = ['0'] + [dec30(x) for x in xs[p:]]
fl = ND_hp(scale, c, L, R) or ND(float(scale), float(c), [float(x) for x in L], [float(x) for x in R])
print(f'scale={scale} c={c} m={m} cvx={val:.10f} {st} float={fl[2]:.10f} setup={t1-t0:.0f}s solve={t2-t1:.0f}s', flush=True)
json.dump({"side": "lower", "family": "two-shift", "scale": scale, "shifts": [c, "0"], "coefficients": [L, R], "gaussians": []}, open(f'cand_{scale}_{c}_{m}.json', 'w'))
