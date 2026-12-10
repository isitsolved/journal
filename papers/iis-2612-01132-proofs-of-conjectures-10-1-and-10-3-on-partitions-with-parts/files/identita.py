# q^eu_od(BW) GF =? ½(−q;q²)_∞/(1+q) − 1 + (2 − σ(−q))/(2(1+q)(q²;q²)_∞),  σ(q)=Σ q^{n(n+1)/2}/(−q;q)_n (ADH)
import pickle
N=1500
def mul(a,b):
    c=[0]*(N+1)
    for i,x in enumerate(a):
        if x:
            for j in range(N+1-i):
                if b[j]: c[i+j]+=x*b[j]
    return c
def div_lin(a,k,s):   # a/(1+s q^k)
    a=a[:]
    for i in range(k,N+1): a[i]-=s*a[i-k]
    return a
sig=[0]*(N+1); inv=[1]+[0]*N; n=0
while n*(n+1)//2<=N:
    e=n*(n+1)//2
    for i in range(N+1-e): sig[i+e]+=inv[i]
    n+=1; inv=div_lin(inv,n,1)
sm=[sig[i]*(-1)**i for i in range(N+1)]          # σ(−q)
A=[1]+[0]*N                                      # (−q;q²)_∞
for j in range(1,N+1,2):
    for s in range(N,j-1,-1): A[s]+=A[s-j]
B=[-x for x in sm]; B[0]+=2                      # 2−σ(−q)
P2=[1]+[0]*N                                     # 1/(q²;q²)
for j in range(2,N+1,2):
    for s in range(j,N+1): P2[s]+=P2[s-j]
BP=mul(B,P2); R=[A[i]+BP[i] for i in range(N+1)]; assert all(x%2==0 for x in R); R=[x//2 for x in R]
R=div_lin(R,1,1); R[0]-=1
F=pickle.load(open('/root/projekty/work/detektor/radar/parity/counts_3000.pkl','rb')); E=F[('od','eu',1)][0]
bad=[i for i in range(N+1) if R[i]!=E[i]]
print('identita q^eu_od(BW) přes σ do',N,': chyb',len(bad),bad[:8])
print('σ koef.:',sig[:20])
