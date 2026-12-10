# koeficienty H(-q) = A(-q)·(-q;-q)_∞ do N (celočíselně)
import sys, pickle
N=int(sys.argv[1])
def mul(a,b):
    c=[0]*(N+1)
    for i,x in enumerate(a):
        if x:
            for j in range(N+1-i):
                if b[j]: c[i+j]+=x*b[j]
    return c
# A(-q)= sum_n q^n / D_n, D_n=prod_{i<=n}(1+(-q)^i); počítej rekurzivně 1/D_n
inv=[1]+[0]*N; A=[0]*(N+1)
for n in range(N+1):
    for i in range(N+1-n): A[i+n]+=inv[i]
    k=n+1; c=(-1)**k   # inv /= (1 + c q^k)
    if k<=N:
        for s in range(k,N+1): inv[s]-=c*inv[s-k]
P=[1]+[0]*N   # (-q;-q)_∞ = prod (1-(-q)^j)
for j in range(1,N+1):
    c=(-1)**j
    for s in range(N,j-1,-1): P[s]-=c*P[s-j]
H=mul(A,P)
pickle.dump(H,open(f'H_{N}.pkl','wb'))
print(H[:80]); print('min',min(H),'sum/N',sum(H)/N)
