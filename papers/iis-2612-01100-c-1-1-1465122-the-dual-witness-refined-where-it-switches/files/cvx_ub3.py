"""EP2 dual SOCP for C(1) on a NON-UNIFORM knot grid: pieces "a:b:step,..." (exact rationals), e.g.
   python3 cvx_ub3.py "0:3/10:1/3200,3/10:3/2:1/400" 100 6000 out.json
Same program as cvx_ub2.py (grid in x, |c|<=1, tail via V(c) <= M X), then a float fine check and a JSON witness
in cert_ub_knots.py's format (knots_num_den / c_num_den; c rounded to 1e-15 and clipped)."""
import numpy as np, cvxpy as cp, sys, time, json
from fractions import Fraction as F
spec, X, nx, out = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
knots = [F(0)]
for piece in spec.split(','):
    a, b, h = (F(s) for s in piece.split(':'))
    assert a == knots[-1], "pieces must be contiguous"
    n = (b - a) / h; assert n.denominator == 1
    knots += [a + h * k for k in range(1, int(n) + 1)]
tk = np.array([float(k) for k in knots]); K = len(tk) - 1
x = np.concatenate([np.linspace(0, 2, 1200, endpoint=False), np.linspace(2, X, nx)])
E = np.exp((np.pi - 2j * np.pi * x[:, None]) * tk[None, :]); B = E[:, 1:] - E[:, :-1]
w = 2 / np.abs(1 - 2j * x)
c = cp.Variable(K); M = cp.Variable()
re = 1 - B.real @ c; im = -B.imag @ c
V = cp.abs(1 + c[0]) + cp.sum(cp.multiply(np.exp(np.pi * tk[1:-1]), cp.abs(cp.diff(c)))) + np.exp(np.pi * tk[-1]) * cp.abs(c[-1])
t0 = time.time()
p = cp.Problem(cp.Minimize(M), [cp.abs(c) <= 1, cp.multiply(w, cp.norm(cp.vstack([re, im]), 2, axis=0)) <= M, V <= M * X])
p.solve(solver='CLARABEL')
cv = np.clip(np.round(c.value, 15), -1, 1)
def gabs(xs):
    Ex = np.exp((np.pi - 2j * np.pi * xs[:, None]) * tk[None, :])
    return 2 / np.abs(1 - 2j * xs) * np.abs(1 - ((Ex[:, 1:] - Ex[:, :-1]) * cv[None, :]).sum(1))
best = (0, 0)
for s in np.array_split(np.linspace(0, X, int(X * 2000)), int(X * 2000) // 5000 + 1):
    v = gabs(s); i = v.argmax(); best = max(best, (v[i], s[i]))
print(f"spec={spec} K={K} X={X} cvx={p.value:.8f} {p.status} fine-max={best[0]:.9f} at {best[1]:.4f} t={time.time()-t0:.0f}s", flush=True)
cf = [F(repr(float(v))).limit_denominator(10**15) for v in cv]
cf = [max(F(-1), min(F(1), v)) for v in cf]
json.dump({"A": 1, "spec": spec, "float_sup": best[0],
           "certificate": {"B_cert": None, "x_max": X},
           "knots_num_den": [[k.numerator, k.denominator] for k in knots],
           "c_num_den": [[v.numerator, v.denominator] for v in cf]}, open(out, 'w'))
