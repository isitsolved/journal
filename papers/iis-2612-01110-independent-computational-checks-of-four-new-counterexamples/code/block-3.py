from itertools import combinations
from fractions import Fraction
import sympy as sp
# Roller coaster witness
p=(8,14,3,15,6,10,2,17,7,12,1,16,5,11,4,13,9)
def runs(s):
    # number of maximal increasing runs + maximal decreasing runs (runs of length>=2 in the up/down sequence)
    d=[1 if s[i+1]>s[i] else -1 for i in range(len(s)-1)]
    # number of maximal monotone runs = number of sign blocks; inc runs + dec runs
    b=1
    for i in range(1,len(d)):
        if d[i]!=d[i-1]: b+=1
    return b
n=len(p); t=0
for m in range(3,n+1):
    for c in combinations(range(n),m):
        t+=runs([p[i] for i in c])
print('perm ok',sorted(p)==list(range(1,18)),'t=',t,'p4+p14=',p[3]+p[13])
# base-r simplex: Delta_(1,q), q=(r-1, r(r-1), ..., r^{d-1}(r-1))
r,d=14,5
q=[(r-1)*r**i for i in range(d)]; N=1+sum(q)
from collections import Counter
h=Counter()
for b in range(N):
    h[b-sum((qi*b)//N for qi in q)]+=1
T=sp.symbols('t')
L=sum(c*sp.binomial(T+d-k,d) for k,c in h.items())
L=sp.expand(sp.expand_func(L))
print('h*',sorted(h.items()))
print('Ehrhart',sp.Poly(L,T).all_coeffs()[::-1])
