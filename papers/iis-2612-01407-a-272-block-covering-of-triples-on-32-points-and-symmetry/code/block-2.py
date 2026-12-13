from itertools import combinations
from collections import Counter
def sig(t):
    return tuple(sorted(x ^ y for x,y in combinations(t,2)))
wanted = {sig(t) for t in combinations(range(32),3) if max(sig(t)) >= 8}
found = Counter(sig(t) for B in seeds for t in combinations(B,3))
assert set(found) == wanted and Counter(found.values()) == {1:136,2:12}
assert len({tuple(sorted(x^s for x in B)) for B in seeds for s in range(32)}) == 256
