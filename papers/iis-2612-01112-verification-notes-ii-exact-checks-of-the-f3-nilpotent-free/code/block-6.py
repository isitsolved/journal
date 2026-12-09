import mpmath as mp, sys, time
mp.mp.dps=1400
exec(open('tri_chk/haglund.py').read().split('N=27')[0].split('mp.mp.dps')[0])
def G(z,a,b):
    w1=b+1j*z; w2=b-1j*z
    return mp.gammainc(w1,a)/mp.power(a,w1)+mp.gammainc(w2,a)/mp.power(a,w2)
def Phi(n,z):
    a=n*n*mp.pi
    return 2*mp.pi**2*n**4*G(z/2,a,mp.mpf(9)/4)-3*mp.pi*n**2*G(z/2,a,mp.mpf(5)/4)
def Xi(N,z): return mp.fsum(Phi(n,z) for n in range(1,N+1))
for x in sys.argv[1:]:
    t=time.time(); v=Xi(27,mp.mpf(x) if 'j' not in x else mp.mpc(x.replace('j','').split('+')[0],x.replace('j','').split('+')[1]))
    print(x, mp.nstr(v,12), round(time.time()-t),flush=True)
