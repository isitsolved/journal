# Independent check of iis:2611.00056 (Lewis-Won Conj 3.17, arXiv:2609.03081v1).
# F_n(m) = sum_{k=1}^m (S(m,k) k^(n-2m) k!)^2, feasible 0<=m, 2m<=n (equal-block case, Prop 3.16).
# m_*: unique positive root of n = ln(x+1)/ln(1+1/x) + 2x. Conjecture: argmax in open (m_*, m_*+2).
import sys
from functools import lru_cache
from math import factorial
from mpmath import mp, mpf, log, findroot
mp.dps = 50
@lru_cache(None)
def S(m,k):
    if m==k: return 1
    if k==0 or k>m: return 0
    return k*S(m-1,k)+S(m-1,k-1)
def F(n,m): return sum((S(m,k)*k**(n-2*m)*factorial(k))**2 for k in range(1,m+1))
def g(x): return log(x+1)/log(1+1/x)+2*x
def mstar(n):
    lo,hi=mpf('1e-30'),mpf(n)
    for _ in range(300):
        mid=(lo+hi)/2
        if g(mid)<n: lo=mid
        else: hi=mid
    return (lo+hi)/2
sys.setrecursionlimit(100000)
N=int(sys.argv[1]); fails=[]; margins=[]
for n in range(1,N+1):
    vals=[F(n,m) for m in range(0,n//2+1)]
    best=max(vals); arg=[m for m,v in enumerate(vals) if v==best]
    ms=mstar(n)
    ok=all(ms<m<ms+2 for m in arg)
    if not ok or n<=8: print(n, 'argmax',arg,'max',best if best<10**12 else '~', 'm_*=%.6f'%float(ms), 'OK' if ok else 'FAIL', flush=True)
    if not ok: fails.append(n)
    if n>=4: margins.append((min(arg)-ms, ms+2-max(arg), n))
    if n%50==0: print('..',n,'argmax',arg,'m_*=%.4f'%float(ms),flush=True)
print('fails:',fails)
# exact endpoint at n=3: g(1) = ln2/ln2 + 2 = 3 exactly, so m_*(3)=1; argmax 1 is NOT > m_* (float bisection hides this).
assert F(3,0)==0 and F(3,1)==1 and g(mpf(1))==3
a=min(margins); b=min(margins,key=lambda t:t[1])
print('min(argmax-m_*) n=4..N: %.4f at n=%d; min(m_*+2-argmax): %.4f at n=%d'%(float(a[0]),a[2],float(b[1]),b[2]))
