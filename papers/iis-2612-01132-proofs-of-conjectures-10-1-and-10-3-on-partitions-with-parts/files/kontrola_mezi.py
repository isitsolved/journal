"""Kontroly ke každému kroku mez101 (opravená verze: +2 v |c| na vedlejším oblouku, správné Δ, jemná mřížka I3)."""
from mpmath import mp, mpf, mpc, pi, sqrt, exp, quad, inf, re
mp.dps=30
# (a) I3 na jemné mřížce
def I3(phi):
    s=exp(mpc(0,phi)); f=lambda x: abs((-8*s**3*x**3+12*s**2*x)*exp(-s*x*x))
    return quad(f,[0,0.25,0.5,0.75,1,1.25,1.5,2,2.5,3,4,6,inf])
print('(a) max I3 (401 bodů):', mp.nstr(max(I3(pi/4*k/400) for k in range(401)),8))
# (b) Δ(θ)=r/(1-r^2)-Re q/(1-q^2) na [t,π] vs 1/(8t)
for t in (mpf('0.0105'),mpf('0.001')):
    r=exp(-t); mn=min( (r/(1-r*r) - re((r*exp(1j*th))/(1-(r*exp(1j*th))**2)))*t for th in [t+(pi-t)*k/20000 for k in range(20001)])
    print('(b) t',t,' min Δ·t na [t,π]:',mp.nstr(mn,6),'(potřeba ≥ 0.125)')
# (c) |c(e^{-τ})|/|τ| na hlavním oblouku přímo z řady
def c(tau):
    q=exp(-tau); s=1-2*q; k=1
    while True:
        a=k*(3*k-1)//2; b=k*(3*k+1)//2; ta=(-q)**a; tb=(-q)**b; s-=ta-tb
        if abs(ta)<mpf(10)**-25: return s
        k+=1
mp.dps=20
t=mpf('0.0105'); print('(c) max |c|/|τ| pro |θ|≤t:', mp.nstr(max(abs(c(mpc(t,-t*k/20)))/abs(mpc(t,t*k/20)) for k in range(-20,21)),6),'(mez C≈12.64)')
