import mpmath as mp, sys
mp.mp.dps=int(sys.argv[1]) if len(sys.argv)>1 else 600
def G(z,a,b):
    w1=b+1j*z; w2=b-1j*z
    return mp.gammainc(w1,a)/mp.power(a,w1)+mp.gammainc(w2,a)/mp.power(a,w2)
def Phi(n,z):
    a=n*n*mp.pi
    return 2*mp.pi**2*n**4*G(z/2,a,mp.mpf(9)/4)-3*mp.pi*n**2*G(z/2,a,mp.mpf(5)/4)
def Xi(N,z): return mp.fsum(Phi(n,z) for n in range(1,N+1))
N=27
for x in ['3144.8946','3144.8947','3145.5998','3145.5999']:
    v=Xi(N,mp.mpf(x)); print(x, mp.nstr(mp.re(v),8), mp.nstr(mp.im(v),3))
z0=mp.mpc('3143.2206824215','0.3152587993')
v=Xi(N,z0); print('|Xi27(z0 approx)|',mp.nstr(abs(v),5))
# refine z0 by Newton/secant (findroot)
r=mp.findroot(lambda z: Xi(N,z), z0, tol=mp.mpf(10)**(-40))
print('refined root',mp.nstr(r,25))
print('scale |Xi27| nearby real', mp.nstr(abs(Xi(N,mp.mpf('3143.2'))),5))
