"""10.1(A) lichá n: q^ou_ed(A)(n) = ½Σ e_j d(n−j) vs q^eu_od(BW)(n) přes σ-identitu; přesná celá čísla, O(N^1.5)."""
import sys, time, pickle
N=int(sys.argv[1]); T0=time.time()
def pent(N):
    L=[];k=1
    while True:
        a=k*(3*k-1)//2
        if a>N: break
        L.append((a,1 if k%2 else -1)); b=k*(3*k+1)//2
        if b<=N: L.append((b,1 if k%2 else -1))
        k+=1
    return sorted(L)
PT=pent(N)
def mul_eta(x,a,power=1):        # x *= (q^a;q^a)_∞^power (power>0), sparse
    for _ in range(power):
        y=x[:]
        for g,sg in PT:
            sh=a*g
            if sh>N: break
            c=-sg                  # (q;q)_∞ = 1 + Σ (−1)^k(...): koef. u g je −sg? ověř: (q;q)=1−q−q²+q⁵+q⁷…, k=1: sg=+1 ⇒ −1
            for i in range(sh,N+1): y[i]+=c*x[i-sh]
        x=y
    return x
def div_eta(x,a):                # x /= (q^a;q^a)_∞ : y = x + Σ sg·y(i−a g)
    y=[0]*(N+1)
    for i in range(N+1):
        s=x[i]
        for g,sg in PT:
            sh=a*g
            if sh>i: break
            s+= y[i-sh] if sg>0 else -y[i-sh]
        y[i]=s
    return y
one=[1]+[0]*N
# d(n): (−q;q) = (q²;q²)/(q;q)
d=div_eta(mul_eta(one,2),1); print('d',time.time()-T0,flush=True)
# G = (−q;q²)(q²;q²) = (q²;q²)³/((q;q)(q⁴;q⁴))
G=div_eta(div_eta(mul_eta(one,2,3),1),4); print('G',time.time()-T0,flush=True)
# σ přes Heckeho tvar
sig=[0]*(N+1); n=0
while n*(n+1)//2<=N:
    for j in range(-n,n+1):
        e=n*(3*n+1)//2-j*j; sg=(-1)**(n+j)
        if e<=N: sig[e]+=sg
        if e+2*n+1<=N: sig[e+2*n+1]-=sg
    n+=1
# R = ½G − (1+q)(q²;q²) + (2−σ(−q))/2 ; počítáme 2R celočíselně
E2=mul_eta(one,2)
R2=[G[i] - 2*(E2[i]+(E2[i-1] if i else 0)) - (-1)**i*sig[i] for i in range(N+1)]; R2[0]+=2
# 2F = 2R/(q²;q²), F = E(1+q)
F2=div_eta(R2,2); print('F',time.time()-T0,flush=True)
E=[0]*(N+1)
for i in range(N+1):
    v=F2[i]-(2*E[i-1] if i else 0)
    assert v%2==0; E[i]=v//2
E[0]=0
# e_j: −1 − T(−q)
e={0:-1}; k=1
while True:
    a=k*(3*k-1)//2; b=k*(3*k+1)//2
    if a>N: break
    e[a]=e.get(a,0)-(-1)**a
    if b<=N: e[b]=e.get(b,0)+(-1)**b
    k+=1
el=sorted(e.items())
C=pickle.load(open('/root/projekty/work/detektor/radar/parity/counts_30000.pkl','rb'))
Eref=C[('od','eu',1)][0]; Oref=C[('ed','ou',1)][1]
M=min(N,30000)
assert all(E[i]==Eref[i] for i in range(1,M+1,2)), 'q^eu_od nesouhlasí'
mn=(9e9,0); bad=[]
for n in range(17,N+1,2):
    s=sum(c*d[n-j] for j,c in el if j<=n); assert s%2==0; O=s//2
    if n<=M: assert O==Oref[n], ('q^ou_ed(A)',n)
    if not O>E[n]: bad.append(n)
    r=O/E[n]
    if r<mn[0]: mn=(r,n)
    if n%20000==1: print(n,'q^ou_ed(A)/q^eu_od =',round(r,5),flush=True)
print('lichá 17..',N,': selhání',bad[:10],' min poměr',mn,' čas',time.time()-T0)
