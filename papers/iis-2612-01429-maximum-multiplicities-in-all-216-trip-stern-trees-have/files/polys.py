import itertools as it
from fractions import Fraction as F
def trim(a):
    a=list(a)
    while a and not a[-1]: a.pop()
    return a
def add(a,b):return trim(x+y for x,y in it.zip_longest(a,b,fillvalue=0))
def mul(a,b):
    v=[0]*(len(a)+len(b))
    for i,x in enumerate(a):
        for j,y in enumerate(b):v[i+j]+=x*y
    return trim(v)
def div(a,b):
    a=list(map(F,a));q=[0]*max(0,len(a)-len(b)+1)
    while len(a)>=len(b):
        i=len(a)-len(b);q[i]=a[-1]/b[-1]
        a=add(a,[0]*i+[-x*q[i] for x in b])
    return trim(q),a
def exact(a,b):
    q,r=div(a,b)
    assert not r and all(x==int(x) for x in q)
    return list(map(int,q))
def gcd(a,b):
    while b:a,b=b,div(a,b)[1]
    return exact(a,[a[0]])
def bez(p,q):
    a,b,u,v=[1],[],[],[1]
    f,g=p,q
    while g:
        w,r=div(f,g);f,g=g,r;w=[-x for x in w]
        a,u=u,add(a,mul(w,u));b,v=v,add(b,mul(w,v))
    assert len(f)==1
    def mod(x):return x.numerator*pow(x.denominator,-1,17)%17
    a,b=([mod(F(x)/f[0]) for x in t] for t in (a,b))
    c=exact(add(add(mul(a,p),mul(b,q)),[-1]),[17])
    return a,b,c
