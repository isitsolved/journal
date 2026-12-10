"""n ≥ 1e12: L(n) ≥ e^{μ0} n^{-1/2} cL,  U(n) ≤ e^{μ0} n^{-3/4} (Kc + Ka n^{-1/2} + ζ),  μ0 = π√(n/3).
Všechna ε jsou vyčíslena v n = 1e12 a s rostoucím n klesají (viz komentáře) ⇒ L/U ≥ n^{1/4} cL/(Kc+Ka·1e-6+ζ)."""
from mpmath import mp, mpf, pi, sqrt, log, exp, erfc
mp.dps=40
n0=mpf(10)**12; e=n0**mpf(-0.25)          # e = n^{-1/4} ≤ 1e-3
# --- L ---
# T1 = f(n/4) − |f'(n/4)|W ≥ μ0 − δ1,  δ1 = π√(n/12)/(12n) + π(3/8)(3n−¼)^{-3/2}n^{3/4} (klesá)
d1=pi*sqrt(n0/12)/(12*n0)+pi*mpf(3)/8*(3*n0-mpf(1)/4)**mpf(-1.5)*n0**mpf(0.75)
# T2 = log d-prefaktor ≥ log(π^{3/2}/12) − 1.5 log(π/√12) − 0.75 log n − 1.5·log(1+2e+1/(12n)) − 1/νmin − 2νmin^{-6}
numin=pi*sqrt(24*(n0/4-n0**mpf(0.75))+1)/(6*sqrt(2))
T2c=log(pi**mpf(1.5)/12)-mpf(1.5)*log(pi/sqrt(12)); T2e=mpf(1.5)*log(1+2*e+1/(12*n0))+1/numin+2*numin**-6
# T3 = log α-prefaktor ≥ ½log6 − ½log12 − ½log n − ½log(1+4e) − 2·rel  (rel ≤ GZ v kmin, klesá)
kmin=n0/2-2*n0**mpf(0.75); D=24*kmin-1; l=pi*sqrt(D)/6; qn=log(D)/abs(log(log(D))-mpf('1.1714'))
rel=exp(log(mpf('4.30e23'))+qn*log(2)+2*log(D)+l/3-(log(sqrt(6))-log(sqrt(D))+l/2))
T3c=log(sqrt(6))-log(sqrt(12)); T3e=log(1+4*e)/2+2*rel
# T4: K ≤ K0 n^{-3/2}(1−4e−1/n)^{-3/2}, K ≥ K0 n^{-3/2}(1+4e+1/n)^{-3/2}, K0 = 12√2π/6^{1.5} + 48π/12^{1.5}
K0=12*sqrt(2)*pi/mpf(6)**mpf(1.5)+48*pi/mpf(12)**mpf(1.5)
integ_rel=sqrt(2*pi/K0)*(1-4*e-1/n0)**mpf(0.75)*(1-erfc(sqrt(K0/2)*(1+4*e+1/n0)**mpf(-0.75))) - n0**mpf(-0.75)   # × n^{3/4}
logcL=-d1+T2c-T2e+T3c-T3e+log(integ_rel)-log(2)
cL=exp(logcL)
# --- U ---  c-člen: 2d(n) ≤ 2·√2π²/12·√(2/π)·v^{-3/2}e^{v}(1+v^{-6}), v ∈ [μ0, μ0(1+1/(48n))]
Kc=2*sqrt(2)*pi**2/12*sqrt(2/pi)*(pi/sqrt(3))**mpf(-1.5)*exp(pi*sqrt(n0/3)/(48*n0))*(1+(pi*sqrt(n0/3))**-6)
# a-člen: major ≤ C(t)/(2π√2)·1.001·e^{t/24}(π²/12)√(2√12)(1+1/2A)·n^{-5/4}; C(t), e^{t/24}, 1/A rostou s t (klesají s n)
t=pi/sqrt(12*n0); A=pi**2/(12*t); S=sqrt(2)*t/24
C=(2*24+2*3+21*(2+41*S)+23*mpf('16.5'))/24*exp(sqrt(2)*t/24)
Ka=C/(2*pi*sqrt(2))*mpf('1.001')*exp(t/24)*pi**2/12*sqrt(2*sqrt(12))*(1+1/(2*A))
# vedlejší oblouk a ½-člen d(n/2): ≤ e^{μ0}·n^{-3/4}·ζ, ζ ≤ e^{-1e5} pro n ≥ 1e12
minor=(2+exp(t/24)*sqrt(6*pi/t))*mpf('1.001')/sqrt(2)*exp(t/24)*exp(-mpf('0.24')/t)*n0**mpf(0.75)
half=sqrt(2)*pi**2/12*sqrt(2/pi)*exp(pi*sqrt(n0/6)*(1+1/(48*n0))-pi*sqrt(n0/3))*n0**mpf(0.75)
zeta=minor+half
R0=cL/(Kc+Ka*n0**mpf(-0.5)+zeta)
print('cL=',mp.nstr(cL,8),' Kc=',mp.nstr(Kc,8),' Ka=',mp.nstr(Ka,8),' ζ=',mp.nstr(zeta,3),' rel_GZ=',mp.nstr(rel,3))
print('L/U ≥ %s · n^{1/4}  ⇒ při n=1e12: %s'%(mp.nstr(R0,8),mp.nstr(R0*n0**mpf(0.25),6)))
