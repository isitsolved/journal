"""Porovná float64 logL/logU (laplace.py) s mpmath 40 číslic na 2000 náhodných n ∈ [150001, 1e12] (log-rovnoměrně)."""
import random, math, numpy as np
from mpmath import mp, mpf, pi, sqrt, log, exp, erfc, fabs
import laplace
mp.dps=40
def logL_mp(n):
    n=mpf(n); W=n**mpf(0.75); jmin=n/4-W; jmax=n/4+W; kmax=n-2*jmin; kmin=n-2*jmax
    nu=lambda j: pi*sqrt(24*j+1)/(6*sqrt(2)); vmin=nu(jmin); vmax=nu(jmax)
    lpd=mpf(1.5)*log(pi)-log(12)-mpf(1.5)*log(vmax)+log(1-1/(2*vmin))+log(1-vmin**-6)
    Dmax=24*kmax-1; Dmin=24*kmin-1; lmin=pi*sqrt(Dmin)/6; qn=log(Dmin)/fabs(log(log(Dmin))-mpf('1.1714'))
    rel=exp(log(mpf('4.30e23'))+qn*log(2)+2*log(Dmin)+lmin/3-(log(6)/2-log(Dmin)/2+lmin/2))
    lpa=log(6)/2-log(Dmax)/2+log(1-rel)
    j0=n/4; f0=nu(j0)+pi*sqrt(24*(n-2*j0)-1)/12
    fp=fabs(pi*sqrt(2)/sqrt(24*j0+1)-2*pi/sqrt(24*(n-2*j0)-1))
    K=12*sqrt(2)*pi*(24*jmin+1)**mpf(-1.5)+48*pi*(24*kmin-1)**mpf(-1.5)
    integ=sqrt(2*pi/K)*(1-erfc(W*sqrt(K/2)))-1
    return lpd+lpa+f0-fp*W+log(integ)-log(2)
def logU_mp(n):
    n=mpf(n); t=pi/sqrt(12*n); A=pi**2/(12*t); mu0=2*A; S=sqrt(2)*t/24
    C=(2*24+2*3+21*(2+41*S)+23*mpf('16.5'))/24*exp(sqrt(2)*t/24)
    major=C/(2*pi*sqrt(2))*mpf('1.001')*exp(t/24)*t**2*sqrt(2*pi/A)*(1+1/(2*A))
    minor=(2+exp(t/24)*sqrt(6*pi/t))*mpf('1.001')/sqrt(2)*exp(t/24)*exp(-mpf('0.24')/t)
    def ldup(m):
        v=pi*sqrt(24*m+1)/(6*sqrt(2)); return log(sqrt(2)*pi**2/12)-log(v)+log(2/(pi*v))/2+v+log(1+v**-6)
    a=log(major+minor)+mu0; b=ldup(n/2); c=log(2)+ldup(n)
    m=max(a,b,c); return m+log(exp(a-m)+exp(b-m)+exp(c-m))
random.seed(1); mx=0
for i in range(2000):
    n=int(math.exp(random.uniform(math.log(150001),math.log(1e12))))
    dL=abs(float(logL_mp(n))-float(laplace.logL(n))); dU=abs(float(logU_mp(n))-float(laplace.logU(n)))
    mx=max(mx,dL,dU)
print('max |Δlog| float64 vs mpmath (2000 vzorků):',mx,'  rezerva log(1.1697)=',math.log(1.1697))
