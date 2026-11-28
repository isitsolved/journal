# Third engine: HiGHS branch-and-cut MILP on the linear-ordering formulation.
import sys, time, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix
n = int(sys.argv[1]); P = [(a, b) for a in range(n) for b in range(a + 1, n)]; idx = {p: i for i, p in enumerate(P)}
T = [(i, j, k) for i in range(n) for k in range(i + 2, n) for j in range(i + 1, k)]
nv = len(P) + len(T); rows = []; lo = []; hi = []
def row(coefs, l, h): rows.append(coefs); lo.append(l); hi.append(h)
for a in range(n):
    for b in range(a + 1, n):
        for c in range(b + 1, n):
            row({idx[a, b]: 1, idx[b, c]: 1, idx[a, c]: -1}, 0, 1)      # transitivity
cobj = np.zeros(nv)
for t, (i, j, k) in enumerate(T):
    z = len(P) + t; cobj[z] = -(1 << (n - (k - i + 1)))
    row({z: 1, idx[i, j]: -1, idx[j, k]: -1}, -np.inf, 0)             # z <= o_ij + o_jk
    row({z: 1, idx[i, j]: 1, idx[j, k]: 1}, -np.inf, 2)               # z <= 2 - o_ij - o_jk
A = lil_matrix((len(rows), nv))
for r, cf in enumerate(rows):
    for c, v in cf.items(): A[r, c] = v
lb = np.zeros(nv); ub = np.ones(nv); lb[idx[0, n - 1]] = 1
t0 = time.time()
res = milp(cobj, constraints=LinearConstraint(A.tocsr(), lo, hi), integrality=np.ones(nv), bounds=Bounds(lb, ub), options={'time_limit': float(sys.argv[2]), 'mip_rel_gap': 0})
const = 2**n - 1 - n - n*(n-1)//2
print(f'n={n} HiGHS status={res.status} ({res.message}) best t={round(-res.fun)+const} dual bound t<={-res.mip_dual_bound+const:.1f} time={time.time()-t0:.0f}s', flush=True)
