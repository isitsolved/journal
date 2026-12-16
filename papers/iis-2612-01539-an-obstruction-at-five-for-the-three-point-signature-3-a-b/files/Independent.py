"""Independent arithmetic and Fourier check in a ninth cyclotomic residue field."""
from itertools import product, permutations
from collections import Counter
import sys
if not __debug__: raise SystemExit('enable assertions')
zero=(0,)*6
one=(1,0,0,0,0,0)
def const(n):return (n%5,0,0,0,0,0)
def add(a,b):return tuple((x+y)%5 for x,y in zip(a,b))
def neg(a):return tuple(-x%5 for x in a)
def mult(a,b):
    v=[0]*11
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):v[i+j]+=x*y
    for i in range(10,5,-1):
        v[i-3]-=v[i]
        v[i-6]-=v[i]
    return tuple(n%5 for n in v[:6])
def power(x,n):
    r=one
    while n:
        if n&1:r=mult(r,x)
        x=mult(x,x)
        n//=2
    return r
# z^6+z^3+1=0. The order of 5 modulo 9 is 6.
assert [pow(5,j,9) for j in range(1,7)]==[5,7,8,4,2,1]
z=(0,1,0,0,0,0)
al=add(power(z,3),const(-2))
assert mult(al,al)==const(3)
K=[add(const(t),mult(al,const(u))) for t,u in product(range(5),repeat=2)]
assert len(set(K))==25 and all(power(x,25)==x for x in K)
S=list(range(1,5))
P=[one]+[add(al,const(i))for i in range(5)]
# Work in the group algebra of the five additive phases. Quotient by
# 1+Z+Z^2+Z^3+Z^4 only at the end of computing each matrix entry.
def base(B):
    v=[B[i]%2 for i in range(5)]
    assert len(set(v[1:]))==1,v
    return v[0]^v[1]
# A split repeated root or a two-element orbit with nontrivial cubic character.
quad={i:[]for i in S}
for r in K:
    if r==zero:continue
    conj=power(r,5)
    if r>conj or (r!=conj and power(r,8)==one):continue
    norm=mult(r,conj)
    tr=add(r,conj)
    assert norm==const(norm[0]) and tr==const(tr[0])
    quad[norm[0]].append(-tr[0])
def infinite(a,b):
    if not a:return [0]
    return [-b*y+t for y in S for t in quad[a*pow(y,-1,5)%5]]
# All 15624 elements are used individually. The orbits have odd sizes.
# The two seventh-root types are classified by the element r^2232.
el=next(t for r in product(range(5),repeat=6) if r!=zero and (t:=power(r,2232))!=one)
assert power(el,7)==one
classes=({power(el,i) for i in (0,1,2,4)},{power(el,i) for i in (0,3,5,6)})
cubic=[{v:Counter() for v in K if v!=zero} for _ in classes]
counts=Counter()
for r in product(range(5),repeat=6):
    if r==zero:continue
    s=power(r,25)
    t=power(s,25)
    tr=add(add(r,s),t)
    norm=mult(mult(r,s),t)
    assert tr in K and norm in K
    counts[norm]+=1
    val=power(r,2232)
    assert val in classes[0] or val in classes[1]
    for j,c in enumerate(classes):
        if val in c:cubic[j][norm][tr[3]]+=1
assert set(counts.values())=={651} and len(counts)==24
def entry(t,j,a,b):
    c=add(al,const(-t))
    ans=Counter()
    for s in S:
        d=mult(const(s),b)
        if a==d and a in [mult(c,const(i)) for i in S]:ans[0]+=1
        for phase in infinite(a[3],d[3]):
            for u,m in cubic[j][mult(mult(c,a),d)].items():ans[(phase+u)%5]+=m
    return base(ans)
def matrix(t,j):return [[entry(t,j,a,b) for b in P] for a in P]
def gram(a,b):
    return [[sum(x*y for x,y in zip(c,d))%2 for d in zip(*b)] for c in zip(*a)]
def plus(a,b):return [[x^y for x,y in zip(c,d)]for c,d in zip(a,b)]
def bits(a):return ' '.join(''.join(map(str,row))for row in a)
def char(a):
    # Coefficient by principal minors, using row reduction in F2.
    v=0
    for mask in range(64):
        idx=[i for i in range(6) if mask>>i&1]
        rows=[sum(a[i][j]<<j for j in idx) for i in idx]
        for j in idx:
            h=next((x for x in rows if x>>j&1),None)
            if h is None:break
            rows.remove(h)
            rows=[x^h if x>>j&1 else x for x in rows]
        else:
            v^=1<<(6-len(idx))
    return v
for j in range(2):
    t0,u0,t2,u2=[matrix(t,i) for t in (0,2) for i in (j,1-j)]
    m=plus(gram(u0,t0),gram(u2,t2))
    print('branch',j)
    for a in [t0,u0,t2,u2,m]: print(bits(a))
    print('polynomial',bin(char(m)))
    assert char(m)==65
