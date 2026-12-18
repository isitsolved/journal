"""Short-factor certificate for a plane on degree-73 roots. Only integer arithmetic.
External univariate polynomials use descending order, ring elements ascending order.
The generator needs f alone and the chosen orientation. No root oracle or database.
"""
from pathlib import Path
import sys,json
from math import isqrt
if not __debug__:raise SystemExit('enable assertions')
N=73
K=176
J=244
def check_bounds():
    # 1+RMS bounds in units of 1/100 for 72,9,64 coordinates respectively.
    assert 73*745383+1000*36**2<764*73000
    assert 8*745383+18250<5982*1000
    assert 5982*100**2<72*912**2
    assert 764*100**2<9*922**2 and 764*100**2<64*346**2
    assert 146*1012**72*1022**9 < 3**K*100**81
    assert 146*1012**72*446**64 < 3**J*100**136
    assert 2*1012**73<3**K*100**73
check_bounds()
def design(u):
    if type(u)!=int or not 1<=u<73:raise ValueError('orientation')
    x,y,z=1,0,0
    d=[]
    for j in range(73):
        if not z:d.append((-u*j)%73)
        x,y,z=z,x^((z<<1)^(11 if z>=4 else 0)),y
    assert (x,y,z)==(1,0,0) and len(d)==9 and len({(i-j)%73 for i in d for j in d})==73
    return sorted(d)
Z=[0]*N
one=[1]+[0]*72
X=[0,1]+[0]*71
def plus(a,b):return [x+y for x,y in zip(a,b,strict=True)]
def scale(a,c):return [c*x for x in a]
def center(a,m):return [(x+m//2)%m-m//2 for x in a]
def deriv(f):return [(73-i)*v for i,v in enumerate(f[:-1])]
def monic(f):
    if not (type(f)==list and len(f)==74 and f[0]==1 and all(type(i)==int for i in f)):
        raise ValueError('expected monic integer polynomial of degree 73')
class Ring:
    def __init__(self,f,m=0):
        monic(f)
        self.lo=f[:0:-1] if not m else center(f[:0:-1],m)
        self.m=m
    def reduce(self,c):
        lo=self.lo
        for i in range(len(c)-1,72,-1):
            t=c[i]
            if self.m:t%=self.m
            if t:
                for j,v in enumerate(lo):c[i-73+j]-=t*v
        return center(c[:73],self.m) if self.m else c[:73]
    def mul(self,a,b):
        c=[0]*145
        for i,v in enumerate(a):
            if v:
                for j,w in enumerate(b):c[i+j]+=v*w
        return self.reduce(c)
    def value(self,f,x):
        r=scale(one,f[0])
        for a in f[1:]:
            r=self.mul(r,x)
            r[0]+=a
        return center(r,self.m) if self.m else r
    def inverse3(self,a):
        assert self.m==3
        # The ring is already known to be a field when this is called.
        b=one
        for c in bin(3**73-2)[2:]:
            b=self.mul(b,b)
            if c=='1':b=self.mul(b,a)
        if self.mul(b,a)!=one:raise ValueError('nonunit')
        return b
def roots3(f):
    r=Ring(f,3)
    v=X
    roots=[]
    for j in range(N):
        roots.append(v)
        v=r.mul(r.mul(v,v),v)
    if v!=X or len(set(map(tuple,roots)))!=73 or any(sum(c*t**(73-i) for i,c in enumerate(f))%3==0 for t in range(3)):
        raise ValueError('reducible modulo 3')
    return roots
def frobenius(f,roots,precision=K):
    y=roots[1]
    d=deriv(f)
    r=Ring(f,3)
    inv=r.inverse3(r.value(d,y))
    k=1
    while k<precision:
        k=min(precision,2*k)
        r=Ring(f,3**k)
        # One Newton correction using the inverse at the old approximation,
        # refined at that approximation before updating the root.
        inv=r.mul(inv,plus(scale(one,2),scale(r.mul(inv,r.value(d,y)),-1)))
        y=center(plus(y,scale(r.mul(r.value(f,y),inv),-1)),r.m)
        # The old inverse is now only correct to the PREVIOUS precision.
        inv=r.mul(inv,plus(scale(one,2),scale(r.mul(inv,r.value(d,y)),-1)))
    assert r.value(f,y)==Z
    basis=[one]
    for _ in range(72):basis.append(r.mul(basis[-1],y))
    v=X
    out=[]
    for j in range(N):
        assert center(v,3)==roots[j]
        out.append(v)
        v=center([sum(a*b for a,b in zip(v,col)) for col in zip(*basis)],r.m)
    assert v==X
    return out
def relation(cols,m):
    # Find the monic relation by unit pivots.
    a=[list(x) for x in zip(*cols)]
    for j in range(N):
        i=next(i for i in range(j,N) if a[i][j]%3)
        a[j],a[i]=a[i],a[j]
        inv=pow(a[j][j],-1,m)
        a[j]=[x*inv%m for x in a[j]]
        for k in range(N):
            if k!=j:
                t=a[k][j]
                a[k]=[(x-t*y)%m for x,y in zip(a[k],a[j])]
    return [1]+center([-v[-1] for v in reversed(a)],m)
def newton(f):
    t=[73]
    for j in range(1,145):
        t.append(-sum(f[i]*t[j-i] for i in range(1,min(74,j)))-(j*f[j] if j<=73 else 0))
    return t
def universal(f):
    # Independent of the signature, height or field discriminant.
    h=isqrt(sum(x*x for x in f)-1)+1
    def need(d):
        bound=max(14**73*h**9,73*14**72*2**d*h**10)
        k=2
        while 3**k<=2*bound:k+=1
        return k
    return need(9),need(64)
def build(f,u=1,general=False):
    monic(f)
    if not 0<=-f[1]<=36:raise ValueError('trace normalization')
    d=design(u)
    k=universal(f)[0] if general else K
    roots=frobenius(f,roots3(f),k)
    m=3**k
    r=Ring(f,m)
    a=[one]
    for i in d:
        a=[one]+[center(plus(v,scale(r.mul(w,roots[i]),-1)),m) for w,v in zip(a,a[1:]+[Z])]
    shift=(-9*f[1]+36)//73
    y=center(plus(scale(a[1],-1),scale(one,-shift)),m)
    powers=[one]
    for _ in range(73):powers.append(r.mul(powers[-1],y))
    g=relation(powers,m)
    assert r.value(g,y)==Z
    # Coefficients of g(Y)/(Y-y) as polynomials in the root algebra.
    ts=[one]
    for i in range(1,73):ts.append(center(plus(r.mul(ts[-1],y),scale(one,g[i])),m))
    tr=center(newton(f),m)
    A=[]
    for v in a:
        dual=center([sum(x*z for x,z in zip(v,tr[i:i+73])) for i in range(73)],m)
        A.append(center([sum(x*z for x,z in zip(dual,t)) for t in reversed(ts)],m))
    return dict(f=f,g=g,A=A,unit=u,general=True) if general else dict(f=f,g=g,A=A,unit=u)
def recover_complement(f,g,A,precision=J):
    # Hensel inversion only in the *known* line algebra, no extra digits of point roots.
    d=len(A)-1
    assert 0<d<73 and precision>=2
    h=A[0]
    b=Ring(g,3).inverse3(center(h,3))
    k=1
    while k<precision:
        k=min(2*k,precision)
        s=Ring(g,3**k)
        b=s.mul(b,plus(scale(one,2),scale(s.mul(h,b),-1)))
    assert s.mul(h,b)==one
    r=Ring(g)
    sq=r.mul(h,h)
    B=[]
    for i in range(74):
        v=scale(sq,f[i])
        for j in range(max(1,i-(73-d)),min(i,d)+1):
            v=plus(v,scale(r.mul(A[j],B[i-j]),-1))
        if i<=73-d:
            c=s.mul(b,v)
            if r.mul(c,h)!=v:raise ValueError('nonintegral or oversized cofactor')
            B.append(c)
        elif v!=Z:raise ValueError('nonzero division remainder')
    assert B[0]==h
    return B
def verify(c):
    f,g,A,u=[c[k] for k in ('f','g','A','unit')]
    monic(f);monic(g)
    if not 0<=-f[1]<=36:raise ValueError('trace normalization')
    shift=(-9*f[1]+36)//73
    if not (len(A)==10 and all(type(v)==list and len(v)==73 and all(type(t)==int for t in v) for v in A)):raise ValueError('factor shape')
    d=design(u)
    xs=roots3(f)
    roots3(g)
    h=deriv(g)[::-1]
    if A[0]!=h or A[1]!=scale(Ring(g).mul(h,plus(X,scale(one,shift))),-1):raise ValueError('normalization')
    r=Ring(f,3)
    y=center(plus([sum(v) for v in zip(*(xs[i] for i in d))],scale(one,-shift)),3)
    if r.value(g,y)!=Z:raise ValueError('line root')
    a=[r.value(t[::-1],y) for t in A]
    for i in d:
        v=a[0]
        for t in a[1:]:v=center(plus(r.mul(v,xs[i]),t),3)
        if v!=Z:raise ValueError('flag')
    return recover_complement(f,g,A,universal(f)[1] if c.get('general',False) else J)
if __name__=='__main__':
    if len(sys.argv) not in (3,4):raise SystemExit('Plane.py coefficients.json certificate.json [unit]')
    f=json.loads(Path(sys.argv[1]).read_bytes())
    c=build(f,int(sys.argv[3]) if len(sys.argv)>3 else 1)
    verify(c)
    Path(sys.argv[2]).write_bytes((json.dumps(c,separators=(',',':'))+'\n').encode())
    print('Plane verified. No claim of full group.')
