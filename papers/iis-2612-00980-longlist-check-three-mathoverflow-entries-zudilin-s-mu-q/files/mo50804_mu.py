# solve p(q) from F(p(q^5)) = G(p(q)),  F(p)=p(4+p)^5/(1+4p)^5, G(p)=p^5(4+p)/(1+4p), p=4q+...
from fractions import Fraction as Fr
import sys
N=int(sys.argv[1]) if len(sys.argv)>1 else 60
def mul(a,b,n):
    r=[0]*n
    for i,x in enumerate(a):
        if x==0: continue
        for j in range(n-i):
            if b[j]: r[i+j]+=x*b[j]
    return r
def inv(a,n):  # a[0]!=0
    r=[0]*n; r[0]=Fr(1,1)/a[0]
    for k in range(1,n):
        s=sum(a[i]*r[k-i] for i in range(1,min(k,len(a)-1)+1))
        r[k]=-s/a[0]
    return r
def pw(a,e,n):
    r=[1]+[0]*(n-1)
    for _ in range(e): r=mul(r,a,n)
    return r
def F(s,n):  # s power series with s[0]=0
    one=[1]+[0]*(n-1)
    a=[x+ (4 if i==0 else 0) for i,x in enumerate(s)]
    b=[ (1 if i==0 else 0)+4*x for i,x in enumerate(s)]
    return mul(mul(s,pw(a,5,n),n),inv(pw(b,5,n),n),n)
def G(s,n):
    a=[x+(4 if i==0 else 0) for i,x in enumerate(s)]
    b=[(1 if i==0 else 0)+4*x for i,x in enumerate(s)]
    return mul(mul(pw(s,5,n),a,n),inv(b,n),n)
M=N+6
p=[Fr(0)]*M; p[1]=Fr(4)
# unknown p[k] for k>=2: determine from coefficient q^{k+4}
for k in range(2,N):
    # try p[k]=0, compute residual at q^{k+4}; linear in p[k] with slope 5*4^4*4*... compute numerically via two evaluations
    n=k+5
    def resid(v):
        pp=p[:]; pp[k]=Fr(v)
        p5=[0]*n
        for i,x in enumerate(pp):
            if 5*i<n: p5[5*i]=x
        return (G(pp[:n],n)[k+4]-F(p5,n)[k+4])
    r0=resid(0); r1=resid(1)
    p[k]=-r0/(r1-r0)
pp=p[:N]
mu=F(pp,N)
print('p ',[int(x) if x.denominator==1 else x for x in pp[:15]])
print('mu',[int(x) if x.denominator==1 else x for x in mu[:15]])
import pickle; pickle.dump((pp,mu),open(f'mu_{N}.pkl','wb'))
