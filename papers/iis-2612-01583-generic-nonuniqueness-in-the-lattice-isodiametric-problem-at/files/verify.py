"""Independent finite checks for the three-dimensional example.
Run python3 verify.py (no packages).  The analytic argument in the article
proves all intermediate times and the all-dimensions theorem.
"""
from fractions import Fraction as F
from collections import Counter
from itertools import product, permutations, combinations

if not __debug__:
    raise RuntimeError("Run without -O so that all checks are enabled.")

G = ((4, -2, -1), (-2, 4, -1), (-1, -1, 3))
E = ((-1, -1, -1), (1, 0, 0), (0, 1, 0), (0, 0, 1))
W = (F(1, 4), F(1, 4), F(1, 2))
Z = (0, 0, 0)

def dot(x, y):
    return sum(a*b for a, b in zip(x, y))

def mv(M, x):
    return tuple(dot(r, x) for r in M)

def q(M, x):
    return dot(mv(M, x), x)

def plus(x, y, t=1):
    return tuple(a+t*b for a, b in zip(x, y))

def det(M):
    (a,b,c),(d,e,f),(g,h,i) = M
    return a*(e*i-f*h) - b*(d*i-f*g) + c*(d*h-e*g)

def solve(planes):
    M, rhs = zip(*planes)
    d = det(M)
    if not d:
        return None
    cols = list(zip(*M))
    return tuple(F(det(cols[:i]+[rhs]+cols[i+1:]), d) for i in range(3))

def cell(H):
    # Enumerate ALL intersections of three independent bounding planes,
    # without using the permutation formula to select candidates.
    cuts = [plus(Z, v, s) for v in product((0, 1), repeat=3) if v != Z
            for s in (-1, 1)]
    planes = [(mv(H, v), q(H, v)) for v in cuts]
    pts = set()
    for tri in combinations(planes, 3):
        x = solve(tri)
        if x and all(dot(n, x) <= c for n, c in planes):
            pts.add(x)
    assert len(planes) == 14 and len(pts) == 24
    assert all(sum(dot(n, x) == c for n, c in planes) == 3 for x in pts)
    assert sum(dot(n, E[3]) == c for n, c in planes) == 1
    # Second enumeration using prefix sums.
    order = {}
    for p in permutations(range(4)):
        v = Z
        tri = []
        for i in p[:3]:
            v = plus(v, E[i])
            tri.append((mv(H, v), q(H, v)))
        order[p] = solve(tri)
    assert set(order.values()) == pts
    return order

assert det(G) == 24 and mv(G, W) == E[3]
base = cell(G)
assert base[(1, 3, 2, 0)] == (F(3,2), F(1,2), 1)
assert base[(1, 2, 3, 0)] == (F(19,12), F(11,12), F(1,2))
assert base[(3, 1, 2, 0)] == (F(13,12), F(5,12), F(3,2))
for k, n in sorted(Counter((abs(x[2]), q(G,x)) for x in base.values()).items()):
    print("base |x_3| =", k[0], "squared radius =", k[1], "count =", n)
    assert n == {F(1,2): 12, F(1): 8, F(3,2): 4}[k[0]]

for t in map(F, (0, '1/8', '1/5', '2/7', '1/3', '1/2')):
    H = G[:2]+((-1, -1, 3+t),)
    assert det(H) > 0
    assert all(dot(a, mv(H, b)) < 0 for a,b in combinations(E, 2))
    moved = cell(H)
    u = t/(2+t)
    radii = {F(1,2): F(35,6)+u+u*u/2, F(3,2): F(35,6)-3*u+u*u/2, F(1): F(6)}
    for p, x in base.items():
        sig = 1 if p.index(3) < p.index(0) else -1
        assert sig*x[2] > 0
        y = moved[p]
        assert y == plus(x, W, 2*u*(sig-x[2]))
        assert q(G,y) == radii[abs(x[2])]
    mx = max(q(G, x) for x in moved.values())
    if 0 <= t <= F(1,3):
        assert mx == 6 and sum(q(G,x)==6 for x in moved.values()) == 8
    if t:
        assert set(moved.values()) != set(base.values())
    if t == F(1,2):
        assert mx > 6  # negative control
    print("t =", t, "maximum squared radius =", mx, "largest moving =", radii[F(1,2)])
print("All checks passed.")

