"""Exact verification of the two indecomposable polytopes with decomposable faces exactly in dimension 3.

Usage: python3 verify.py P5_31.json P4_13.json

For each polytope P = {x : A x <= b} (integer data) this script, in exact rational arithmetic:
  1. enumerates the vertices as the feasible solutions of all nonsingular d x d subsystems;
  2. builds the face lattice as all intersections of facets (inequalities tight on an affinely spanning set);
  3. decides (in)decomposability of P and of every face of dimension >= 2 by two independent criteria:
     (a) compatible parameter vectors (Lemma 2.3(iii) of Pineda-Villavicencio, arXiv 2612.14887):
         F is indecomposable iff dim{h : h_{I_v} in col A_v for every vertex v} - dim F = 1,
         where A_v holds the facet normals of F (inside aff F) at v;
     (b) edge weights closing every 2-face (Kallay 1982; Przeslawski-Yost 2008):
         F is indecomposable iff the space of weights on the edges of F making every 2-face of F close is 1-dimensional;
  4. reports the f-vector, the counts of indecomposable faces per dimension, and
     D(P) = {k in 2..d-1 : every k-face of P is decomposable}.
"""
import itertools
import json
import sys
import time
from fractions import Fraction as Fr


def rank(rows):
    m = [list(r) for r in rows]
    r = 0
    for c in range(len(m[0]) if m else 0):
        p = next((i for i in range(r, len(m)) if m[i][c] != 0), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        for i in range(r + 1, len(m)):
            if m[i][c] != 0:
                f = m[i][c] / m[r][c]
                m[i] = [x - f * y for x, y in zip(m[i], m[r])]
        r += 1
    return r


def nullspace(rows, n):
    """Basis of {x in Q^n : rows x = 0}."""
    m = [list(r) for r in rows]
    piv, r = [], 0
    for c in range(n):
        p = next((i for i in range(r, len(m)) if m[i][c] != 0), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        m[r] = [x / m[r][c] for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c] != 0:
                f = m[i][c]
                m[i] = [x - f * y for x, y in zip(m[i], m[r])]
        piv.append(c)
        r += 1
    basis = []
    for free in (c for c in range(n) if c not in piv):
        x = [Fr(0)] * n
        x[free] = Fr(1)
        for i, c in enumerate(piv):
            x[c] = -m[i][free]
        basis.append(x)
    return basis


def solve_square(rows, rhs):
    n = len(rows)
    m = [list(r) + [v] for r, v in zip(rows, rhs)]
    for c in range(n):
        p = next((i for i in range(c, n) if m[i][c] != 0), None)
        if p is None:
            return None
        m[c], m[p] = m[p], m[c]
        m[c] = [x / m[c][c] for x in m[c]]
        for i in range(n):
            if i != c and m[i][c] != 0:
                f = m[i][c]
                m[i] = [x - f * y for x, y in zip(m[i], m[c])]
    return tuple(m[i][n] for i in range(n))


def dot(a, x):
    return sum(p * q for p, q in zip(a, x))


def sub(a, b):
    return [x - y for x, y in zip(a, b)]


def vertices(A, b, d):
    found = set()
    for S in itertools.combinations(range(len(A)), d):
        x = solve_square([A[j] for j in S], [b[j] for j in S])
        if x is not None and all(dot(A[j], x) <= b[j] for j in range(len(A))):
            found.add(x)
    return sorted(found)


def aff_basis(points):
    """Rows spanning the direction space of aff(points)."""
    diffs = [sub(p, points[0]) for p in points[1:]]
    basis = []
    for v in diffs:
        if rank(basis + [v]) > len(basis):
            basis.append(v)
    return basis


def face_lattice(A, b, V, d):
    facets = set()
    for j in range(len(A)):
        F = frozenset(i for i, v in enumerate(V) if dot(A[j], v) == b[j])
        if len(aff_basis([V[i] for i in F])) == d - 1 if F else False:
            facets.add(F)
    faces, frontier = set(facets), set(facets)
    while frontier:
        new = {F & G for F in frontier for G in facets if F & G} - faces
        faces |= new
        frontier = new
    faces.add(frozenset(range(len(V))))
    return {F: len(aff_basis([V[i] for i in F])) for F in faces}


def local_coords(V, F):
    """Coordinates of the vertices of F in a basis of its affine hull."""
    pts = [V[i] for i in sorted(F)]
    B = aff_basis(pts)
    k = len(B)
    gram = [[dot(B[i], B[j]) for j in range(k)] for i in range(k)]
    return {i: solve_square(gram, [dot(Bi, sub(V[i], pts[0])) for Bi in B]) for i in sorted(F)}


def indecomposable_by_parameters(F, dims, V):
    """Lemma 2.3(iii) of arXiv 2612.14887, applied to F inside its affine hull."""
    k = dims[F]
    X = local_coords(V, F)
    facets = [G for G, kk in dims.items() if kk == k - 1 and G < F]
    normals = []
    for G in facets:
        a = nullspace([sub(X[i], X[min(G)]) for i in G], k)[0]
        outside = next(i for i in F if i not in G)
        if dot(a, X[outside]) > dot(a, X[min(G)]):
            a = [-x for x in a]
        normals.append(a)
    m = len(facets)
    verts = sorted(F)
    nvar = m + k * len(verts)
    rows = []
    for t, v in enumerate(verts):
        for j, G in enumerate(facets):
            if v in G:
                row = [Fr(0)] * nvar
                row[j] = Fr(-1)
                for c in range(k):
                    row[m + k * t + c] = normals[j][c]
                rows.append(row)
    return nvar - rank(rows) - k == 1


def two_face_cycle(G, edges):
    adj = {}
    for E in edges:
        if E <= G:
            u, w = sorted(E)
            adj.setdefault(u, []).append(w)
            adj.setdefault(w, []).append(u)
    start = min(adj)
    prev, cur, cyc = None, start, []
    while True:
        nxt = adj[cur][0] if adj[cur][0] != prev else adj[cur][1]
        cyc.append((cur, nxt))
        prev, cur = cur, nxt
        if cur == start:
            return cyc


def indecomposable_by_edges(F, dims, V, d):
    edges = [E for E, kk in dims.items() if kk == 1 and E <= F]
    eidx = {E: i for i, E in enumerate(edges)}
    rows = []
    for G, kk in dims.items():
        if kk == 2 and G <= F:
            for c in range(d):
                row = [Fr(0)] * len(edges)
                for u, w in two_face_cycle(G, edges):
                    row[eidx[frozenset((u, w))]] += V[w][c] - V[u][c]
                rows.append(row)
    return len(edges) - rank(rows) == 1


def analyse(path):
    t0 = time.time()
    obj = json.load(open(path))
    d = obj["d"]
    A = [[Fr(x) for x in row] for row in obj["A"]]
    b = [Fr(x) for x in obj["b"]]
    V = vertices(A, b, d)
    if "vertices" in obj:
        assert sorted(tuple(Fr(x) for x in v) for v in obj["vertices"]) == V, "listed vertices differ from computed"
        print(f"{path}: the {len(V)} listed vertices are exactly the computed vertices")
    dims = face_lattice(A, b, V, d)
    fvec = [sum(1 for k in dims.values() if k == j) for j in range(d)]
    assert sum((-1) ** j * f for j, f in enumerate(fvec)) == 1 - (-1) ** d, "Euler relation fails"
    indec = {}
    for F, k in dims.items():
        if k >= 2:
            p = indecomposable_by_parameters(F, dims, V)
            e = indecomposable_by_edges(F, dims, V, d)
            assert p == e, "the two criteria disagree"
            indec[F] = p
    full = frozenset(range(len(V)))
    D = [k for k in range(2, d) if not any(indec[F] for F, kk in dims.items() if kk == k)]
    print(f"{path}: d = {d}, {len(A)} inequalities")
    print(f"  f-vector {tuple(fvec)}")
    for k in range(2, d + 1):
        nk = sum(1 for F, kk in dims.items() if kk == k)
        ik = sum(1 for F, kk in dims.items() if kk == k and indec[F])
        print(f"  {k}-faces: {nk}, indecomposable: {ik}")
    print(f"  P indecomposable: {indec[full]} (both criteria agree on all {len(indec)} faces of dimension >= 2)")
    print(f"  D(P) = {set(D)}")
    print(f"  {'PASS' if indec[full] and D == [3] else 'FAIL'} ({time.time() - t0:.1f} s)")
    return indec[full] and D == [3]


if __name__ == "__main__":
    ok = all([analyse(p) for p in sys.argv[1:]])
    sys.exit(0 if ok else 1)
