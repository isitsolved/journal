"""Rigorous amplitude enclosure for iis:2612.01462. Standard Python 3.11+."""
from decimal import Decimal as D, getcontext, ROUND_FLOOR, ROUND_CEILING
from math import comb
from fractions import Fraction as F
ctx=getcontext()
ctx.prec=90
ctx.Emax=10000000
ctx.Emin=-10000000
dn=ctx.copy();dn.rounding=ROUND_FLOOR
up=ctx.copy();up.rounding=ROUND_CEILING
class I:
 def __init__(self,l,r=None):
    if isinstance(l,I):self.l,self.r=l.l,l.r
    else:self.l=D(l);self.r=self.l if r is None else D(r)
    assert self.l<=self.r
 def __neg__(s):return I(s.r.copy_negate(),s.l.copy_negate())
 def __add__(s,x):
    x=I(x);return I(dn.add(s.l,x.l),up.add(s.r,x.r))
 __radd__=__add__
 def __sub__(s,x):return s+-I(x)
 def __rsub__(s,x):return -s+x
 def __mul__(s,x):
    x=I(x)
    if s.l>=0 and x.l>=0:return I(dn.multiply(s.l,x.l),up.multiply(s.r,x.r))
    t=((s.l,x.l),(s.l,x.r),(s.r,x.l),(s.r,x.r))
    return I(min(dn.multiply(*v) for v in t),max(up.multiply(*v) for v in t))
 __rmul__=__mul__
 def inv(s):
    assert s.l>0 or s.r<0
    return I(dn.divide(D(1),s.r),up.divide(D(1),s.l))
 def __truediv__(s,x):return s*I(x).inv()
 def __rtruediv__(s,x):return s.inv()*x
 def __pow__(s,k):
    assert isinstance(k,int)
    if k==0:return I(1)
    if k<0:return s.inv()**(-k)
    return (s*s)**(k//2)*(s if k%2 else 1)
 def ln(s):return I(s.l.ln().next_minus(),s.r.ln().next_plus())
 def sqrt(s):return I(s.l.sqrt().next_minus(),s.r.sqrt().next_plus())
 def exp(s):return I(s.l.exp().next_minus(),s.r.exp().next_plus())
 def mag(s):return max(s.l.copy_abs(),s.r.copy_abs())
 def __repr__(s):return f'[{s.l}, {s.r}]'
def atan_inv(n):
 a=sum((F((-1)**i,(2*i+1)*n**(2*i+1)) for i in range(80)),F(0))
 b=a+F(1,161*n**161)
 return I((I(a.numerator)/a.denominator).l,(I(b.numerator)/b.denominator).r)
pi=16*atan_inv(5)-4*atan_inv(239)
q=I(2).sqrt();c=1-1/q;a=q-1;gamma=1-q/4;alpha=c.sqrt()
delta=a*(1-c).sqrt();j0=q/3
L0=6*delta*j0/(a*pi.sqrt())
corr=(-c/2-I(1)/2+(-(q+6)/4*(1-2*c/(2+q)).ln()+(9-5*q)/4*(1-2*c).ln()
      +(-3+4*q)/4*(1-c).ln()+(1-q)/4*(1/(1-c)-1))/c)
L1=L0*corr.exp()
N=19
# Coefficients of z^d U_k(z) (1+k z^2)^(-j/2) for the residual
def basis(k,j):
 log=[I(0)]*N
 for l in range(1,N//2+1):
    if 2*l<N:
        log[2*l]=I((-1)**(l+1)*k**(l+1))/(2*l*(l+1))-(gamma+I(j)/2)*((-1)**(l+1)*k**l)/l
    # (1+x)^(1/2), coefficient (-1)^(l-1) choose(2l,l)/((2l-1)4^l)
    log[2*l-1]=-I((-1)**(l-1)*comb(2*l,l)*k**l)/((2*l-1)*4**l)/alpha
 u=[I(1)]
 for i in range(1,N):
    u.append(sum(l*log[l]*u[i-l] for l in range(1,i+1))/i)
 return u
def column(j):
 u=[[I(0)]*j+basis(k,j) for k in range(1,5)]
 v=[I(0)]*N;v[j]=I(-1)
 for k,d,w in [(1,1,4*alpha),(1,3,2*alpha),(2,0,4*c),(3,1,-4*c*alpha),(4,0,-2*c*c)]:
    for m in range(d,N):v[m]+=w*u[k-1][m-d]
 return v
R=column(0);t=[I(1)]
for j in range(1,N-2):
 b=column(j)
 assert all(x.l<=0<=x.r for x in b[:j+2])
 t.append(-R[j+2]/b[j+2])
 R=[x+y*t[-1] for x,y in zip(R,b)]
assert all(x.l<=0<=x.r and x.mag()<D('1e-44') for x in R)
# Bounds for the exact triangular coefficients. Initial residual
# cancellations follow from the three analytic identities in Lemma 6.
assert sum(I(x.mag())*I('0.14')**j for j,x in enumerate(t)).r < 2
assert sum(I(x.mag())*I('0.004')**j for j,x in enumerate(t) if j).r < D('0.01')
def trial(k):
 x=I(k);z=1/x.sqrt()
 p=(x/2*((c*x).ln()-1)-(x/c).sqrt()-gamma*x.ln()).exp()
 return p*sum(d*z**j for j,d in enumerate(t))
def enclose(m=100000):
 assert m>=100000
 # The formal coefficients determined by the triangular system are exact.
 # Cauchy residual after cancellation through z^18, on |z|=1/8.
 budget=I(10000)*8**N*(1+I(2)*m/(N-2))/(I(m).sqrt()**N)
 assert budget.r<D('0.001')
 def init(i):
    b,d,e=map(trial,range(i,i+3));return (b,i*b-d-e,i*b-2*d-e)
 x=init(m);y=init(m+1)
 for r in range(m-1,0,-1):
    V=x[0]+y[0];U=y[1]+x[2]
    W=2*U/r
    x,y=((2*V+W)/r,V+W,y[0]+W),x
 approx=2*L1*(y[1]+x[2])
 return approx*I(budget.r.copy_negate(),budget.r).exp()
if __name__=='__main__':
 if not __debug__:raise SystemExit('enable assertions')
 k=enclose()
 assert D("0.04495208768470562483673") < k.l < k.r < D("0.04495208768470562483675")
 print("K",k)

