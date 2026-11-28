import sys, time
from ortools.sat.python import cp_model
n = int(sys.argv[1]); tl = float(sys.argv[2]); hint = eval(sys.argv[3]) if len(sys.argv) > 3 else None
m = cp_model.CpModel()
x = [m.NewIntVar(1, n, f'x{i}') for i in range(n)]
m.AddAllDifferent(x)
w = {}
for a in range(n):
    for b in range(a + 1, n):
        v = m.NewBoolVar(f'w{a}_{b}'); w[a, b] = v
        m.Add(x[a] < x[b]).OnlyEnforceIf(v); m.Add(x[a] > x[b]).OnlyEnforceIf(v.Not())
# Transitivity constraints.
for a in range(n):
    for b in range(a + 1, n):
        for c in range(b + 1, n):
            m.AddBoolOr([w[a, b].Not(), w[b, c].Not(), w[a, c]])
            m.AddBoolOr([w[a, b], w[b, c], w[a, c].Not()])
m.Add(w[0, n - 1] == 1)                       # reverse / complement symmetry
if n % 2: m.Add(x[n // 2] <= (n + 1) // 2)    # reverse-complement symmetry
terms = []; const = 2**n - 1 - n - n*(n-1)//2
for i in range(n):
    for k in range(i + 2, n):
        wt = 1 << (n - (k - i + 1))
        for j in range(i + 1, k):
            z = m.NewBoolVar('')
            # z = 1 iff pi_j is not in [pi_i, pi_k].
            # This is the same as (pi_i<pi_j) == (pi_k<pi_j), and the same as w[i,j] != w[j,k].
            m.AddBoolOr([z.Not(), w[i, j], w[j, k]]); m.AddBoolOr([z.Not(), w[i, j].Not(), w[j, k].Not()])
            terms.append(wt * z)
m.Maximize(sum(terms))
if hint:
    for i in range(n): m.AddHint(x[i], hint[i])
s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = int(sys.argv[4]) if len(sys.argv) > 4 else 30
s.parameters.log_search_progress = False
t0 = time.time(); r = s.Solve(m)
print(n, s.StatusName(r), 'obj', int(s.ObjectiveValue()) + const, 'bound', int(s.BestObjectiveBound()) + const, 'time %.1f' % (time.time() - t0), [s.Value(v) for v in x], flush=True)
