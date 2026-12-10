# Kontroly pro důkaz domněnky 10.3 (konvence A, sudá n)
import pickle, math
from mpmath import mp, mpf, exp, sqrt, pi, log
F=pickle.load(open('../counts_30000.pkl','rb'))
X=F[('od','eu',1)][1]
N=200
# 1) GF: X(q)=sum_{r>=1} q^{2r+1} prod_{i=1}^{r-1}(1+q^{2i+1}) prod_{i>=r+1} 1/(1-q^{2i})
def mul(a,b):
    c=[0]*(N+1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b[:N+1-i]): c[i+j]+=x*y
    return c
G=[0]*(N+1)
for r in range(1,N//2+1):
    t=[0]*(N+1)
    if 2*r+1>N: break
    t[2*r+1]=1
    for i in range(1,r):
        f=[0]*(N+1); f[0]=1
        if 2*i+1<=N: f[2*i+1]=1
        t=mul(t,f)
    for i in range(r+1,N//2+1):
        for s in range(2*i,N+1): t[s]+=t[s-2*i]
    G=[a+b for a,b in zip(G,t)]
assert all(G[n]==X[n] for n in range(1,N+1)), 'GF mismatch'
print('1) GF souhlasí s DP do n=',N)
# 2) monotonie X(2m) v m do 15000
assert all(X[2*m+2]>=X[2*m] for m in range(1,14999)); print('2) X(2m) neklesající do m=15000')
# 3) p(m) a Lehmerův dolní odhad
M=15000; p=[1]+[0]*M
for j in range(1,M+1):
    for s in range(j,M+1): p[s]+=p[s-j]
mp.dps=50
bad=[m for m in range(1,M+1) if not mpf(p[m]) > sqrt(3)/(12*m)*(1-1/sqrt(m))*exp(pi*sqrt(mpf(2*m)/3))]
print('3) dolni odhad p(m) selhal pro m:',bad[:10],'(počet',len(bad),')')
# 4) H_even(q) přesně vs odhad 2t^2(1+7t); t=pi/sqrt(6m)
def Heven(t):
    q=exp(-t/2); x=q*q; s=mpf(0); prod_om=mpf(1); pp=mpf(1); pm=mpf(1)
    r=1
    while True:
        prod_om*= (1-x**r)
        if r>=2:
            y=q**(2*r-1); pp*=(1+y); pm*=(1-y)
        term=q**(2*r+1)*(pp-pm)/2*prod_om
        s+=term
        if r>5 and term< s*mpf(10)**-40: break
        r+=1
    return s
for m in (200,1000,15000,10**6):
    t=pi/sqrt(6*mpf(m)); h=Heven(t)
    print('4) m',m,'H_even',mp.nstr(h,8),'bound',mp.nstr(2*t*t*(1+7*t),8), 'ok', h<=2*t*t*(1+7*t))
# 5) celý odhad vs skutečnost
def P(t):
    s=mpf(0); k=1
    while True:
        z=exp(-k*t); s+= -log(1-z)
        if z<mpf(10)**-45: break
        k+=1
    return exp(s)
for m in (200,500,1000,5000,15000):
    t=pi/sqrt(6*mpf(m))
    ub=(1-exp(-t))*exp(m*t)*P(t)*Heven(t)
    an=mpf(52.87)*(1+7*t)*mpf(1.0001)/(1-1/sqrt(m))*m**mpf(-0.75)
    print('5) m',m,'X',mp.nstr(mpf(X[2*m]),6),'UB',mp.nstr(ub,6),'UB>=X',ub>=X[2*m],' 4X/p',mp.nstr(4*mpf(X[2*m])/p[m],4),' 4UB/p',mp.nstr(4*ub/p[m],4),' analyt',mp.nstr(an,4))
