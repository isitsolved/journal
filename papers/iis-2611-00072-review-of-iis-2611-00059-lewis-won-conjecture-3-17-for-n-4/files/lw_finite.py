# Independent check of the finite endpoint comparisons, 2<=m<128, exact integers.
# Uses inclusion-exclusion for k!S(m,k) (different from the author's recurrence).
from math import comb
def surj(m,k): return sum((-1)**i*comb(k,i)*(k-i)**m for i in range(k+1))  # = k! S(m,k)
def F(n,m):
    N=n-2*m; assert N>=0
    return sum((surj(m,k)*k**N)**2 for k in range(1,m+1))
infeas=[];ok=0;fail=[]
for m in range(2,128):
    e=0
    while m**(e+1) <= m*(m-1)**(e+1): e+=1
    n=2*(m-1)+e
    if 2*(m+1)>n: infeas.append((m,n)); continue
    if F(n,m+1)<F(n,m): ok+=1
    else: fail.append((m,n))
print("infeasible:",infeas,"strict descents:",ok,"failures:",fail)
# Output: infeasible: [(2, 3), (3, 6)] strict descents: 124 failures: []
