#!/usr/bin/env python3
"""Exact values of r_k(N) for small N, with an independent cross-check against OEIS.

r_k(N) = largest size of a subset of {1,...,N} containing no non-trivial k-term AP
(a, a+d, ..., a+(k-1)d with d >= 1).  This is the quantity in Erdos problem #142
and in Formal Conjectures as Set.IsAPOfLengthFree.maxCard k N.

Method (exact, no heuristics):
  r_k(0)=0 and r_k(N) - r_k(N-1) in {0,1}, so it suffices to decide, for each N,
  whether a k-AP-free subset of [1,N] of size r_k(N-1)+1 exists.  That decision is
  an integer feasibility problem:  x in {0,1}^N,  sum_{i in P} x_i <= k-1 for every
  k-term AP P inside [1,N],  sum_i x_i >= L+1.  Solved with HiGHS via scipy.optimize.milp
  (integrality=1, mip_rel_gap=0).  Infeasible => r_k(N)=L; feasible => r_k(N)=L+1 and
  the returned x is a witness, which is re-checked combinatorially in Python.

Usage:  python3 verify_rk.py 3 64 15      # k, Nmax, wall-clock budget in seconds
Requires: numpy, scipy>=1.9.  Network access is used only for the OEIS cross-check.
"""
import sys, time, json, urllib.request
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix

OEIS = {3: "A003002", 4: "A003003", 5: "A003004", 6: "A003005"}

def aps(N, k):
    return [[a + i*d for i in range(k)]
            for d in range(1, (N-1)//(k-1) + 1)
            for a in range(1, N - (k-1)*d + 1)]

def is_free(S, k):
    T = set(S)
    return not any(all(a + i*d in T for i in range(k))
                   for a in S for d in range(1, (max(S)-a)//(k-1) + 1))

def decide(N, k, lb, tl):
    A = aps(N, k); m = len(A)
    M = lil_matrix((m+1, N))
    for i, P in enumerate(A):
        for x in P: M[i, x-1] = 1
    for j in range(N): M[m, j] = 1
    con = LinearConstraint(M.tocsr(),
                           np.concatenate([np.full(m, -np.inf), [lb]]),
                           np.concatenate([np.full(m, k-1.0), [np.inf]]))
    r = milp(c=np.zeros(N), constraints=con, integrality=np.ones(N),
             bounds=Bounds(0, 1), options={"time_limit": tl, "mip_rel_gap": 0.0})
    if r.status == 2: return None, "infeasible"
    if r.x is not None: return [i+1 for i in range(N) if r.x[i] > 0.5], "feasible"
    return None, "timeout"

def table(k, Nmax, budget):
    t0 = time.time(); vals = {}; sets = {}; L = 0; wit = []
    for N in range(1, Nmax+1):
        if not aps(N, k):
            vals[N] = N; sets[N] = list(range(1, N+1)); L = N; wit = sets[N]; continue
        tl = min(8.0, budget - (time.time() - t0))
        if tl <= 0.4: break
        S, st = decide(N, k, L+1, tl)
        if st == "timeout": break
        if S is None:
            vals[N] = L; sets[N] = wit
        else:
            assert is_free(S, k) and len(S) == L+1, (N, k, S, L)
            vals[N] = len(S); sets[N] = S; L = len(S); wit = S
    return vals, sets

def oeis_table(a):
    u = "https://oeis.org/%s/b%s.txt" % (a, a[1:])
    t = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "rk-check"}),
                               timeout=15).read().decode()
    return {int(l.split()[0]): int(l.split()[1])
            for l in t.splitlines() if l.strip() and not l.startswith("#")}

if __name__ == "__main__":
    k = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    Nmax = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    budget = float(sys.argv[3]) if len(sys.argv) > 3 else 15.0
    v, s = table(k, Nmax, budget)
    out = {"k": k, "verified_range": [1, max(v)], "values": v, "witness_sets": s}
    if k in OEIS:
        oe = oeis_table(OEIS[k])
        out["oeis"] = OEIS[k]
        out["mismatches"] = [[n, v[n], oe[n]] for n in sorted(v) if n in oe and v[n] != oe[n]]
    print(json.dumps(out))
