# Exact search for maximizers of F_n(m)=sum_k (k! S(m,k) k^(n-2m))^2, 0<=2m<=n.
# Window membership m in (m_*, m_*+2) decided with integers only.
# usage: python3 lw_search.py NMAX MAXM FULL   (run: 3000 500 400)
import sys, math
def cmp_h(j,n):
    N=n-2*j
    if N<0: return 1
    a=(j+1)*j**N; b=(j+1)**N
    return (a>b)-(a<b)
def in_window(m,n):
    if m<1: return False
    if cmp_h(m,n)<=0: return False
    return m-2<=0 or cmp_h(m-2,n)<0
def mstar_f(n):
    lo,hi=1e-12,float(n)
    for _ in range(200):
        mid=(lo+hi)/2
        if 2*mid+math.log1p(mid)/math.log1p(1/mid)<n: lo=mid
        else: hi=mid
    return lo
MAXM=int(sys.argv[2]); fs=[[1]]
for m in range(1,MAXM+1):
    prev=fs[-1]; row=[0]*(m+1)
    for k in range(1,m+1):
        a = prev[k] if k<len(prev) else 0
        row[k]=k*(a+prev[k-1])
    fs.append(row)
def F(n,m):
    N=n-2*m
    return sum((fs[m][k]*k**N)**2 for k in range(1,m+1))
NMAX=int(sys.argv[1]); FULL=int(sys.argv[3]); bad=[]; ties=[]
for n in range(1,NMAX+1):
    if n<=FULL: cand=list(range(0,n//2+1))
    else:
        ms=mstar_f(n); cand=list(range(max(0,int(ms)-4),min(n//2,int(ms)+7)+1))
    v={m:F(n,m) for m in cand}; best=max(v.values()); arg=[m for m in cand if v[m]==best]
    if n>FULL: assert arg[0]>cand[0] and arg[-1]<cand[-1], n
    if len(arg)>1: ties.append((n,arg))
    if not all(in_window(m,n) for m in arg): bad.append((n,round(mstar_f(n),4),arg))
print("violations:",bad); print("ties:",ties)
# Output (3000 500 400): violations: [(1, 0.3767, [0]), (3, 1.0, [1])]  ties: []
