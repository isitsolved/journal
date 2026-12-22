"""
Independent cross-check with plain Fractions (no polynomial factoring):
at m0 = 1/4 (families A and B), the specialised points P,R,S1,S2 lie on E_{4,k0}, and the
complete 2-descent images of P,R,S1,S2,T1,T2 in (Q*/Q*^2)^2 are F2-independent (rank 6).
Since specialisation is a homomorphism, this re-proves rank E(Q(m)) >= 4.
Also bounds the torsion of the specialised curve by #E(F_p) for good odd primes p.
"""
from fractions import Fraction as F
from math import isqrt, gcd
import sys; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from selmer2 import factor_small

def issq(q):
    q=F(q); return q>=0 and isqrt(q.numerator)**2==q.numerator and isqrt(q.denominator)**2==q.denominator

def sqvec(q):
    q=F(q); s=set()
    if q<0: s.add(-1)
    for p,e in factor_small(q.numerator*q.denominator).items():
        if e%2: s.add(p)
    return s

def F2rank(vecs):
    atoms=sorted(set().union(*vecs)); idx={a:i for i,a in enumerate(atoms)}
    piv=[]
    for v in vecs:
        w=sum(1<<idx[a] for a in v)
        for p in piv: w=min(w,w^p)
        if w: piv.append(w)
    return len(piv)

def check(name,k0,xs):
    a,b,c=9*k0+3,25*k0+5,64*k0+16
    e1,e2,e3=-b*c,-a*c,-a*b
    assert len({e1,e2,e3})==3 and 0 not in (a,b,c)
    vecs=[]
    for nm,x in xs:
        fx=(a*x+1)*(b*x+1)*(c*x+1)
        assert issq(fx), (nm,'not on curve')
        X=a*b*c*x
        v=[]
        for i,(ei,ej,el) in enumerate(((e1,e2,e3),(e2,e1,e3))):
            d=X-ei if X!=ei else (ei-ej)*(ei-el)
            v+= [(i,p) for p in sqvec(d)]
        vecs.append(frozenset(v))
    for ei,ej,el in ((e1,e2,e3),(e2,e1,e3)):
        X=ei; v=[]
        for i,(fi,fj,fl) in enumerate(((e1,e2,e3),(e2,e1,e3))):
            d=X-fi if X!=fi else (fi-fj)*(fi-fl)
            v+=[(i,p) for p in sqvec(d)]
        vecs.append(frozenset(v))
    r=F2rank(vecs)
    print(name,'k0=',k0,'F2-rank of images of P,R,S1,S2,T1,T2 =',r)
    # torsion bound by point counts
    L=1
    for v in (e1,e2,e3): L=L*v.denominator//gcd(L,v.denominator)
    E=[int(v*L*L) for v in (e1,e2,e3)]
    disc=((E[0]-E[1])*(E[0]-E[2])*(E[1]-E[2]))**2
    g=0; used=[]
    for p in [3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113]:
        if disc%p==0: continue
        cnt=1
        for X in range(p):
            fx=(X-E[0])*(X-E[1])*(X-E[2])%p
            cnt+= 1 if fx==0 else (2 if pow(fx,(p-1)//2,p)==1 else 0)
        g=gcd(g,cnt); used.append((p,cnt))
    print('   gcd of #E(F_p) over good primes',[u[0] for u in used][:8],'... =',g)
    return r,g

m0=F(1,4)
kA=-(m0*m0+21)/(m0*m0+119); kB=(63-5*m0*m0)/(19*m0*m0-259)
xs=lambda k,which: [('P',F(0)),('R',F(3,40)/(3*k+1))]+(
   [('S1',-1/(2*(4*k+1))),('S2',-1/(10*(3*k+1)))] if which=='A' else
   [('S1',1/(2*(5*k+1))),('S2',1/(4*(3*k+1)))])
rA,gA=check('A',kA,xs(kA,'A'))
rB,gB=check('B',kB,xs(kB,'B'))
assert rA==6 and rB==6 and gA==4 and gB==4
print('OK')
