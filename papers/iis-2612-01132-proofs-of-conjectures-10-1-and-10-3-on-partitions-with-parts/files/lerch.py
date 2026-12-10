from mpmath import mp, mpf, mpc, exp, pi, nstr
mp.dps=30
def L(tau):  # Σ_n (-1)^n (-q)^{n(3n+1)/2}/(1+(-q)^n), q=e^{-tau}
    q=exp(-tau); s=0
    for n in range(-4000,4001):
        e=n*(3*n+1)//2
        if abs(e*tau)>200 and abs(n)>5: continue
        s+=(-1)**n*(-q)**e/(1+(-q)**n) if n!=0 else mpf(1)/2
    return s
for t in ('0.05','0.01','0.002'):
    t=mpf(t)
    for th in (0, 0.5, 1):
        tau=mpc(t,-t*th)
        E=L(tau)+pi/(2*tau)
        print('t',t,'θ/t',th,' L+π/(2τ)=',nstr(E,8),' |E|·|τ|',nstr(abs(E*tau),5))
