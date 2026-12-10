from mpmath import mp, mpf, pi, sqrt, exp, log, cos, quad, inf, mpc, fabs, arg
mp.dps=30
# (1) sup over arg s in [-pi/4,pi/4] of (1/|s|) * int_0^inf |g'''(x)| dx, g=e^{-s x^2}
def I3(phi):
    s=exp(mpc(0,phi))  # |s|=1 (scale-invariant)
    f=lambda x: abs((-8*s**3*x**3+12*s**2*x)*exp(-s*x*x))
    return quad(f,[0,0.5,1,1.5,2,3,5,inf])
vals=[(phi,I3(phi)) for phi in [pi/4*k/40 for k in range(0,41)]]
print('(1) max I3 na mřížce', mp.nstr(max(v for _,v in vals),8), ' při phi=0:',mp.nstr(vals[0][1],8))
# (2) Y3 rozsah
def chi0(nu):
    r=nu%24; return 1 if r in (1,5,7,11) else (-1 if r in (13,17,19,23) else 0)
from fractions import Fraction as Fr
X1=[0]
for nu in range(1,24*4+1): X1.append(X1[-1]+chi0(nu))
Y1=[0]+[X1[nu]-2 for nu in range(1,len(X1))]
Y2=[0]
for nu in range(1,len(Y1)): Y2.append(Y2[-1]+Y1[nu])
Y3=[0]
for nu in range(1,len(Y2)): Y3.append(Y3[-1]+(Y2[nu]-2))
print('(2) Y3 min/max (nu>=1):',min(Y3[1:]),max(Y3[1:]))
