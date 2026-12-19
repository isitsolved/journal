"""Exhaust the four monomial boxes without importing either proof implementation.

This checks the implication AFTER the Hilbert function has been matched
by a monomial ideal containing the pure powers. It does not prove EGH.
Run with Python 3.8 or later. All tests use exact integers.
"""
from itertools import product
from math import comb

def check(ok, context):
    if not ok:
        raise ValueError(context)

def minima(m, d):
    """Enumerate each down-set exactly once by heights along the last axis."""
    base = list(product(range(d), repeat=m-1))
    previous = []
    low = []
    for j, v in enumerate(base):
        parents = [j - d**(m-2-i) for i, t in enumerate(v) if t]
        previous.append(parents)
        low.append(max(0, d+1-sum(v)))
    heights = [0]*len(base)
    count = [0]*(d**m+1)
    best = [d**m+1]*len(count)
    def visit(j, size, cut):
        if j == len(base):
            count[size] += 1
            best[size] = min(best[size], cut)
            return
        top = min((heights[i] for i in previous[j]), default=d)
        for height in range(top+1):
            heights[j] = height
            visit(j+1, size+height, cut+min(low[j],height))
    visit(0,0,0)
    return count, best

def check_box(m, d):
    count, best = minima(m, d)
    N = comb(m+d,d)
    # Lex order on fixed-length digit strings equals numeric order.
    target = [0]
    for x in product(range(d),repeat=m):
        target.append(target[-1]+int(sum(x)<=d))
    check(best == target, ('mismatch at length',m,d,
          [i for i, (a,b) in enumerate(zip(best,target)) if a!=b]))
    check(all(count) and count == count[::-1],('duality',m,d))
    # Compare inverse to the source's ordered tuples, including the sentinel.
    omega = sorted((a for a in product(range(d+1),repeat=m+1)
                    if sum(a)==d and d not in a[1:m]), reverse=True)
    check(len(omega)==N-m+1,('cardinality',m,d))
    answers = []
    for r, a in enumerate(omega, m):
        projected = sum(t*d**(m-1-i) for i,t in enumerate(a[:m]))
        largest = max(L for L, cut in enumerate(best) if cut<=N-r)
        check(largest==projected,('inverse',m,d,r))
        answers.append(largest)
    print(f'(m,d)=({m},{d}) nonempty={sum(count)-1} lengths={len(count)} r={m}..{N}')
    print('maxima',*answers)
    return sum(count)-1, len(count), len(answers)

if __name__=='__main__':
    totals = [check_box(*box) for box in [(3,4),(3,3),(4,2),(5,2)]]
    print('Totals (nonempty, lengths including zero, parameter choices):',
          *(sum(col) for col in zip(*totals)))
