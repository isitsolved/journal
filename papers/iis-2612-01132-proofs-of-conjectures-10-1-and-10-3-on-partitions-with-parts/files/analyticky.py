"""10.3 BW pro n > N0: dolní mez G(n) ≥ ½Σ_j d(j)|α(n−2j)| (Dong–Ji Thm 1.3 + Lemma 2.2/(3.17), Gomez–Zhu Thm 1.1)
vs horní mez 2p^ou_ed(n) = 2Q(n) + 2d(n−1) (kruhová mez jako mez101 + Dong–Ji)."""
from mpmath import mp, mpf, sqrt, exp, log, pi, floor, ceil
mp.dps=30
nu=lambda j: pi*sqrt(24*mpf(j)+1)/(6*sqrt(2))
def d_low(j):  v=nu(j); return pi**mpf(1.5)/12*exp(v)*v**mpf(-1.5)*(1-1/(2*v))*(1-v**-6)   # v ≥ 43
def d_up(j):   v=nu(j); return sqrt(2)*pi**2/(12*v)*sqrt(2/(pi*v))*exp(v)*(1+v**-6)          # I1 ≤ √(2/πs)e^s
def a_low(k):
    D=24*mpf(k)-1; l=pi*sqrt(D)/6; qn=log(D)/abs(log(log(D))-mpf('1.1714'))
    return sqrt(6)/sqrt(D)*exp(l/2) - mpf('4.30e23')*2**qn*D**2*exp(l/3)
I3=mpf('16.5'); Rat=mpf('1.001')
def Q_up(n):   # Q(n) ≤ ½(hlavní+vedlejší)e^{μ0} + ½ d(n/2)
    n=mpf(n); t=pi/sqrt(12*n); A=pi**2/(12*t); mu0=2*A
    S=sqrt(2)*t/24; C=(2*24+2*3+21*(2+41*S)+23*I3)/24*exp(sqrt(2)*t/24)
    major=C/(2*pi*sqrt(2))*Rat*exp(t/24)*t**2*sqrt(2*pi/A)*(1+1/(2*A))
    minor=(2+exp(t/24)*sqrt(6*pi/t))*Rat/sqrt(2)*exp(t/24)*exp(-mpf('0.24')/t)
    return (major+minor)/2*exp(mu0) + d_up(n/2)/2
def lower_G(n):
    w=int(2*sqrt(mpf(n)))          # okno j ∈ [n/4−w, n/4+w]
    j0=n//4; s=mpf(0)
    for j in range(j0-w, j0+w+1):
        k=n-2*j; s+=d_low(j)*a_low(k)
    return s/2
def ratio(n):
    up=2*Q_up(n)+2*d_up(n)
    return lower_G(n)/up
if __name__=='__main__':
    for n in (150001,150002,200000,10**6,10**7,10**8):
        print(n,'dolní G / horní 2p ≥',mp.nstr(ratio(n),6), ' GZ relativní chyba při k=n/2−4√n:',
              mp.nstr(1-a_low(n//2-4*int(sqrt(n)))/(sqrt(6)/sqrt(24*mpf(n//2-4*int(sqrt(n)))-1)*exp(pi*sqrt(24*mpf(n//2-4*int(sqrt(n)))-1)/12)),3))
