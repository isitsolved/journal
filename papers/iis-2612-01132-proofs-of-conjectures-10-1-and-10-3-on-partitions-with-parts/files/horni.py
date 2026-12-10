"""Rigorózní HORNÍ mez E(n) = q^eu_od(n), n = 2m+1 liché:
E(n) = ½[(−q³;q²)_∞]_n + ½[B_o(x)P(x)]_m,  B_o(x) = [h(−y)/(1+y) − h(y)/(1−y)]/(2y), y = √x, h = 2 − σ (ADH)."""
from mpmath import mp, mpf, pi, sqrt, exp, log, quad, inf, sin, cos, atan
mp.dps=60
DE=mpf('0.5'); CPHI=1/sqrt(1+DE**2)          # hlavní oblouk |θ| ≤ DE·t_x, |arg u| ≤ atan(DE)
fe=lambda a: log((1-exp(-a))**2+DE**2*a**2*exp(-a))/2      # ≥ log|1−e^{−w}|, Re w = a, |Im w| ≤ DE·a
fo=lambda a: log(1+exp(-a))                                  # ≥ log|1+e^{−w}|
# monotonie fe (rostoucí): kontrola derivace na mřížce
import mpmath
# jednovrcholovost fe: roste na (0,a*], klesá na [a*,60]; vrchol v kladné oblasti
der=[mpmath.diff(fe,mpf(k)/100) for k in range(1,6000)]
iz=next(i for i,dv in enumerate(der) if dv<=0); astar=mpf(iz+1)/100
assert all(dv>0 for dv in der[:iz]) and all(dv<0 for dv in der[iz+1:]), 'fe není jednovrcholová'
fmax=fe(astar); assert fmax>0 and fe(astar-mpf(1)/100)>0
print('fe: vrchol a* =',astar,' max =',mp.nstr(fmax,4))
X0=CPHI/16
def G(X,odd):   # ∫_0^X fe (+ ∫ fo pro Rm, kde liché faktory mají stejnou hustotu 1/(2U'))
    return quad(fe,[0,X]) + (quad(fo,[0,X]) if odd else 0)
Xs=[X0+k*mpf('0.05') for k in range(0,1200)]
supGp=max(G(X,False) for X in Xs); supGm=max(G(X,True) for X in Xs)
tailpos=quad(lambda a: max(fe(a),0),[60,inf])
# rezerva mezi body mřížky (krok 0.05): G může vzrůst nejvýš o 0.05·max(0, max(fe+fo)) na [X0,60]
gm=max(max(fe(X)+fo(X),0) for X in Xs)
supGp=supGp+mpf('0.05')*gm+tailpos; supGm=supGm+mpf('0.05')*gm+tailpos
print('sup_{X≥1/16} ∫fe =',mp.nstr(supGp,6),' sup ∫(fe+fo) =',mp.nstr(supGm,6),' (+ ocas ≤',mp.nstr(tailpos,3),')')
def CB(U):
    """|B_o| ≤ CB·|s| na hlavním oblouku; U=|u|=|s|/2 (max), U'=Re u ≥ U·CPHI."""
    Up=U*CPHI
    k0=int(1/(16*U))
    head_p=6*U**2/(1-(k0+1)*U)                       # Rp': Σ_{k=3}^{k0} k!U^{k−1}
    head_m=96*U**2/(1-4*(k0/2+1)*U)                  # Rm: skupiny j≥2, poměr 4(j+1)U
    # konec k>k0: term ≤ |y|^{k+1}·exp(součet log) ≤ exp((1/U')·sup∫fe + |log(U')−1|+1) atd.
    corr=abs(log(2*Up))+1+2*fmax
    tail_p=exp(supGp/Up + corr)/(1-exp(-Up))
    tail_m=exp(supGm/(2*Up) + log(2) + corr)/(1-exp(-Up))
    D=8*U+head_p+head_m+tail_p+tail_m
    return exp(U)/2*D/(2*U), (tail_p,tail_m)     # |B_o| ≤ (e^U/2)|D|, |s| = 2U
def horni(n):
    n=mpf(n); m=(n-1)/2; tx=pi/sqrt(6*m); Ax=pi**2/(6*tx)
    U=sqrt(1+DE**2)*tx/2
    cb,tails=CB(U)
    a=Ax/(1+DE**2); g0=sqrt(pi/a); g2=sqrt(pi)/(2*a**mpf(1.5))
    major=cb*mpf('1.001')/(2*pi)**mpf(1.5)*tx**mpf(2.5)*(g0+mpf(3)/4*g2)        # × e^{2Ax}
    # vedlejší: |B_o| ≤ (e^{tx/2}/2)[|h|+|h|/(e^{−tx/2}sin(DE tx/2))], |h| ≤ 2+2Σ(2k+1)ρ^{k(k+1)/2} ≤ 2+2(1+4/tx+1.5√(4π/tx))
    hb=2+2*(1+4/tx+mpf(1.5)*sqrt(4*pi/tx))
    Bmin=exp(tx/2)/2*(hb+hb/(exp(-tx/2)*sin(DE*tx/2)))
    r=exp(-tx); c=cos(DE*tx); DP=r/(1-r)-(r*c-r*r)/(1-2*r*c+r*r)
    minor=Bmin*sqrt(tx/(2*pi))*mpf('1.001')*exp(-DP)                            # × e^{2Ax}
    lead=2*exp(pi*sqrt(n/6))                                                     # [(−q³;q²)]_n
    return (major+minor)/2*exp(2*Ax)+lead/2, major, minor, cb, tails
if __name__=='__main__':
    for n in (300001,10**6,10**8):
        E,ma,mi,cb,tl=horni(n)
        print(n,' C_B =',mp.nstr(cb,6),' minor/major',mp.nstr(mi/ma,3),' chvosty',[mp.nstr(x,3) for x in tl])
