#!/usr/bin/env python3
"""Exhaustive check of the h=1 instance (q=p=659) of the Howe-Huffman-Kohlmeyer-Kruer graph G_q
(Hexagon 2611.00749): no triangle, no 4-cycle, and the exact vertex/edge counts.
Built from the definitions in the manuscript only.  Uses translation invariance in the
intercept coordinate: every edge is (T,x)--(T',x+s) for a fixed (T,T',s)."""
import numpy as np, sys
p = 659
I = list(range(1, 8)); J = set(range(1, 11))
inv = [0] + [pow(x, p - 2, p) for x in range(1, p)]
# H = 7th powers, order 94; M from the appendix
H = sorted({pow(x, 7, p) for x in range(1, p)})
assert len(H) == 94 and (p - 1) in H
M = [1,14,15,24,31,41,43,44,46,47,50,53,57,63,73,80,83,85,91,108,118,128,136,139,145,156,173,185,190,194,
     196,198,207,210,214,223,225,232,262,274,286,296,299,302,304,323,325]
assert len(M) == 47 and all(pow(m, 94, p) == 1 for m in M)
reps = sorted((e * m * i) % p for e in (1, -1) for m in M for i in I)
assert reps == list(range(1, p)), "unique representation eps*mu*i fails"
tau = lambda x: x % p        # h = 1: absolute trace is the identity
U = [v for v in range(p) if tau(v) in I]
R = [a for a in range(1, p) if tau(inv[a]) not in J]
types = []                   # (kind, slope, mu, param)
for a in R: types.append(('R', a, None, None))
for m in M:
    for v in U: types.append(('B', inv[m * v % p], m, v))
    for w in U: types.append(('C', (-inv[m * w % p]) % p, m, w))
T = len(types); idx = {t: k for k, t in enumerate(types)}
slopes = [t[1] for t in types[len(R):]]
assert len(set(slopes)) == len(slopes), "leaf slope sets not disjoint"
n = T * p
print("types", T, "vertices", n, "formula", 1307 * p - p)
assert n == 1307 * p - p
# adjacency by type: list of (T', shift) with neighbour of (T,x) = (T', x+shift)
adj = [[] for _ in range(T)]
leaf = range(len(R), T)
for ia, (_, a, _, _) in enumerate(types[:len(R)]):
    for il in leaf:
        d = types[il][1]; s = a * d % p
        adj[ia].append((il, s)); adj[il].append((ia, (-s) % p))       # y - x = a d
byB = {}
for il in leaf:
    k, b, m, v = types[il]
    if k == 'B':
        for jl in leaf:
            k2, c, m2, w = types[jl]
            if k2 == 'C' and m2 == m and tau(v + w) in J:
                s = m * b * c % p
                adj[il].append((jl, s)); adj[jl].append((il, (-s) % p))   # z - y = mu b c
deg = np.array([len(a) for a in adj])
E2 = int(deg.sum()) * p
assert E2 % 2 == 0
e = E2 // 2
print("edges", e, "formula", 428875 * p - 658 * p)
assert e == 428875 * p - 658 * p
# exhaustive C3/C4 check from (T,0) for every type T
A_t = [np.array([t for t, _ in a], dtype=np.int64) for a in adj]
A_s = [np.array([s for _, s in a], dtype=np.int64) for a in adj]
for t0 in range(T):
    n1t, n1s = A_t[t0], A_s[t0]
    one = n1t * p + n1s                                   # neighbours of (t0,0)
    assert len(np.unique(one)) == len(one)                # simple graph
    two_t = np.concatenate([A_t[t] for t in n1t])
    two_s = np.concatenate([(A_s[t] + s) % p for t, s in zip(n1t, n1s)])
    two = two_t * p + two_s
    two = two[two != t0 * p]                              # drop returns to (t0,0)
    u = np.unique(two)
    assert len(u) == len(two), ("C4 found", t0)           # two common neighbours <=> C4
    assert not np.isin(u, one).any(), ("triangle found", t0)
    if t0 % 200 == 0: print("  checked type", t0, "of", T, flush=True)
print("PASS: G_659 has %d vertices, %d edges, no triangle and no 4-cycle." % (n, e))
print("ratio e/(n/2)^1.5 at q=659:", e / (n / 2) ** 1.5)
