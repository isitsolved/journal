# Rigorózní numerika analytické části důkazu (m >= 15001), mpmath s rezervou.
from mpmath import mp, mpf, pi, sqrt, exp, log
mp.dps=40
m0=15001
t0=pi/sqrt(6*mpf(m0))
print('t0',t0)
# (a) chvost: 7.39 t^-1.5 e^{-0.4233/t} <= t^3 pro t<=t0 (fce e^{-a/t}/t^4.5 roste pro t<a/4.5)
a=mpf('0.42328'); assert t0 < a/4.5
c=exp(1)*exp(1+log(2))/2
print('(a) chvost/t^3 v t0:', c*t0**-1.5*exp(-a/t0)/t0**3)
# (b) P(e^{-4pi^2/t}) <= exp(z/(1-z)^2)
z=exp(-4*pi**2/t0); print('(b) z',mp.nstr(z,5))
# (c) dolní odhad p(m) >= 0.99*sqrt3/(12m)*e^{mu0}: kontrola členů v m0 (všechny korekce klesají v m)
m=mpf(m0); mu=pi*sqrt(24*m-1)/6; mu0=pi*sqrt(2*m/3)
T=sqrt(12)/(24*m-1)*((1-1/mu)*exp(mu)-exp(mu/2)/sqrt(2))
R=1+16*exp(mu/2)/mu**3
print('(c) (T-R)/(sqrt3/(12m) e^mu0) =', (T-R)/(sqrt(3)/(12*m)*exp(mu0)))
# (d) konečná konstanta: 5X/p <= 5*2*1.001*(1+12.5t)*t^{7/2}*12m/(sqrt(2pi)*sqrt3*0.99)
def bound(m):
    m=mpf(m); t=pi/sqrt(6*m)
    return 5*2*mpf('1.001')*(1+mpf('12.5')*t)*t**mpf(3.5)*12*m/(sqrt(2*pi)*sqrt(3)*mpf('0.99'))
print('(d) 5X/p <=', bound(m0), ' (klesá v m; m=1e6:', bound(10**6),')')
