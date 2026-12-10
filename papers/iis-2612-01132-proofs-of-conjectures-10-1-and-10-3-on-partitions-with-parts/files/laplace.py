"""Uzavřená dolní mez L(n) ≤ ½Σ_j d(j)|α(n−2j)| (Laplace na okně |j−n/4| ≤ W=n^{3/4}) a pokrytí n ∈ [150001, 1e12] bloky:
G(n) ≥ G(a) ≥ L(a) (G neklesající), 2p^ou_ed(n) ≤ U(b) (U rostoucí) ⇒ stačí L(a) > U(b)."""
import numpy as np, math
pi=math.pi
def logL(n):
    n=np.asarray(n,dtype=np.float64); W=n**0.75
    jmin=n/4-W; jmax=n/4+W; kmax=n-2*jmin; kmin=n-2*jmax
    nu=lambda j: pi*np.sqrt(24*j+1)/(6*math.sqrt(2))
    vmin=nu(jmin); vmax=nu(jmax)
    # prefaktor d_low: (π^{3/2}/12) ν^{-3/2}(1−1/2ν)(1−ν^{-6}) — min přes okno: ν^{-3/2} při νmax, závorky při νmin
    lpd=1.5*math.log(pi)-math.log(12)-1.5*np.log(vmax)+np.log1p(-1/(2*vmin))+np.log1p(-vmin**-6)
    # α: √6/√D (1−rel), D=24k−1; min √6/√D při kmax; rel max při kmin
    Dmax=24*kmax-1; Dmin=24*kmin-1
    lmin=pi*np.sqrt(Dmin)/6; qn=np.log(Dmin)/np.abs(np.log(np.log(Dmin))-1.1714)
    rel=np.exp(math.log(4.30e23)+qn*math.log(2)+2*np.log(Dmin)+lmin/3-(0.5*math.log(6)-0.5*np.log(Dmin)+lmin/2))
    lpa=0.5*math.log(6)-0.5*np.log(Dmax)+np.log1p(-rel)
    # exponent f(j)=ν(j)+l(n−2j)/2 v j0=n/4; |f'(j0)|, K=max|f''| na okně
    j0=n/4; f0=nu(j0)+pi*np.sqrt(24*(n-2*j0)-1)/12
    fp=np.abs(pi*math.sqrt(2)/np.sqrt(24*j0+1)-2*pi/np.sqrt(24*(n-2*j0)-1))
    K=12*math.sqrt(2)*pi*(24*jmin+1)**-1.5+48*pi*(24*kmin-1)**-1.5
    # Σ_{celá j v okně} e^{-Kx²/2} ≥ ∫_{-W}^{W} − 1  (unimodální), ∫ ≥ √(2π/K)(1−erfc(W√(K/2)))
    from scipy.special import erfc
    integ=np.sqrt(2*pi/K)*(1-erfc(W*np.sqrt(K/2)))-1
    return lpd+lpa+f0-fp*W+np.log(integ)-math.log(2)
def logU(n):
    n=np.asarray(n,dtype=np.float64); t=pi/np.sqrt(12*n); A=pi**2/(12*t); mu0=2*A
    I3=16.5; Rat=1.001; S=math.sqrt(2)*t/24
    C=(2*24+2*3+21*(2+41*S)+23*I3)/24*np.exp(math.sqrt(2)*t/24)
    major=C/(2*pi*math.sqrt(2))*Rat*np.exp(t/24)*t**2*np.sqrt(2*pi/A)*(1+1/(2*A))
    minor=(2+np.exp(t/24)*np.sqrt(6*pi/t))*Rat/math.sqrt(2)*np.exp(t/24)*np.exp(-0.24/t)
    def ldup(m):
        v=pi*np.sqrt(24*m+1)/(6*math.sqrt(2)); return math.log(math.sqrt(2)*pi**2/12)-np.log(v)+0.5*np.log(2/(pi*v))+v+np.log1p(v**-6)
    # 2Q ≤ (major+minor)e^{μ0} + d(n/2);  2d(n−1) ≤ 2 d_up(n)
    a=np.log(major+minor)+mu0; b=ldup(n/2); c=math.log(2)+ldup(n)
    return np.logaddexp(np.logaddexp(a,b),c)
if __name__=='__main__':
    for n in (150001,10**6,10**8,10**12):
        print(n,'L/U = %.4f'%math.exp(logL(n)-logU(n)))
    # blokové pokrytí
    a=150001; cnt=0; worst=9e9
    while a<=10**12:
        r=math.exp(logL(a)-logU(a))
        step=max(1,int((math.sqrt(3)/pi*math.log(r/1.05))*2*math.sqrt(a)*0.9))
        b=a+step
        q=math.exp(logL(a)-logU(b))
        if q<=1: step//=2; continue
        worst=min(worst,q); a=b+1; cnt+=1
    print('bloky do 1e12:',cnt,' min L(a)/U(b) =',round(worst,4))
