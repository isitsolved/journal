#!/usr/bin/env python3
"""Independent reproduction of the counterexample to Rota's unimodality conjecture (arXiv:2608.07342, Ex. 2.2/3.2),
claimed settled in iis:2612.00831. Pure Python, exact integers, no author code.

(1) Whitney numbers (flats by rank) of the graphic matroid of a generalized theta graph, counted as CONNECTED
    VERTEX PARTITIONS: flats of M(G) <-> partitions of V into blocks inducing connected subgraphs; rank = |V| - #blocks.
    For a theta graph (endpoints u, v; strands with m_i = len_i - 1 internal vertices) every block meets a strand in an
    interval, so a partition is described per strand by: prefix glued to u's block (a), suffix glued to v's block (b),
    middle k = m - a - b vertices split into j intervals (C(k-1, j-1) ways).
      * u, v in different blocks: any a + b <= m;  blocks = 2 + sum j.
      * u, v in the same block: that block is connected iff some strand lies entirely in it; a strand is either
        entirely in it (1 way) or has a nonempty middle; blocks = 1 + sum j.
    Cross-checked against brute-force flat enumeration (edge subsets closed under 'both ends in one component').
(2) Bonin-Qin's lemma W_i(q-lift) = q^i W_i + W_{i-1}, checked by brute force on small F_q-represented matroids,
    building the q-lift exactly as in the paper (vectors (z, v) for z in F_q, v in E(M), plus a = (1, 0, ..., 0)).
(3) Exact integer comparison for strands (1, 27, 28, 28) and q = 59.
"""
import itertools
import math
import sys
from math import comb


def poly_mul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        if x:
            for j, y in enumerate(q):
                r[i + j] += x * y
    return r


def poly_add(p, q):
    r = [0] * max(len(p), len(q))
    for i, x in enumerate(p):
        r[i] += x
    for i, x in enumerate(q):
        r[i] += x
    return r


def middle_poly(k):
    """generating polynomial (in #blocks) of splitting k >= 1 path vertices into intervals"""
    return [0] + [comb(k - 1, j - 1) for j in range(1, k + 1)]


def theta_whitney(lengths):
    ms = [l - 1 for l in lengths]
    n_vertices = 2 + sum(ms)
    rank = n_vertices - 1
    # different blocks
    diff = [0, 0, 1]                                   # z^2 for B_u, B_v
    for m in ms:
        p = [m + 1]                                    # k = 0: a + b = m, (m + 1) choices
        for k in range(1, m + 1):
            p = poly_add(p, [c * (m - k + 1) for c in middle_poly(k)])
        diff = poly_mul(diff, p)
    # same block
    full_or_not, notfull = [1], [1]
    for m in ms:
        nf = [0]
        for k in range(1, m + 1):
            nf = poly_add(nf, [c * (m - k + 1) for c in middle_poly(k)])
        full_or_not = poly_mul(full_or_not, poly_add([1], nf))
        notfull = poly_mul(notfull, nf)
    same = [0] + poly_add(full_or_not, [-c for c in notfull])
    blocks = poly_add(diff, same)
    W = [0] * (rank + 1)
    for b, cnt in enumerate(blocks):
        if cnt:
            W[n_vertices - b] += cnt
    return W


# ---------- brute force on small graphs ------------------------------------------------------------------
def theta_edges(lengths):
    edges, nxt = [], 2                                 # u = 0, v = 1
    for l in lengths:
        path = [0] + list(range(nxt, nxt + l - 1)) + [1]
        nxt += l - 1
        edges += list(zip(path, path[1:]))
    return nxt, edges


def brute_whitney_graph(nv, edges):
    W = {}
    for mask in range(1 << len(edges)):
        par = list(range(nv))

        def f(x):
            while par[x] != x:
                par[x] = par[par[x]]
                x = par[x]
            return x
        comps = nv
        for i, (a, b) in enumerate(edges):
            if mask >> i & 1:
                ra, rb = f(a), f(b)
                if ra != rb:
                    par[ra] = rb
                    comps -= 1
        if all(mask >> i & 1 or f(a) != f(b) for i, (a, b) in enumerate(edges)):
            r = nv - comps
            W[r] = W.get(r, 0) + 1
    return [W.get(i, 0) for i in range(max(W) + 1)]


def rank_mod_p(vecs, p):
    rows = [list(v) for v in vecs]
    r, ncol = 0, len(rows[0]) if rows else 0
    for c in range(ncol):
        piv = next((i for i in range(r, len(rows)) if rows[i][c] % p), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = pow(rows[r][c], p - 2, p)
        rows[r] = [x * inv % p for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] % p:
                f = rows[i][c]
                rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[r])]
        r += 1
    return r


def brute_whitney_vectors(vecs, p):
    """flats of the vector matroid: closures of all subsets (small ground sets only)"""
    n = len(vecs)
    flats = set()
    for size in range(0, n + 1):
        for S in itertools.combinations(range(n), size):
            rS = rank_mod_p([vecs[i] for i in S], p) if S else 0
            if rS != size:                             # only independent sets needed to generate all closures
                continue
            cl = frozenset(i for i in range(n) if rank_mod_p([vecs[j] for j in S] + [vecs[i]], p) == rS)
            flats.add((rS, cl))
    W = {}
    for r, _ in flats:
        W[r] = W.get(r, 0) + 1
    return [W.get(i, 0) for i in range(max(W) + 1)]


def graphic_vectors(nv, edges, p):
    """signed incidence vectors (row for vertex 0 dropped), a representation over any field"""
    return [tuple(((1 if w == a else -1 if w == b else 0) % p) for w in range(1, nv)) for a, b in edges]


def q_lift(vecs, p):
    r = len(vecs[0])
    return [tuple([1] + [0] * r)] + [tuple([z] + list(v)) for z in range(p) for v in vecs]


def main():
    ok = True
    # (1) DP vs brute force on small theta graphs
    for lengths in [(1, 2, 2, 2), (1, 2, 3, 3), (1, 3, 3, 3), (2, 2, 3), (1, 4, 4), (1, 2, 3, 4), (3, 3, 3, 1, 2)]:
        nv, E = theta_edges(lengths)
        a, b = theta_whitney(lengths), brute_whitney_graph(nv, E)
        print('theta', lengths, 'DP == brute force:', a == b)
        ok &= a == b
    # (2) Bonin-Qin on small simple matroids (graphic, so representable over every F_p)
    for (lengths, p) in [((1, 2, 2), 2), ((1, 2, 2), 3), ((1, 2, 3), 2), ((2, 2, 2), 3), ((1, 1 + 1, 3, 2), 2)]:
        nv, E = theta_edges(lengths)
        M = graphic_vectors(nv, E, p)
        Wm = brute_whitney_vectors(M, p)
        Wl = brute_whitney_vectors(q_lift(M, p), p)
        pred = [1] + [p ** i * Wm[i] + Wm[i - 1] for i in range(1, len(Wm))] + [Wm[-1]]
        print('q-lift', lengths, 'q =', p, 'lift', Wl, 'formula', pred, 'match:', Wl == pred)
        ok &= Wl == pred
    # (3) the paper's examples
    W = theta_whitney((1, 25, 26, 26))
    ex22 = (W[72], W[73], W[74])
    print('Ex 2.2 (1,25,26,26): rank', len(W) - 1, '(W72,W73,W74) =', ex22, '| paper (49120475, 933425, 17850):',
          ex22 == (49120475, 933425, 17850), '| W73^2 < W72*W74:', W[73] ** 2 < W[72] * W[74])
    ok &= ex22 == (49120475, 933425, 17850) and W[73] ** 2 < W[72] * W[74]
    W = theta_whitney((1, 27, 28, 28))
    ex32 = tuple(W[77:81])
    print('Ex 3.2 (1,27,28,28): rank', len(W) - 1, '(W77..W80) =', ex32,
          '| paper (1648585224, 75732840, 1264437, 22275):', ex32 == (1648585224, 75732840, 1264437, 22275))
    ok &= ex32 == (1648585224, 75732840, 1264437, 22275)
    q = 59
    Wt = [1] + [q ** i * W[i] + W[i - 1] for i in range(1, len(W))] + [W[-1]]   # rank 82, W~_82 = W_81 = 1
    print('59-lift: rank', len(Wt) - 1, 'ground set', 1 + q * 84,
          '| W~78 > W~79:', Wt[78] > Wt[79], '| W~79 < W~80:', Wt[79] < Wt[80],
          '| log10 W~78..80 =', [round(math.log10(x), 5) for x in Wt[78:81]])
    ok &= Wt[78] > Wt[79] < Wt[80]
    peaks = sum(1 for i in range(len(Wt)) if (i == 0 or Wt[i] > Wt[i - 1]) and
                next((Wt[j] for j in range(i + 1, len(Wt)) if Wt[j] != Wt[i]), -1) < Wt[i])
    print('peaks in W~:', peaks, '(unimodal iff 1)')
    print('ALL CHECKS PASSED' if ok else 'SOME CHECK FAILED')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
