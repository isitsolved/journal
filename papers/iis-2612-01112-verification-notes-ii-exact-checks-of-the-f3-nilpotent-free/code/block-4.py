# Exact check: E_T(m) (lattice-point count of m*P_T via the arbor recursion) equals the claimed
# degree-243 product formula at m = 0..243 (244 points), which forces polynomial identity.
import flint, time, sys
from fractions import Fraction
def lift(dist,m):
    n=len(dist); tail=[0]*(n+1)
    for s in range(n-1,-1,-1): tail[s]=tail[s+1]+dist[s]
    return [tail[max(0,d-m)] for d in range(n+m)]
def coeffs(P,n):
    c=[int(x) for x in P.coeffs()]; return c+[0]*(n-len(c))
def E(m):
    L=flint.fmpz_poly([1]*(m+1))
    s180=lift(coeffs(L**180,180*m+1),m); s5=lift(coeffs(L**5,5*m+1),m)
    D=flint.fmpz_poly(s180)*flint.fmpz_poly(s5)**10
    d=coeffs(D,len(s180)+10*(len(s5)-1))
    b=lift(d,m); a=lift(b,m); return sum(a)
def f(m): return 24+5852*m+400056*m**2+8533751*m**3+44368122*m**4+67184474*m**5
def formula(m):
    v=Fraction((m+1)**230*(7*m+2)**8*f(m),6144); assert v.denominator==1; return v.numerator
t=time.time(); bad=[]
for m in range(0,244):
    if E(m)!=formula(m): bad.append(m)
    if m%20==0: print(m,round(time.time()-t),flush=True)
print('mismatches:',bad,' all 244 agree:',not bad, flush=True)
