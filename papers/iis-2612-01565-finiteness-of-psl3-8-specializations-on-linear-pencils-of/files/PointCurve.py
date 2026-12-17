"""Exact branch directions and projective inertia in septic pencils. Python 3.9+."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Run without -O")

ONE = (1, 0, 0, 0, 0, 0)
X = (0, 0, 0, 0, 1, -1)  # z^4-z^5
Y = (0, 0, 0, 1, -1, 2)  # z^3+z^5-X
IDS = tuple(pow(3, j, 7) for j in range(6))
WEIGHTS = tuple(pow(i, -1, 7) for i in IDS)


def reduce7(x):
    return tuple(a - x[-1] for a in x[:-1])


def sigma(x, i):
    v = x + (0,)
    return reduce7([v[j*pow(i, -1, 7) % 7] for j in range(7)])


def sub(a, b):
    return tuple(u-v for u, v in zip(a, b))


def times(a, b):
    a, b = a+(0,), b+(0,)
    return reduce7([sum(a[j]*b[i-j] for j in range(7)) for i in range(7)])


def div(a, b):
    if not any(b):
        return None  # infinity
    c = ONE
    for i in range(2, 7):
        c = times(c, sigma(b, i))
    d = times(c, b)
    assert d[0] != 0 and not any(d[1:])
    return tuple(Fraction(j, d[0]) for j in times(a, c))


def collisions(x, y):
    groups = defaultdict(list)
    for i, j in combinations(IDS, 2):
        u = sub(sigma(x, j), sigma(x, i))
        v = sub(sigma(y, i), sigma(y, j))
        assert any(u) or any(v)
        groups[div(u, v)].append((i, j))
    result = {}
    for t in groups:
        block = defaultdict(list)
        for j, i in enumerate(IDS):
            v = sigma(y, i)
            a = v if t is None else tuple(u+w for u, w in zip(sigma(x, i), times(t, v)))
            block[a].append(j)
        result[t] = tuple(tuple(B) for B in block.values())
        assert sum(len(B)*(len(B)-1)//2 for B in result[t]) == len(groups[t])
    return result


# Multiplicative group of F_8 with u=2 and u^3=u+1.
U = (1, 2, 4, 3, 6, 7, 5)
LOG = {a: i for i, a in enumerate(U)}


def mul(a, b):
    return U[(LOG[a]+LOG[b]) % 7] if a and b else 0


def ratio(a, b):
    return mul(a, U[-LOG[b]])


def word(r, q):
    # Value of a left cocycle and of the character on an ordered product.
    y, c = 0, 1
    for v, a in zip(r, q):
        y ^= mul(c, v)
        c = mul(c, a)
    return y, c


def inertia(P):
    # Insert blocks consecutively. A full twist conjugates each generator
    # inside a block by the product of those generators.
    q = tuple(U[WEIGHTS[j]] for B in P for j in B)
    assert word((0,)*6, q) == (0, 1)

    def lift(v):
        r = (0,) + v
        y, c = word(r, q[:5])
        return r + (ratio(y, c),)

    def project(r):
        assert word(r, q)[0] == 0
        b = ratio(r[0], 1 ^ q[0])
        v = tuple(x ^ mul(b, 1 ^ a) for x, a in zip(r[1:5], q[1:5]))
        z = next(x for x in v if x)
        return tuple(ratio(x, z) for x in v)

    def step(v):
        r = lift(v)
        w = []
        for B in P:
            i = len(w)
            s = slice(i, i + len(B))
            y, c = word(r[s], q[s])
            for a, b in zip(q[s], r[s]):
                w.append(mul(c, b) ^ mul(1 ^ a, y))
        return project(w)

    points = {(0,)*j + (1,) + v for j in range(4)
              for v in product(range(8), repeat=3-j)}
    assert len(points) == 585
    counts = Counter()
    while points:
        start = v = next(iter(points))
        n = 0
        while v in points:
            points.remove(v)
            v = step(v)
            n += 1
        assert v == start
        counts[n] += 1
    return tuple(sorted(counts.items()))


def index(cycles):
    return 585 - sum(c for n, c in cycles)


def partitions(n):
    if not n:
        yield ()
        return
    for P in partitions(n-1):
        yield P+((n-1,),)
        for i, B in enumerate(P):
            yield P[:i]+(B+(n-1,),)+P[i+1:]


def rotate(P, i):
    return tuple(sorted(tuple(sorted((a+i) % 6 for a in b)) for b in P))


def possible_patterns():
    # An overestimate. No realization test in the cyclotomic plane is needed.
    types = []
    for P in partitions(6):
        orbit = {rotate(P, j) for j in range(6)}
        if not 1 < len(P) < 6 or P != min(orbit):
            continue
        edges = [(i, j) for Q in orbit for B in Q for i, j in combinations(B, 2)]
        if len(set(edges)) != len(edges):
            continue
        lengths = {min(j-i, 6+i-j) for i, j in edges}
        cycles = inertia(P)
        assert all(inertia(Q) == cycles for Q in orbit)
        types.append((lengths, len(orbit), index(cycles)))
    assert len(types) == 13
    total, affine = [], []
    for n in range(1, 4):
        for chosen in combinations(types, n):
            if sorted(j for D, m, d in chosen for j in D) == [1, 2, 3]:
                total.append(sum(m*d for D, m, d in chosen))
                affine.append(sum(m*max(0,d-72) for D, m, d in chosen))
    assert len(total) == 35 and min(total) == 1284 and min(affine) == 1068
    print("Candidate orbit patterns:", len(total), "minimum total index:", min(total),
          "affine lower bound:", min(affine))


if __name__ == "__main__":
    C = collisions(X, Y)
    assert None not in C and len(C) == 13
    half = (Fraction(1, 2), 0, 0, 0, 0, 0)
    assert C[half] == ((0, 3), (1, 4), (2, 5))
    data = Counter()
    for t, P in C.items():
        cycles = inertia(P)
        data[cycles] += 1
        if t != half:
            assert len(P) == 5
    assert data == {((1, 74), (7, 73)): 12, ((1, 9), (2, 288)): 1}
    degree = sum(index(cycles)*n for cycles, n in data.items())
    print("Inertia:", dict(data), "total index:", degree)
    assert degree == 5544
    print("Genus assuming connected:", 1-585+degree//2)
    possible_patterns()
