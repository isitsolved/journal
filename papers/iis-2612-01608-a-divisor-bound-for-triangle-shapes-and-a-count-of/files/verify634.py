"""Exact arithmetic companion for #634. Python >=3.10. No external packages.
python verify634.py               # run all checks
python verify634.py 2875 154 280  # list candidate records (not placement tests)
Parameters for W,Beta,Theta,Double,Alpha,QP are (u,v); otherwise (a,b).
Implements Paliy's 13 necessary rows, not a completeness proof for geometry.
The first four rows exclude t=1, using Beeson/Rosu for W and Beta.
"""
from fractions import Fraction
from math import gcd, isqrt, prod
from collections import defaultdict
from functools import lru_cache
from sys import argv

def square(n):
    return n >= 0 and isqrt(n)**2 == n

def factor(n):
    assert n >= 1
    p, fac = 2, {}
    while p*p <= n:
        while n%p == 0:
            fac[p] = fac.get(p,0) + 1
            n //= p
        p += 1 if p == 2 else 2
    if n>1: fac[n] = 1
    return fac

def tau(n):
    return prod(k+1 for k in factor(n).values())

def classical(n):
    return (any(n%j == 0 and square(n//j) for j in (1,2,3,6))
            or all(p%4 != 3 or k%2 == 0 for p,k in factor(n).items()))

def splits(n):
    # unordered factor pairs from assigning entire prime powers
    a = [1]
    for p,k in factor(n).items():
        a += [x*p**k for x in a]
    return [(x,n//x) for x in a if x*x<n]

def square_scales(n):
    a = [1]
    for p,k in factor(n).items():
        a = [x*p**i for i in range(1+k//2) for x in a]
    return sorted(a)

@lru_cache(None)
def local(D,p,k):
    # Direct search for small primes is deliberate. No runtime bound claimed.
    a = [x for x in range(p) if (x*x-D)%p == 0]
    m = p
    for _ in range(1,k):
        a = [x+i*m for x in a for i in range(p) if ((x*x-D)//m+2*i*x)%p == 0]
        m *= p
    return a

def norm_pairs(D,d):
    roots, m = [0], 1
    for p,k in factor(d).items():
        q = p**k
        inv = pow(m,-1,q)
        roots = [r+m*((s-r)*inv%q) for r in roots for s in local(D,p,k)]
        m *= q
    seen = set()
    for r in roots:
        z = Fraction(2*r-1,2*d).limit_denominator(isqrt(d-1))
        v = z.denominator
        u = r*v - d*z.numerator
        if 0<u<v and gcd(u,v)==1 and D*v*v-u*u==d:
            assert r not in seen and (-r)%d not in seen and 2*r%d
            seen.add(r)
            yield u,v

@lru_cache(None)
def primitive(d):
    # All records with coefficient d. d=1 is irrelevant for nonclassical n.
    out=set()
    if d==1: return out
    for D,tag in ((2,'W'),(3,'Beta')):
        for u,v in norm_pairs(D,d): out.add((tag,u,v))
    differences = splits(d) if d%2 else (splits(d//4) if d%4==0 else [])
    for r,s in differences:
        u,v = ((s-r)//2,(s+r)//2) if d%2 else (s-r,s+r)
        if gcd(u,v)==1:
            out.add(('Theta',u,v))
            if v<2*u: out.add(('Double',u,v))
    def norm(tag,a,b):
        if a>0 and b>0 and gcd(a,b)==1 and square(a*a+b*b+(-1 if tag=='E60' else 1)*a*b):
            out.add((tag,a,b))
    for r,s in splits(d):
        for tag,c,b in [('Alpha',s-r,r),('QP',s-r,2*r-s)]:
            if c>b>0 and square(c) and square(c-b):
                u,v=isqrt(c-b),isqrt(c)
                if gcd(u,v)==1: out.add((tag,u,v))
        norm('E60',r,s)
        norm('E120',r,s)
        norm('F1',s-r,r)
        norm('I120',s-2*r,r)
        norm('F4',s-r,2*r-s)
        if (2*r-s)%3==0: norm('F2',(2*r-s)//3,(2*s-r)//3)
    if d%3==0:
        for r,s in splits(d//3): norm('F3',2*r-s,s-r)
    assert len(out) <= 5*2**len(factor(d))
    return out

def candidates(n):
    out=set()
    for t in square_scales(n):
        for tag,u,v in primitive(n//(t*t)):
            if t>=2 or tag not in ('Theta','Double','Beta','W'):
                out.add((tag,u,v,t))
    assert len(out)<=5*tau(n)
    return sorted(out)

def geometry(row):
    """Return primitive tile and target side triples, in matching length units."""
    name,u,v,t = row
    if name in ("Theta","Double","W","Beta","Alpha","QP"):
        b,c = v*v-u*u,v*v
        Q,P = b+c,b+2*c
        tile = (u*u,b,u*v) if name=="Double" else (u*v,b,c)
        target = {
            "Theta": (b*v,b*v,b*u),
            "Double": (b*u,b*u,b*v),
            "W": (v**3,u*Q,v*b),
            "Beta": (v**3,v**3,u*P),
            "Alpha": (b*c,b*c,b*Q),
            "QP": (c*c,c*Q,b*P),
        }[name]
    else:
        a,b = u,v
        c = isqrt(a*a+b*b+(-1 if name=="E60" else 1)*a*b)
        p,q = a+2*b,2*a+b
        tile = (a,b,c)
        target = {
            "E60": (a*b,)*3,
            "E120": (a*b,)*3,
            "F1": (a*b,b*c,b*(a+b)),
            "I120": (b*c,b*c,b*p),
            "F2": (a*p,b*q,c*c),
            "F3": (c*c,c*p,3*b*(a+b)),
            "F4": (a*c,b*q,c*(a+b)),
        }[name]
    return tile, tuple(t*x for x in target)

def heron(sides):
    p = sum(sides)
    result = p * prod(p-2*x for x in sides)
    assert result>0
    return result

def direct(H):
    # Independent forward pass by v-u and the conic rows, without modular roots.
    out=defaultdict(set)
    for i in range(1,isqrt(H)+1):
        for u in range(1,1+(H//i-i)//2):
            v=u+i
            if gcd(u,v)!=1: continue
            b=v*v-u*u
            Q,P=b+v*v,b+2*v*v
            for tag,x in [('W',Q),('Beta',P),('Theta',b),('Double',b),('Alpha',b*Q),('QP',Q*P)]:
                if x<=H and (tag!='Double' or v<2*u): out[x].add((tag,u,v))
    for a in range(1,H+1):
        for b in range(1,H//a+1):
            if gcd(a,b)!=1: continue
            if a<b and square(a*a-a*b+b*b): out[a*b].add(('E60',a,b))
            if not square(a*a+a*b+b*b): continue
            p,q=a+2*b,2*a+b
            for tag,x in [('E120',a*b),('F1',b*(a+b)),('I120',b*p),('F2',p*q),
                          ('F3',3*p*(a+b)),('F4',q*(a+b))]:
                if x<=H and (a<b or tag not in ('E120','F2')): out[x].add((tag,a,b))
    return out

def squarefree_family(X):
    # Pairwise coprimality of the factors follows from gcd(u,v)=1.
    V=isqrt(isqrt(X//2))
    sq=[p*p for p in range(2,isqrt(3*V*V)+1) if factor(p)=={p:1}]
    seen,dups={},[]
    for v in range(2,V+1,2):
        for u in range(1,v,2):
            Q,P=2*v*v-u*u,3*v*v-u*u
            N=Q*P
            if N>X or gcd(u,v)!=1: continue
            if any(N%a==0 for a in sq if a<=P): continue
            assert Q%4==3 and gcd(Q,P)==1
            if N in seen: dups.append((N,seen[N],(u,v)))
            seen[N]=(u,v)
    return len(seen),dups

def main():
    if not __debug__: raise RuntimeError("Run with assertions enabled")
    if len(argv)>1:
        for n in map(int,argv[1:]):
            if n<1: raise ValueError("positive integers required")
            if classical(n):
                print(n,'classical, no search needed')
                continue
            rows = candidates(n)
            print(n,len(rows),'arithmetic candidates before seam bounds')
            for row in rows: print(row,geometry(row))
        return
    H=10000
    ref=direct(H)
    for d in range(2,H+1):
        assert primitive(d)==ref[d], (d,primitive(d)^ref[d])
        for name,a,b in ref[d]:
            tile,outer=geometry((name,a,b,1))
            assert heron(outer)==d*d*heron(tile)
    print('All primitive records agree for 2 <= d <=',H)
    # Nonclassical positives transcribed from Bonfioli v7.0 RELEASE_NOTES.
    known={28,44,63,77,84,88,99,112,126,143,175,176,189,207,224,240,252,264,
           275,280,297,308,312,322,330,336,343,345,350,352,368,375,396}
    passed={n for n in range(1,401) if not classical(n) and candidates(n)}
    assert known<=passed
    print('Classical through 400',sum(classical(n) for n in range(1,401)))
    print('Nonclassical pass / reported yes / reported no',len(passed),len(known),len(passed-known))
    raw=candidates(2875)
    assert len(raw)==4 and all(k in ('Theta','Double') for k,u,v,t in raw)
    print('2875 before seam bounds',raw)
    live=[r for r in raw if r[3]*(r[2]**2-r[1]**2)>=r[1]*(r[2] if r[0]=='Theta' else r[1])]
    print('After seam bounds',live)
    for row in live: print(row,geometry(row))
    print('Theta base with z>=14',[(x,y,z) for z in range(14,5175//196+1)
          for y in range(46) for x in range(42) if 126*x+115*y+196*z==5175])
    print('Squarefree family through 10^12, distinct and collisions',squarefree_family(10**12))

if __name__=='__main__': main()
