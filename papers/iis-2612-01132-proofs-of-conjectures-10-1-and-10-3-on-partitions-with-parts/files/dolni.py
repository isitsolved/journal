"""Rigorózní DOLNÍ mez O(n) = q^ou_ed(A)(n) (lichá n) = ½[(−1−T(−q))(−q;q)_∞]_n.
−1−T(−q) = −2 + e^{s}F(s), F(s)=Σχ0(ν)e^{−sν²}, s=τ/24;  Abel K=5: F = Σ m_k ∇^{k−1}g(1) + R5, |R5| ≤ 334·I5·|s|²."""
from mpmath import mp, mpf, mpc, pi, sqrt, exp, quad, inf, erf, atan, binomial, cos, sin, log
mp.dps=60
ms=[2,2,-21,-44,267]; B5=334; DELTA=mpf('0.5'); PHI=atan(DELTA)
# P(s) = −2 + Σ_i c_i e^{−s((1+i)²−1)}
coef={}
for k,m in enumerate(ms):           # ∇^{k} g(1) = Σ_i (−1)^i C(k,i) g(1+i)
    for i in range(k+1):
        e=(1+i)**2-1; coef[e]=coef.get(e,0)+m*(-1)**i*int(binomial(k,i))
P=lambda s: -2+sum(c*exp(-s*e) for e,c in coef.items())
dP0=-sum(c*e for e,c in coef.items()); print('P(0)=',P(0),' P\'(0)=',dP0,'(čekáno 48 ⇔ 2τ)')
def supP2(R): return sum(abs(c)*e*e*exp(e*R) for e,c in coef.items())   # sup |P''| na |z| ≤ R
def I5(phi):
    s=exp(mpc(0,phi))
    def g5(x):  # 5. derivace e^{−s x²}: Hermite: d^5/dx^5 e^{−s x²} = −(32 s^5 x^5 − 160 s^4 x^3 + 120 s^3 x) e^{−s x²}
        return abs((32*s**5*x**5-160*s**4*x**3+120*s**3*x)*exp(-s*x*x))
    return quad(g5,[0,0.5,1,1.5,2,3,4,6,inf])
# I5 analyticky: Re s ≥ |s|cos φ ⇒ ∫(32x^5+160x^3+120x)e^{−cosφ x²} = 32/c³ + 80/c² + 60/c (c=cosφ)
c=cos(PHI); I5an=32/c**3+80/c**2+60/c
print('I5 analyticky ≤',mp.nstr(I5an,6),' numericky max ≈',mp.nstr(max(I5(PHI*k/20) for k in range(21)),6))
def C2(t):
    S=sqrt(1+DELTA**2)*t/24                 # max |s|
    return (supP2(S)/2 + exp(S)*B5*I5an)/24**2   # |E2| ≤ C2|τ|²
def dolni(n):
    n=mpf(n); t=pi/sqrt(12*n); A=pi**2/(12*t)
    a=A/(1+DELTA**2)
    J2=sqrt(pi/A)*erf(DELTA*sqrt(A)) - (A**2/2*mpf(15)/8*sqrt(pi)*a**mpf(-3.5) + A*mpf(3)/4*sqrt(pi)*a**mpf(-2.5))
    main=sqrt(2)/(2*pi)*t**2*J2                                    # × e^{2A}
    erho=mpf('0.001'); g0=sqrt(pi/a); g2=sqrt(pi)/(2*a**mpf(1.5)); g4=3*sqrt(pi)/(4*a**mpf(2.5))
    # ∫√(1+φ²)w ≤ ∫(1+φ²/2)w ; ∫(1+φ²)w
    e1=1/(2*pi*sqrt(2))*t*( 2*t*((t*sqrt(1+DELTA**2)/24)*exp(t/24)*(1+erho)+erho)*(g0+g2/2)
                           + C2(t)*t**2*exp(t/24)*(1+erho)*(g0+g2) )
    r=exp(-t); eps=1-r*r; sd=sin(DELTA*t)
    Dl=4*r**3*sd**2/(eps*(eps**2+4*r**2*sd**2))
    minor=(1+exp(t/24)*sqrt(6*pi/t))*mpf('1.001')/sqrt(2)*exp(t/24)*exp(-Dl)
    return (main-e1-minor)/2, main/2, e1/2, minor/2, Dl*t      # vše × e^{2A}, 2A = π√(n/3)
if __name__=='__main__':
    import pickle
    for n in (300001,10**6,10**8):
        L,mn,e1,mi,dt=dolni(n)
        print(n,' dolní/hlavní =',mp.nstr(L/mn,6),' e1/hl',mp.nstr(e1/mn,3),' minor/hl',mp.nstr(mi/mn,3),' Δt',mp.nstr(dt,4),' C2=',mp.nstr(C2(pi/sqrt(12*mpf(n))),5))
