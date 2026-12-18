"""Cubic resolvent conditional on a supplied Desarguesian plane and inert 3."""
from itertools import combinations
from math import isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'halfsums'))
from Recover import times,trace,const,evaluate,scale,lift,poly,center,rawmul
if not __debug__: raise SystemExit('enable assertions')
def mul(a,b):
    v=0
    while b:
        if b&1:v^=a
        a=(a<<1)^(11 if a&4 else 0);b>>=1
    return v
def inv(a):
    assert a
    return next(b for b in range(1,8) if mul(a,b)==1)
def det(a,b):
    return mul(a[0],b[1])^mul(b[0],a[1])
def labels():
    x,y,z=1,0,0
    line={}
    for j in range(73):
        if z==0:line[-j%73]=(x,y)
        x,y,z=z,x^mul(2,z),y
    assert (x,y,z)==(1,0,0) and len(line)==9
    assert len({(i-j)%73 for i in line for j in line if i!=j})==72
    return line
def partition():
    d=labels()
    pairs=list(combinations(d,2))
    ans=[[]for _ in range(3)]
    classes=[frozenset([a,inv(a)]) for a in (2,4,6)]
    assert len(set(classes))==3 and all(mul(a,a)==b for a,b in [(2,4),(4,6),(6,2)])
    for i,ab in enumerate(pairs):
        for cd in pairs[i+1:]:
            if set(ab)&set(cd):continue
            a,b,c,e=map(d.get,ab+cd)
            p=mul(det(a,c),det(b,e));q=mul(det(a,e),det(b,c))
            w=mul(p,inv(q))
            ans[classes.index(frozenset([w,inv(w)]))].append((ab,cd))
    assert all(len(t)==126 for t in ans)
    assert all(len({frozenset(a+b)for a,b in t})==126 for t in ans)
    return ans
parts=partition()
def H(x,m,unit=1,slow=False):
    """Three invariant sums, each evaluated as a local trace over one line."""
    assert 1<=unit<73 and len(x)==73
    def shift(i):
        j=unit*i%73
        return x[-j:]+x[:-j]
    product=rawmul if slow else times
    def bil(a,b):
        if slow:return trace(product(a,b,m),m)
        return (293*sum(u*v for u,v in zip(a,b))-4*sum(a)*sum(b))%m
    v={p:product(shift(p[0]),shift(p[1]),m) for p in combinations(labels(),2)}
    w={p:product(y,y,m) for p,y in v.items()}
    return [sum(bil(w[a],v[b])+bil(v[a],w[b]) for a,b in group)%m for group in parts]
def horner(T,z,m):
    a=const(T[-1],m)
    for c in T[-2::-1]:
        a=[(t-c)%m for t in times(a,z,m)]
    return a

def interpolate(x,b):
    """Solve T(x)=b in the period basis at 3. T is in ascending order."""
    ps=[const(1,3)]
    for _ in range(72):ps.append(times(ps[-1],x,3))
    a=[[*row,c%3]for row,c in zip(zip(*ps),b)]
    for j in range(73):
        i=next(i for i in range(j,73)if a[i][j])
        a[i],a[j]=a[j],a[i]
        a[j]=[t*a[j][j]%3 for t in a[j]]
        for i in range(73):
            if i!=j and a[i][j]:
                a[i]=[(u-a[i][j]*v)%3 for u,v in zip(a[i],a[j])]
    T=[center(r[-1],3) for r in a]
    while T[-1]==0:T.pop()
    assert horner(T,x,3)==[t%3 for t in b]
    return T

def choose(x,unit):
    # Exact separation modulo 3 by a fixed sparse period vector if necessary.
    for t in ([0,1],[0,1,1],[0,1,-1],[0,1,0,1],[0,1,1,-1]):
        if len(set(H(horner(t,x,3),3,unit)))>1:return t
    b=[1,-1]+[0]*71
    assert len(set(H(b,3,unit)))>1
    return interpolate(x,b)

def height(f,T):
    def good(r):
        v=1
        for c in f[1:]:v=v*r-abs(c)
        return v>=0
    l=0;r=1
    while not good(r):l,r=r,2*r
    while r>l+1:
        j=(l+r)//2
        if good(j):r=j
        else:l=j
    return 18396*sum(abs(c)*r**i for i,c in enumerate(T))**6

def root3(f):
    """Find one root of f mod 3 in the supplied period basis by trace splitting."""
    if len(f)!=74 or f[0]!=1 or any(type(c)!=int for c in f):
        raise ValueError('monic polynomial of degree 73 needed')
    lo=f[:0:-1]
    x=[0,1]+[0]*71
    conjugates=[]
    v=x
    for _ in range(73):
        conjugates.append(v)
        cube=[0]*217
        cube[::3]=v
        for i in range(216,72,-1):
            c=cube[i]%3
            if c:
                for j,a in enumerate(lo):cube[i-73+j]-=c*(a%3)
        v=[c%3 for c in cube[:73]]
    if v!=x or any(sum(c*t**(73-i) for i,c in enumerate(f))%3==0 for t in range(3)):
        raise ValueError('reducible modulo 3')
    zero=[0]*73
    one=const(1,3)
    def trim(p):
        while p and p[-1]==zero:p.pop()
        return p
    def monic(p):
        if not p or p[-1]==one:return p
        # Product of the other 72 conjugates divided by its norm in F3.
        def partial(n):
            if n==1:return p[-1]
            if n%2:
                v=partial(n-1)
                return times(p[-1],v[-1:]+v[:-1],3)
            h=n//2
            v=partial(h)
            return times(v,v[-h:]+v[:-h],3)
        s=partial(72)
        r=s[-1:]+s[:-1]
        norm=times(r,p[-1],3)
        assert len(set(norm))==1 and norm[0]
        r=scale(r,-norm[0],3)
        return [times(t,r,3)for t in p]
    def minus(a,b):
        return [(u-v)%3 for u,v in zip(a,b)]
    def divide(a,b):
        c=a[:]
        out=[]
        while len(c)>=len(b):
            q=c.pop()
            out.append(q)
            if q!=zero:
                k=len(c)+1-len(b)
                for j,t in enumerate(b[:-1]):c[k+j]=minus(c[k+j],times(q,t,3))
        return out[::-1],trim(c)
    def gcd(a,b):
        while b:
            _,c=divide(a,b)
            a,b=b,monic(c)
        return a
    # Polynomial G_j(X) = sum eta_(i+j) * X^(3^i) modulo f.
    # Keep a nonempty trace fiber, preferring a small one.
    p=[const(c,3) for c in reversed(f)]
    for j in range(73):
        if len(p)==2:break
        g=[list(v) for v in zip(*(conjugates[-j:]+conjugates[:-j]))]
        for t in range(3):
            h=[minus(g[0],const(t,3))]+g[1:]
            r=gcd(p,monic(trim(h)))
            if len(r)>1:
                if len(r)<len(p) and 2*(len(r)-1)>len(p)-1:
                    p,rem=divide(p,r)
                    assert not rem
                    if len(p)>2 and t==0:
                        # The complement can include both remaining fibers.
                        other=monic(trim([minus(g[0],one)]+g[1:]))
                        sub=gcd(p,other)
                        if len(sub)>1:p=sub
                else:p=r
                break
        else:raise AssertionError('no trace fiber')
    assert len(p)==2 and p[1]==one
    z=scale(p[0],-1,3)
    assert len(set(z))>1 and not any(evaluate(f,z,3))
    return z

def certify(f,x=None,unit=1,T=None):
    """Given the certified plane with base block unit*D, decide triviality
    of the semilinear quotient. f monic descending. x optional root mod 3.
    This function does not test the prerequisite plane certificate."""
    if len(f)!=74 or f[0]!=1 or any(type(c)!=int for c in f):
        raise ValueError('monic polynomial of degree 73 needed')
    if x is None:x=root3(f)
    if type(unit)!=int or not 1<=unit<73 or len(x)!=73 or any(type(v)!=int for v in x) or len({v%3 for v in x})<2 or any(evaluate(f,x,3)):
        raise ValueError('need a primitive root in the inert algebra at 3')
    if T is None:T=choose(x,unit)
    if not T or not all(type(c)==int for c in T):raise ValueError('bad T')
    h=H(horner(T,x,3),3,unit)
    if len(set(h))==1:raise ValueError('T does not separate modulo 3')
    j=next(i for i in range(3) if h.count(h[i])==1)
    B=height(f,T)
    k=1
    while 3**k<=(2*B)**3:k+=1
    l=1
    while l<k:
        next_l=min(k,2*l)
        x=lift(f,x,l,next_l)
        l=next_l
    m=3**k
    values=H(horner(T,x,m),m,unit)
    assert [v%3 for v in values]==h
    n=center(values[j],m)
    return dict(linear=abs(n)<=B,T=T,selected=j,k=k,B=B,residues=h,center=n)

def main():
    x=[-1]+[0]*72
    f=[center(u,3**115) for u in poly(x,115)]
    # All conjugates of -eta_0 have modulus at most 4.
    assert 2*5**73<3**115 and not any(evaluate(f,x,3**115))
    fast=H(x,3**18)
    assert [center(a,3**18)for a in fast]==[-13979,-23355,-31266]
    assert fast==H(x,3**18,slow=True)
    b=[1,-1]+[0]*71
    for unit in range(1,73):
        assert len(set(H(b,3,unit)))>1
    assert H(b,3,slow=True)==[1,2,1]
    print('All 72 plane orientations separate. Two direct products agree.',flush=True)
    proof=certify(f,x)
    print('Control',proof,flush=True)
    assert proof['linear']
    auto=root3(f)
    assert sorted(auto)==[0]*72+[2]
    assert certify(f,auto)==proof
    print('Deterministic trace splitting agrees.',flush=True)
    T=interpolate(x,b)
    assert T==[0,-1,0,1]
    proof=certify(f,x,T=T)
    assert proof['linear']
    print('Control with interpolation',proof,flush=True)
    try:certify(f,x,T=[1])
    except ValueError as e:assert 'separate' in str(e)
    else:raise AssertionError('missing degeneracy check')
    f[-1]+=3
    # A negative result distinguishes failure of at least one prerequisite.
    # We have not proved the plane for this perturbed input.
    check=certify(f,x)
    assert not check['linear']
    print('Perturbation rejected at',check['k'],'digits. Plane not assumed in this test.')
if __name__=='__main__':main()
