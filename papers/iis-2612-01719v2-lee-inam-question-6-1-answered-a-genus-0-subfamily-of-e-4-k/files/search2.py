# Points x = 1/l(k), l linear, where two of the four linear forms l, a+l, b+l, c+l are proportional.
# Then f(x) = D(k) * square with D a product of two linear forms. Look for two points with the same D.
from fractions import Fraction as F
from collections import defaultdict
import sys, flint
a=(F(3),F(9)); b=(F(5),F(25)); c=(F(16),F(64))   # (const, k-coeff)
def add(u,v): return (u[0]+v[0],u[1]+v[1])
def sc(s,u): return (s*u[0],s*u[1])
def sqclass(q):
    q=F(q)
    if q==0: return 0
    s=1 if q>0 else -1
    n=abs(q.numerator*q.denominator)
    r=1
    for p,e in flint.fmpz(n).factor():
        if e%2: r*=int(p)
    return s*r
def lin_key(u):
    # linear form u0+u1 k -> (root, leading coefficient); root None means constant (root at infinity)
    if u[1]==0: return (None,u[0])
    return (-u[0]/u[1],u[1])
B=int(sys.argv[1])
mus=set()
for p in range(-B,B+1):
    for q in range(1,B+1):
        mus.add(F(p,q))
res=defaultdict(list)
named={'a':a,'b':b,'c':c}
forms=['l','a','b','c']
for mu in mus:
    # choose l; record x and the 4 forms
    cands=[]
    for nm in 'abc':
        if mu in (0,-1): continue
        cands.append(('l~'+nm,sc(mu,named[nm])))
    for (n1,n2) in [('a','b'),('a','c'),('b','c')]:
        lam=mu
        if lam in (0,1): continue
        u,v=named[n1],named[n2]
        l=sc(1/(1-lam),add(sc(lam,v),sc(-1,u)))
        cands.append(('%s+l~%s+l'%(n1,n2),l))
    for br,l in cands:
        fs=[l,add(a,l),add(b,l),add(c,l)]
        if any(f==(0,0) for f in fs): continue
        # product of 4 linear forms; group by root
        const=F(1); roots=defaultdict(int)
        for f in fs:
            r,lc=lin_key(f)
            const*=lc
            roots[r]+=1
        odd=tuple(sorted([r for r,e in roots.items() if e%2],key=lambda z:(z is None, z if z is not None else 0)))
        # degree of D: count finite odd roots; root at infinity accounted by parity of total degree
        key=(odd,sqclass(const))
        res[key].append((br,mu,l))
out=[]
for key,v in res.items():
    ls=set(x[2] for x in v)
    if len(ls)>=2 and len(key[0])>=1:
        out.append((key,v))
for key,v in sorted(out,key=lambda z:len(z[0][0])):
    print(key,[ (br,str(mu),(str(l[0]),str(l[1]))) for br,mu,l in v])
