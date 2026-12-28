"""Independent checks for the staircase graph formula, Python 3.9+.
No external packages. Run with assertions enabled.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product
from math import isqrt


@lru_cache(None)
def partitions(n, cap):
    if n == 0:
        return ((),)
    return tuple((i,)+p for i in range(1,min(n,cap)+1)
                 for p in partitions(n-i,i))


@lru_cache(None)
def tuples_of_partitions(n, r):
    if r == 0:
        return ((),) if not n else ()
    return tuple((p,)+ps for i in range(n+1)
                 for p in partitions(i,i)
                 for ps in tuples_of_partitions(n-i,r-1))


def expand(s, p, z):
    # Exactly the gap/multiplicity construction, independent of cell positions.
    gaps = Counter(p)
    reps = Counter(z)
    out = []
    length = 0
    for u in range(1,s+1):
        length += 1 + gaps[s+1-u]
        out.extend([length]*(1+reps[u]))
    return tuple(reversed(out))


def predecessors(x):
    for j,p in enumerate(x):
        for i,d in enumerate(p):
            if i+1 < len(p) and p[i+1] == d:
                continue
            q = p[:i]+((d-1,) if d>1 else ())+p[i+1:]
            yield x[:j]+(q,)+x[j+1:]


def edges(items):
    # A common predecessor in disjoint copies of Young's lattice means adjacency.
    pred = defaultdict(list)
    ans = set()
    for i,x in enumerate(items):
        for y in predecessors(x):
            ans.update((j,i) for j in pred[y])
            pred[y].append(i)
    return ans


def extra_cliques(groups):
    ans = set()
    for members in groups.values():
        ans.update(combinations(members,2))
    return ans


def test(family,k,h,ordinary_sizes):
    square = family == 'square'
    q = (k*k if square else k*(k+1))+h
    assert k>=1 and 0<=h<=k-int(square)
    labels, vertices = [], []
    extras, sizes = defaultdict(list), defaultdict(list)
    expected_count = 0
    for j in range(-k, k+1-int(square)):
        a,b = k+j,k-j-int(square)
        u = h-j*(j+int(square))
        if u<0:
            continue
        expected_count += ordinary_sizes[u]
        for p,r,y,z in tuples_of_partitions(u,4):
            x = (expand(a,p,r),expand(b,y,z))
            assert sum(map(sum,x)) == q
            assert tuple(len(set(t)) for t in x) == (a,b)
            i = len(labels)
            labels.append((j,p,r,y,z))
            vertices.append(x)
            sizes[j].append(i)
            for c, (s,t,v,w,f) in enumerate(((a,p,r,y,z),(b,y,z,p,r))):
                if u==s and not w and not f and len(t)<=1 and len(v)<=1:
                    extras[j,c].append(i)
    assert len(set(vertices)) == len(vertices)
    if q<=23:
        # Small cases: build the entire vertex set without using staircases.
        all_pairs = tuples_of_partitions(q,2)
        scores = [len(set(x))+len(set(y)) for x,y in all_pairs]
        top = max(scores)
        assert top == isqrt(4*q+1)-1
        assert {v for v,d in zip(all_pairs,scores) if d==top} == set(vertices)
    ordinary = set()
    for ids in sizes.values():
        for x,y in edges([labels[i][1:] for i in ids]):
            ordinary.add((ids[x],ids[y]))
    assert len(ordinary)==expected_count
    # Each saturated set spans a clique. Left-hand saturated groups and
    # right-hand saturated groups in the next profile have all edges across.
    predicted = ordinary | extra_cliques(extras)
    for (j,c),ids in list(extras.items()):
        if c==0:
            predicted.update(product(ids,extras.get((j+1,1),())))
    actual = edges(vertices)
    assert actual == predicted, (family,k,h,len(actual ^ predicted))
    extra_count = (2*h*h+h+1 if square else 4*h*h-2*h+2) if k==h+int(square) else 0
    assert len(actual)-len(ordinary)==extra_count
    return labels, actual, len(ordinary)


def series(n):
    # Coefficients of the stable four-partition edge generating function.
    v = [len(tuples_of_partitions(i,4)) for i in range(n+1)]
    b = [6]+[16+8*(i-1)-2*(i%2==0) for i in range(1,n+1)]
    return [sum(v[i-j-1]*b[j] for j in range(i)) for i in range(n+1)]


def main():
    if not __debug__:
        raise RuntimeError('Please enable assertions.')
    max_h = 8
    ordinary = series(max_h)
    print('Counts for four-partition move graphs:',ordinary)
    print('Family h | first (if admissible), stable, next stable')
    for family in ('square','product'):
        for h in range(max_h+1):
            base = h+int(family=='square')
            previous = None
            counts = []
            for k in range(max(1,base),base+3):
                labels,graph,standard_count = test(family,k,h,ordinary)
                counts.append(len(graph))
                if k>base:
                    assert len(graph)==standard_count
                    if previous is not None:
                        assert previous == (labels,graph)
                    previous = (labels,graph)
            print(family,h,counts)
    print('All assertions passed.')


if __name__ == '__main__':
    main()
