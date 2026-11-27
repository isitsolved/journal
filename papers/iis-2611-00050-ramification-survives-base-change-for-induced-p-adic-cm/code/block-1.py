from itertools import combinations, product
from math import isqrt
ms = (239, 629, 815, 929)
assert all((-m) % 3 == 1 for m in ms)
assert all(isqrt(m*n)**2 < m*n for m, n in combinations(ms, 2))
pts = set(product(range(2), repeat=2))
types = {S for S in map(frozenset, combinations(pts, 2))
         if all((1-a, 1-b) not in S for a, b in S)}
fibers = {frozenset(x for x in pts if x[i] == b) for i, b in pts}
assert types == fibers and len(types) == 4
