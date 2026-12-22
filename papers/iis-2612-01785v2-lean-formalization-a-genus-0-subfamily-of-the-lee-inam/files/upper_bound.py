"""
Upper bound for rank E_{4,k}(Q(m)) on families A and B:
find m0 in Q such that (1) the specialization is nonsingular, (2) the Gusic-Tadic
criterion holds (every nonconstant square-free divisor h in Z[m] of (E_i-E_j)(E_i-E_l)
has h(m0) not a square in Q, checked for both signs of h), and (3) the 2-Selmer rank s of
the specialized curve (computed exactly by complete 2-descent, selmer2.py) equals 4.
Then rank E(Q(m)) <= rank E_{m0}(Q) <= s = 4.
"""
import sys, itertools
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import sympy as sp
from fractions import Fraction as F
from selmer2 import selmer_rank

m=sp.symbols('m')
def integral_model(kexpr, den):
    a=9*kexpr+3; b=25*kexpr+5; c=64*kexpr+16
    E=[sp.factor(sp.cancel(v*den**2)) for v in (-b*c,-a*c,-a*b)]
    for v in E:
        assert sp.fraction(sp.together(v))[1]==1   # E_i lie in Z[m]
    return [sp.expand(v) for v in E]

def is_rat_square(q):
    q=F(q)
    if q<0: return False
    from math import isqrt
    n,d=q.numerator,q.denominator
    return isqrt(n)**2==n and isqrt(d)**2==d

def gt_divisors(E):
    """all nonconstant square-free divisors (both signs) of (E_i-E_j)(E_i-E_l), i=1,2,3."""
    out=[]
    for i in range(3):
        j,l=[x for x in range(3) if x!=i]
        prod=sp.expand((E[i]-E[j])*(E[i]-E[l]))
        cont,facs=sp.Poly(prod,m).factor_list()
        cont=sp.Integer(cont)
        primes=list(sp.factorint(abs(cont)).keys())
        polys=[f.as_expr() for f,e in facs]
        for r in range(1,len(polys)+1):
            for sub in itertools.combinations(polys,r):
                base=sp.Mul(*sub)
                for rc in range(len(primes)+1):
                    for ps in itertools.combinations(primes,rc):
                        d=sp.Mul(*ps)
                        out.append((i, d*base)); out.append((i,-d*base))
    return out

def gt_ok(divs, m0):
    for i,h in divs:
        v=F(str(h.subs(m,sp.Rational(m0.numerator,m0.denominator))))
        if v!=0 and is_rat_square(v): return False
        if v==0: return False
    return True

def specialize(E, m0):
    vals=[F(str(sp.Rational(1)*v.subs(m,sp.Rational(m0.numerator,m0.denominator)))) for v in E]
    L=1
    for v in vals: L=L*v.denominator//__import__('math').gcd(L,v.denominator)
    return [int(v*L*L) for v in vals]

def run(name, kexpr, den, cands, want=4, maxfound=3):
    E=integral_model(kexpr,den)
    print('family',name,' E_i =',[sp.factor(v) for v in E])
    for i in range(3):
        j,l=[x for x in range(3) if x!=i]
        print('  (E%d-E%d)(E%d-E%d) ='%(i+1,j+1,i+1,l+1), sp.factor((E[i]-E[j])*(E[i]-E[l])))
    divs=gt_divisors(E)
    print('  number of signed square-free divisors to test:',len(divs))
    found=[]
    for m0 in cands:
        ev=specialize(E,m0)
        if len(set(ev))<3: continue
        if not gt_ok(divs,m0): continue
        s,S=selmer_rank(ev)
        print('  m0=%s: injective by GT; e=%s; 2-Selmer rank s=%d'%(m0,ev,s))
        if s==want:
            found.append(m0)
            if len(found)>=maxfound: break
    return found

if __name__=='__main__':
    cands=sorted({F(p,q) for q in range(1,13) for p in range(0,40) if __import__('math').gcd(p,q)==1},key=lambda z:(z.numerator+z.denominator))
    kA=-(m**2+21)/(m**2+119)
    kB=(63-5*m**2)/(19*m**2-259)
    fA=run('A',kA,m**2+119,cands)
    print('A: m0 with injective specialization and s=4:',fA)
    fB=run('B',kB,19*m**2-259,cands)
    print('B: m0 with injective specialization and s=4:',fB)
    assert fA and fB
    print('UPPER BOUND CHECK PASSED: rank E(Q(m)) <= 4 for families A and B')
