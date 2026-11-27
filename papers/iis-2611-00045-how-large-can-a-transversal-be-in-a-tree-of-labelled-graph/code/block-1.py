from itertools import product
from random import Random
from functools import cache
K1, E2, K2, P3 = [0], [0,0], [2,1], [2,5,2]

def stats(g):
    n=len(g); full=(1<<n)-1; mis=[]
    def visit(i,mask,dom):
        if i==n:
            if dom==full: mis.append(mask)
            return
        visit(i+1,mask,dom)
        if not (dom>>i)&1:
            visit(i+1,mask|(1<<i),dom|(1<<i)|g[i])
    visit(0,0,0)
    @cache
    def hit(edges):
        if not edges: return 0
        e=min(edges,key=int.bit_count)
        return 1+min(hit(tuple(z for z in edges if not z&(1<<v)))
                     for v in range(n) if (e>>v)&1)
    return min(map(int.bit_count,mis)),hit(tuple(mis))

def check(m,r,fs):
    g=[]; blocks=[]
    for f in fs:
        o=len(g); blocks.append(((1<<len(f))-1)<<o)
        g.extend(x<<o for x in f)
    def join(a,b):
        for v in range(len(g)):
            if (blocks[a]>>v)&1: g[v]|=blocks[b]
            if (blocks[b]>>v)&1: g[v]|=blocks[a]
    for j in range(r):
        for k in range(m):
            p=m+j*m+k; join(k,p)
            for l in range(k): join(m+j*m+l,p)
    i,d=stats(g); ids=list(map(stats,fs))
    I=sum(x for x,y in ids[:m]); U=sum(y for x,y in ids[:m])
    H=sum(map(len,fs[m:])); s=max(map(len,fs[:m]))
    assert i<=I and m*i<=(m-r)*I+H
    assert m*d<=min((r+1)*U,U+H)
    assert (1<<(len(g)-d))*s**d>=d**d
    if (m,r)==(2,1):
        a,b,x,y=[v for _,v in ids]
        assert d==min(a+b,a+x,b+y)
    return len(g),i,d

for fs in product((K1,E2,K2,P3),repeat=4): check(2,1,fs)
rng=Random(611)
for _ in range(120): check(3,2,[rng.choice((K1,E2,K2)) for _ in range(9)])
assert check(2,1,[K1]*4)==(4,2,2)
p4=[2,5,10,4]
assert check(2,1,[p4,p4,K2,K2])==(12,3,4)
