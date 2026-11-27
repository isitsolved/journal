from itertools import combinations, product
from collections import Counter
def mul(a,b):
    t=(a if b&1 else 0)^(a<<1 if b&2 else 0)
    return t^(7 if t&4 else 0)  # F2[x]/(x²+x+1)
def dot(p,l): return mul(p[0],l[0])^mul(p[1],l[1])^mul(p[2],l[2])
def mask(xs): return sum(1<<x for x in xs)
V=[p for p in product(range(4),repeat=3) if next((x for x in p if x),0)==1]
L=[mask(i for i,p in enumerate(V) if dot(p,l)==0) for l in V]
assert len(L)==21 and all(t.bit_count()==5 for t in L)
assert all((a&b).bit_count()==1 for a,b in combinations(L,2))
C=Counter()
for xx in combinations(range(21),5):
    X=mask(xx); F=mask(i for i,l in enumerate(L) if (l&X).bit_count()>=2)
    n=5-F.bit_count()
    if n<0: continue
    for add in combinations([i for i in range(21) if not F>>i&1],n):
        Y=F|mask(add); pts=[p for p in range(21) if not X>>p&1]
        if any((L[p]&Y).bit_count()>1 for p in pts): continue
        U=mask(i for i,l in enumerate(L) if not Y>>i&1 and not l&X)
        E=[p for p in pts if not L[p]&Y]
        if any(not L[p]&U for p in E): C['blocked']+=1; continue
        assert X in L and Y in L and not U and not E
        assert X>>L.index(Y)&1
        C['biaffine']+=1
assert C=={'blocked':1680,'biaffine':105}
