"""Direct verification with python-flint 0.9.0, for the ZMD Math Lab Bessel note.

Run python direct_bessel.py 50 to expand H_m(m+u,2+v) over the integers
and count all nonzero monomials after checking their signs.
The final column measures wall time only.
"""
from flint import fmpz_mpoly_ctx
from math import prod, factorial
from time import perf_counter
from sys import argv
u,v = fmpz_mpoly_ctx.get(('u','v')).gens()
one=u**0
def direct(m):
    a,k=m+u,2+v
    da=[one]
    ea=[one]
    rf=[one]
    # Construct D_n, E_n and the rising factorial of a directly.
    for n in range(1,m+2):
        da.append(factorial(n)*prod((a+i-1)**(n//i) for i in range(1,n+1)))
        rf.append(rf[-1]*(a+n-1))
        ea.append(sum((-1)**(i+1)*(da[n]//(factorial(i)*rf[i]*da[n-i]))*ea[n-i] for i in range(1,n+1)))

    # Return the polynomial numerator P_n(x).
    def rnum(n,x):
        w=one
        res=0
        for i in range(n,-1,-1):
            res+=w*((-1)**i*(da[n]//(factorial(i)*da[n-i]))*ea[n-i])
            w*=a+x+i-1
        return res
    dm=da[m]//da[m-1]
    dn=da[m+1]//da[m]
    l=(2*a+2*k-3)*(2*a+k-1)*(k+2*m)*dn
    r=(2*a+2*k-1)*(2*a+k-2)*(k+2*m+1)*dm
    h=l*rnum(m,k)**2-r*rnum(m-1,k+1)*rnum(m+1,k-1)
    if min(h.coeffs()) <= 0 or h(0,0) <= 0:
        raise ArithmeticError(f"Sign test failed at m={m}")
    return len(h.coeffs())
total=0
limit=int(argv[1]) if len(argv)>1 else 50
if limit < 1:
    raise ValueError("The upper bound must be positive")
print("m positive cumulative seconds")
start=perf_counter()
for m in range(1,limit+1):
    cnt=direct(m)
    total+=cnt
    print(m,cnt,total,round(perf_counter()-start,3),flush=True)
