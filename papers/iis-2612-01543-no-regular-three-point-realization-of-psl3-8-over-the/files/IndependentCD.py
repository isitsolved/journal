"""Independent check of two degree-one modifications for each of n=7,9.
No data files needed. Python 3.10+ without -O.
"""
from functools import reduce
from itertools import product, permutations
from operator import xor
from pathlib import Path
import json,sys
if not __debug__: raise SystemExit('enable assertions')
k=range(5)
K=range(125)
def coordinates(x):
    return [x%5,x//5%5,x//25]
def pack(p):
    return sum(5**i*(c%5) for i,c in enumerate(p))
def plus(a,b):
    return pack([x+y for x,y in zip(coordinates(a),coordinates(b))])
def times(a,b):
    p=[0]*5
    for i,x in enumerate(coordinates(a)):
        for j,y in enumerate(coordinates(b)):
            p[i+j]+=x*y
    for i in [4,3]:
        p[i-3]-=p[i]
        p[i-2]-=p[i]
    return pack(p[:3])
add=[[plus(a,b) for b in K] for a in K]
mul=[[times(a,b) for b in K] for a in K]
neg=mul[4]
invt=[None]+[mul[a].index(1) for a in K if a]
sq={mul[x][x] for x in K}
def sub(a,b):return add[a][neg[b]]
def m(*args):return reduce(lambda x,y:mul[x][y],args,1)
def f8(x,y):
    # product in F2[u]/(u^3+u+1)
    z=reduce(xor,(x<<i for i in range(3) if y&(1<<i)),0)
    for i in [4,3]:
        if z&(1<<i):z^=11<<(i-3)
    return z
def dickson(i,t,d):
    # r^i + r'^i from t=r+r', d=rr'
    if not i:return 2
    if i==1:return t
    j=i//2
    p=dickson(j,t,d)
    u=1
    for bit in bin(j)[2:]:
        u=m(u,u)
        if bit=='1':u=m(u,d)
    if i%2==0:return sub(m(p,p),m(2,u))
    return sub(m(p,dickson(j+1,t,d)),m(u,t))
def map_periods(n):
    x=next(v for v in K if dickson(n,v,1)==2 and all(dickson(i,v,1)!=2 for i in range(1,n)))
    y={7:3,9:2}[n]
    a,b=0,y
    vals={}
    for i in range(n):
        v=dickson(i,x,1)
        if v in vals:assert vals[v]==a
        vals[v]=a
        a,b=b,a^f8(y,b)
    assert a==0 and b==y
    return vals
def bessel(n):
    periods=map_periods(n)
    out={}
    for d in range(1,125):
        c=[0]*5
        for t in K:
            disc=sub(m(t,t),m(4,d))
            if disc in sq:
                if disc:continue
                value=1
            else:
                value=periods[dickson(15624//n,t,d)]
            c[t//25]^=value
        out[d]=c
    return out
def quotient(t):
    # target (alpha^2,0,1); all 29 surviving inclusions
    l=sub(5,t)
    g=(-1-t-t**3)%5
    for u,j in product(range(6),k):
        if (u,j)==(0,0):continue
        r=1 if u==5 else (-u)%5
        c=((-j+r*t*t)*pow(g,-1,5))%5
        d=(-r-t*c)%5
        a=r*d%5
        y=m(sub(m(25,r),j),invt[l])
        assert y>=5
        assert m(y,add[m(5,c)][d])//5==a
        if u==5:
            A=(0,sub(add[m(l,a)][m(j,c)],m(c,25)),1,0)
        else:
            p=m(d,5)
            A=(1,sub(p,m(25,c)),u,add[add[m(u,p)][m(l,a)]][m(j,c)])
        assert sub(m(A[0],A[3]),m(A[1],A[2]))
        yield A
def coefficient(A,h,b,B):
    x,y,z,t=A
    vals=[0]*5
    for v in range(1,5):
        j=m(v,b)
        if z:
            D=sub(m(x,t),m(y,z))
            w=m(h,j,D,invt[z],invt[z])
            phase=m(add[m(h,x)][m(j,t)],invt[z])//25
            for i,c in enumerate(B[w]):vals[(phase-i)%5]^=c
        elif m(h,x)==m(j,t):
            vals[m(h,y,invt[t])//25]^=1
    return vals
def matrix(t,B):
    R=[1,5,6,7,8,9]
    out=[[1]+[0]*6]
    for h in R:
        row=[0]
        for b in R:
            values=[coefficient(A,h,b,B)for A in quotient(t)]
            v=[reduce(xor,x)for x in zip(*values)]
            assert len(set(v[1:]))==1
            row.append(v[0]^v[1])
        out.append(row)
    return out
def det(A):
    r=0
    for p in permutations(range(len(A))):
        x=1
        for i,j in enumerate(p):
            x=f8(x,A[i][j])
            if not x:break
        r^=x
    return r
def rank(A):
    # binary rank on restriction of scalars
    rows=[]
    for r in A:
        for i in [1,2,4]:
            z=sum(f8(x,i)<<(3*j)for j,x in enumerate(r))
            for w in rows:z=min(z,z^w)
            if z:rows.append(z)
    assert len(rows)%3==0
    return len(rows)//3
def test(n):
    B=bessel(n)
    A=[matrix(t,B)for t in range(2)]
    for a in A:
        print(n,*(''.join(map(str,row))for row in a))
        assert det(a)
    null=[]
    for c in range(8):
        D=[[x^f8(c,y)for x,y in zip(a,b)]for a,b in zip(A[1],A[0])]
        null.append(7-rank(D))
    print(n, null, sum(null))
    assert sum(null)=={7:2,9:4}[n]
if __name__=='__main__':
    for n in [7,9]:test(n)
