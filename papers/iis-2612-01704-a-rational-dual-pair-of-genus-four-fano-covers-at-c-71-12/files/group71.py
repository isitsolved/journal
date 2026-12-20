"""Run with python -B group71.py (no optimization)."""
from itertools import combinations, permutations
from collections import Counter

if not __debug__:
    raise RuntimeError("Enable assertions")

I = tuple(range(7))
def shift(t, i):
    return tuple(sorted((j+i) % 7 for j in t))

systems = {frozenset(shift(t,i) for i in I) for t in combinations(I,3)}
assert len(systems) == 5

def product(f,g):
    return tuple(f[i] for i in g)

def generated(gens):
    seen = {I}
    queue = [I]
    for g in queue:
        for h in gens:
            k = product(g,h)
            if k not in seen:
                seen.add(k)
                queue.append(k)
    return seen

counts = Counter()
for lines in systems:
    assert len(lines) == 7
    group = {p for p in permutations(I)
             if all(tuple(sorted(p[j] for j in t)) in lines for t in lines)}
    invol = [p for p in group if product(p,p)==I and sum(p[j]==j for j in I)==3]
    counts[len(group),len(invol)] += 1
    if not invol:
        continue
    assert len(group)==168
    assert Counter(pair for t in lines for pair in combinations(t,2)) == Counter(combinations(I,2))
    for p in invol:
        # Geometric group contains every conjugate by powers of the arithmetic 7-cycle.
        assert generated([tuple((p[(j-i)%7]+i)%7 for j in I) for i in I])==group
        fixed = {i for i in I if p[i]==i}
        fixed_lines = {t for t in lines if set(map(p.__getitem__,t)) == set(t)}
        assert len(fixed_lines)==3
        # The two moving point orbits correspond to fixed lines other than the axis.
        for points, block in ((I, lines), (tuple(lines), {frozenset(t for t in lines if i in t) for i in I})):
            def image(i):
                return p[i] if isinstance(i,int) else tuple(sorted(p[j] for j in i))
            orbits = {frozenset((i,image(i))) for i in points if image(i)!=i}
            fixed_blocks = {t for t in block if set(map(image,t))==set(t)}
            assert len(orbits)==2 and len(fixed_blocks)==3
            assert {frozenset(t) for t in fixed_blocks if any(image(i)!=i for i in t)} == {
                frozenset(t) for t in block if any(o.issubset(t) for o in orbits)}
assert counts == {(14,0):3,(168,21):2}
print(dict(counts), "PASS")
