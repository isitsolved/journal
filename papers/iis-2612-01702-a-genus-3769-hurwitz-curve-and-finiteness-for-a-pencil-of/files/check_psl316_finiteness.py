"""Independent check of Family.ru.md §1. Run with python -B check_psl316_finiteness.py.
Uses only the p table, rows 0..3, and one explicitly supplied starting tuple.
"""
from collections import Counter
from itertools import permutations
import json
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run without -O")

# Seven points are nonzero binary vectors. Construct G from incidence alone.
lines = {frozenset((i, j, i ^ j)) for i in range(1, 8) for j in range(1, i)}
G = [tuple(x - 1 for x in p) for p in permutations(range(1, 8))
     if all(frozenset(p[i - 1] for i in line) in lines for line in lines)]
idx = {p: i for i, p in enumerate(G)}
mul = [[idx[tuple(a[t] for t in b)] for b in G] for a in G]
inv = [row.index(0) for row in mul]
T = {x for x in idx.values() if x != 0 and inv[x] == x}
d = min(T)
C = [x for x in idx.values() if mul[x][d] == mul[d][x]]
assert (len(G), len(T), len(C)) == (168, 21, 8)


def generates(*gens):
    seen = {0}
    queue = [0]
    for x in queue:
        for y in gens:
            z = mul[x][y]
            if z not in seen:
                seen.add(z)
                if len(seen) == len(G):
                    return True
                queue.append(z)
    return False


def count_torus():
    # [a,b] d u v = 1. With d fixed, C acts freely on generating tuples.
    count = 0
    for a in idx.values():
        for b in idx.values():
            k = mul[mul[mul[mul[a][b]][inv[a]]][inv[b]]][d]
            for u in T:
                if mul[k][u] in T and generates(a, b, d, u):
                    count += 1
    assert count % len(C) == 0
    print("Generating tuples with d fixed:", count)
    return count // len(C)


# Work as permutations on 14 letters, compositions acting right to left.
def product(*args):
    out = tuple(range(14))
    for p in reversed(args):
        out = tuple(p[x] for x in out)
    return out


def inverse(p):
    return tuple(p.index(i) for i in range(14))


def conjugate(p, x):
    return product(p, x, inverse(p))


def blocks(a, b):
    return G[a] + tuple(x + 7 for x in G[b])


def swap(a):
    return tuple(x + 7 for x in G[inv[a]]) + G[a]


def canonical(row):
    # The first swap identifies the frames. The only remaining freedom is C.
    assert row[4] == blocks(d, 0)
    k = idx[row[0][7:]]
    normalize = blocks(0, k)
    assert conjugate(normalize, row[0]) == swap(0)
    # First three variable swaps and u suffice, since v follows from product=1.
    letters = [idx[conjugate(normalize, x)[7:]] for x in row[1:4]]
    letters.append(idx[row[5][:7]])
    return min(tuple(mul[mul[c][x]][inv[c]] for x in letters) for c in C)


def push(row, i):
    # Across the intervening factors B, the last entry y becomes B y B^-1.
    # A full twist conjugates the adjacent pair by its product. Undo transport.
    x, y = row[i], row[-1]
    B = product(*row[i + 1:-1])
    z = conjugate(B, y)
    out = list(row)
    out[i] = conjugate(product(x, z), x)
    out[-1] = conjugate(inverse(B), conjugate(x, z))
    assert product(*out) == product()
    return out


def cycles(p):
    left = set(range(len(p)))
    sizes = Counter()
    while left:
        start = x = next(iter(left))
        length = 0
        while x in left:
            left.remove(x)
            length += 1
            x = p[x]
        assert x == start
        sizes[length] += 1
    return sum(sizes.values())


def check():
    n = count_torus()
    path = Path(__file__).with_name("psl316-family") / "monodromy.json"
    pp = json.loads(path.read_text(encoding="utf-8"))["p"][:4]
    assert len(pp) == 4 and all(sorted(p) == list(range(n)) for p in pp)
    b, h, u, v = 32, 44, 2, 22
    assert {u, v} <= T and generates(b, h, d, u, v)
    seed = [swap(0), swap(0), swap(b), swap(h), blocks(d, 0), blocks(u, v)]
    assert product(*seed) == product()

    # Each edge must be the geometric push, including when a vertex is revisited.
    queue = [0]
    rows = {0: seed}
    labels = {0: canonical(seed)}
    for j in queue:
        for i, p in enumerate(pp):
            row = push(rows[j], i)
            key = canonical(row)
            dest = p[j]
            if dest not in rows:
                queue.append(dest)
                rows[dest] = row
                labels[dest] = key
            assert key == labels[dest]
    assert len(queue) == len(set(labels.values())) == n
    print("Single orbit, distinct classes:", n)

    # Even omitting 5 gives a sufficient lower bound. Its inertia follows
    # from the sphere relation and contributes the cycles of the inverse product.
    counts = [cycles(p) for p in pp]
    partial = 2 - 2*n + sum(n - k for k in counts)
    assert partial > 2
    r = list(range(n))
    for p in pp:
        r = [p[x] for x in r]
    fifth = cycles(r)
    twice_g = partial + n - fifth
    assert twice_g % 2 == 0
    print("Cycle counts:", counts, "at 5:", fifth)
    print("Lower bound using four values:", (partial + 1)//2, "genus:", twice_g//2)


if __name__ == "__main__":
    check()
