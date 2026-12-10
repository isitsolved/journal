"""Stejné meze jako analyticky.py, suma přes CELÉ rozpětí j (log-prostor numpy, float64; členy s neplatnou mezí = 0)."""
import numpy as np, math, sys
sys.path.insert(0,'.')
from analyticky import Q_up, d_up
from mpmath import mpf, log as mlog
def lower_G_log(n):
    j=np.arange(600, n//2+1, dtype=np.float64); k=n-2*j
    v=math.pi*np.sqrt(24*j+1)/(6*math.sqrt(2))
    ld=1.5*math.log(math.pi)-math.log(12)+v-1.5*np.log(v)+np.log1p(-1/(2*v))+np.log1p(-v**-6)
    ok=k>=1000; k=k[ok]; ld=ld[ok]
    D=24*k-1; l=math.pi*np.sqrt(D)/6; qn=np.log(D)/np.abs(np.log(np.log(D))-1.1714)
    lmain=0.5*math.log(6)-0.5*np.log(D)+l/2
    lerr=math.log(4.30e23)+qn*math.log(2)+2*np.log(D)+l/3
    rel=np.exp(np.minimum(lerr-lmain,50.0))
    good=rel<0.5
    la=lmain[good]+np.log1p(-rel[good]); ld=ld[good]
    s=ld+la; m=s.max()
    return m+math.log(np.exp(s-m).sum())-math.log(2)
def ratio(n):
    up=2*Q_up(n)+2*d_up(n)
    return math.exp(lower_G_log(n)-float(mlog(up)))
if __name__=='__main__':
    for n in [150001,150002,160000,200000,300000,500000,10**6,3*10**6,10**7,3*10**7]:
        print(n, 'dolní G / horní 2p ≥ %.4f'%ratio(n), flush=True)
