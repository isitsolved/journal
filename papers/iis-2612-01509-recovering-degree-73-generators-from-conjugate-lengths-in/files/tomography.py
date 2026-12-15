"""Integral certificates for the involution measurements.  Python 3.11+, no packages."""
from itertools import combinations
from collections import defaultdict, Counter
from math import comb
from hashlib import sha256
from pathlib import Path
import sys
if not __debug__: raise RuntimeError("Enable assertions")

def mul(a,b):
    v=0
    while b:
        if b&1:v ^= a
        b >>= 1
        a = (a<<1) ^ (11 if a&4 else 0)
    return v
def scale(a,x):return sum(mul(a,(x>>(3*j))&7)<<(3*j) for j in range(3))
def dot(x,y):return mul(x&7,y&7)^mul((x>>3)&7,(y>>3)&7)^mul(x>>6,y>>6)
P=tuple(range(1,512))
rep={x:min(scale(a,x) for a in range(1,8)) for x in P}
P=tuple(sorted(set(rep.values())))
lines={a:tuple(v for v in P if dot(a,v)==0) for a in P}
edges=list(combinations(P,2))
idx={e:k for k,e in enumerate(edges)}
assert len(P)==73 and all(len(L)==9 for L in lines.values())
assert Counter(e for L in lines.values() for e in combinations(L,2))==Counter(edges)
def transformations():
    mat=[]
    through=defaultdict(list)
    for c in P:
        for a,L in lines.items():
            if c not in L:continue
            for b in range(1,8):
                r=scale(b,a)
                g={v:rep[v^scale(dot(r,v),c)] for v in P}
                assert tuple(v for v in P if v==g[v])==L
                assert all(g[g[v]]==v for v in P)
                m=tuple(idx[v,g[v]] for v in P if v<g[v])
                assert len(m)==32
                through[c].append((len(mat),a,g))
                mat.append(m)
    assert len(set(mat))==len(mat)==4599
    return mat,through

def certify():
    mat,T=transformations()
    assert all(n==56 for n in Counter(j for m in mat for j in m).values())
    assert len(set(j for m in mat for j in m))==2628
    # M has rows indexed by involutions, columns indexed by edges.
    # Check every column of M^t times the transpose of the proposed left inverse.
    h=sha256()
    for a,L in lines.items():
        for x,y in combinations(L,2):
            col=idx[x,y]
            b=defaultdict(int)
            for c in L:
                endpoint=c in (x,y)
                for j,axis,g in T[c]:
                    if axis==a:coef=42 if endpoint else -14
                    else:coef=1+7*int(g[x]==y)-7*int(endpoint)
                    for k in mat[j]:b[k]+=coef
            assert {k:v for k,v in b.items() if v}=={col:448}
            h.update(col.to_bytes(2,'little')+b[col].to_bytes(2,'little'))
    print("M dimensions",len(mat),len(edges),"inverse scale 448",h.hexdigest())
    # Independent height test with both ordinary and modular arithmetic.
    z={x:i*i+2*i+1 for i,x in enumerate(P)}
    s=sum(z.values())
    z={x:73*v-s for x,v in z.items()}
    norm=sum(v*v for v in z.values())
    heights=[sum(z[v]*z[g[v]] for v in P) for c in P for j,axis,g in T[c]]
    assert sum(heights)==511*norm
    for p in (3,5,11,157):
        assert (sum(heights)*pow(511,-1,p))%p==norm%p
    print("centered sample",norm,len(set(heights)),"distinct values (illustrative only)")

if __name__=="__main__":certify()
