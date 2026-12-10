"""10.3 BW: G(n)=p^ed_ou > 2 p^ou_ed do N přes uzavřené tvary (d, α=koef. f, řídké c). Přesná celá čísla + log-konvoluce."""
import sys, math, pickle, time, numpy as np
N=int(sys.argv[1]); T0=time.time()
pent=[]; k=1
while True:
    a=k*(3*k-1)//2
    if a>N: break
    pent.append((a,1 if k%2 else -1)); b=k*(3*k+1)//2
    if b<=N: pent.append((b,1 if k%2 else -1))
    k+=1
pent.sort()
def rec(src):           # x·(q;q)_∞ = src  ⇒  x(n) = src(n) + Σ s·x(n−g)
    x=[0]*(N+1)
    for n in range(N+1):
        s=src[n]
        for g,sg in pent:
            if g>n: break
            s+= x[n-g] if sg>0 else -x[n-g]
        x[n]=s
    return x
e=[0]*(N+1); e[0]=1                         # (q²;q²)_∞
for g,sg in pent:
    if 2*g<=N: e[2*g]=-sg
d=rec(e); print('d hotovo',time.time()-T0,flush=True)
S=[0]*(N+1); S[0]=1                         # 2Σ(−1)^n q^{n(3n+1)/2}/(1+q^n)
n=1
while True:
    E1=n*(3*n+1)//2; E2=n*(3*n-1)//2          # n>0 a −n
    if E2>N: break
    sg=-2 if n%2 else 2
    i=0
    while E1+n*i<=N: S[E1+n*i]+=sg*(-1)**i; i+=1
    i=1
    while E2+n*i<=N: S[E2+n*i]+=sg*(-1)**(i-1); i+=1
    n+=1
al=rec(S); print('alfa hotovo',time.time()-T0,flush=True)
f3=pickle.load(open('f_3000.pkl','rb')); M=min(N,3000); assert al[:M+1]==f3[:M+1], 'alfa nesouhlasí s přímým f'
bad_sign=[k for k in range(1,N+1) if not ((-1)**(k-1)*al[k]>0)]; print('znaménko α(k)=(−1)^{k−1}: výjimky',bad_sign[:10])
c={0:1}; c[1]=c.get(1,0)-2; k=1
while True:
    a=k*(3*k-1)//2; b=k*(3*k+1)//2
    if a>N: break
    c[a]=c.get(a,0)-(-1)**a
    if b<=N: c[b]=c.get(b,0)+(-1)**b
    k+=1
cl=sorted(c.items())
Ld=np.array([math.log(x) for x in d]); La=np.array([math.log(abs(x)) if x else -np.inf for x in al])
mn=(9e9,0); out=[]
for n in range(1,N+1):
    Q2=sum(cj*d[n-j] for j,cj in cl if j<=n) + (d[n//2] if n%2==0 else 0)     # 2Q(n)
    lp2=math.log(Q2 + 2*d[n-1])                                                # log 2p^ou_ed = log(2Q+2d(n−1))
    J=(n+1)//2
    v=Ld[:J]+La[n::-2][:J]; m=v.max(); lsum=m+math.log(np.exp(v-m).sum())
    extra=d[n]+(d[n//2] if n%2==0 else 0)
    lG=math.log(0.5)+np.logaddexp(lsum, math.log(extra))
    r=math.exp(lG-lp2)
    if n==23 or n>=25:
        if r<mn[0]: mn=(r,n)
    if n%10000==0 or n in (23,25,100,1000): out.append((n,r)); print(n,'G/2p =',round(r,6),flush=True)
print('min G/(2p) přes n=23, n≥25 do',N,':',mn, ' čas',time.time()-T0)
pickle.dump({'d':d,'al':al},open(f'd_al_{N}.pkl','wb'))
