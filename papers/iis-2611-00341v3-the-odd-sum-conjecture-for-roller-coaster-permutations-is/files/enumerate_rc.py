# List RC(n). Solve "t == target". Block the solution and its 3 symmetric images.
# Do this again until the solver gives INFEASIBLE.
import sys, time, json
from ortools.sat.python import cp_model
from t_formula import t as tfast
n = int(sys.argv[1]); target = int(sys.argv[2])
m = cp_model.CpModel()
x = [m.NewIntVar(1, n, f'x{i}') for i in range(n)]
m.AddAllDifferent(x)
b = [[m.NewBoolVar('') for v in range(n + 1)] for i in range(n)]     # b[i][v] <=> x[i]==v
for i in range(n):
    for v in range(1, n + 1):
        m.Add(x[i] == v).OnlyEnforceIf(b[i][v]); m.Add(x[i] != v).OnlyEnforceIf(b[i][v].Not())
w = {}
for a in range(n):
    for c in range(a + 1, n):
        v = m.NewBoolVar(''); w[a, c] = v
        m.Add(x[a] < x[c]).OnlyEnforceIf(v); m.Add(x[a] > x[c]).OnlyEnforceIf(v.Not())
for a in range(n):
    for c in range(a + 1, n):
        for d in range(c + 1, n):
            m.AddBoolOr([w[a, c].Not(), w[c, d].Not(), w[a, d]]); m.AddBoolOr([w[a, c], w[c, d], w[a, d].Not()])
terms = []; const = 2**n - 1 - n - n*(n-1)//2
for i in range(n):
    for k in range(i + 2, n):
        wt = 1 << (n - (k - i + 1))
        for j in range(i + 1, k):
            z = m.NewBoolVar('')
            m.AddBoolOr([z.Not(), w[i, j], w[j, k]]); m.AddBoolOr([z.Not(), w[i, j].Not(), w[j, k].Not()])
            terms.append(wt * z)
m.Add(sum(terms) >= target - const)
sols = set(); t0 = time.time()
while True:
    s = cp_model.CpSolver(); s.parameters.num_workers = 28
    r = s.Solve(m)
    if r == cp_model.INFEASIBLE: break
    assert r == cp_model.OPTIMAL, s.StatusName(r)
    p = tuple(s.Value(v) for v in x); assert tfast(p) == target, (p, tfast(p))
    for q in {p, p[::-1], tuple(n + 1 - a for a in p), tuple(n + 1 - a for a in p[::-1])}:
        assert tfast(q) == target; sols.add(q)
        m.AddBoolOr([b[i][q[i]].Not() for i in range(n)])
    print(len(sols), p, '%.0fs' % (time.time() - t0), flush=True)
sols = sorted(sols)
def oddsum(p):
    k = n // 2
    return all((p[j] + p[n-1-j]) % 2 == 1 for j in range(k)) if n % 2 else all(p[j] + p[n-1-j] == n + 1 for j in range(k))
bad = [p for p in sols if not oddsum(p)]
print(f'RESULT n={n} target={target} |RC|={len(sols)} violating_odd_sum={len(bad)} complete=True time={time.time()-t0:.0f}s', flush=True)
json.dump(sols, open(f'rc{n}.json', 'w'))
