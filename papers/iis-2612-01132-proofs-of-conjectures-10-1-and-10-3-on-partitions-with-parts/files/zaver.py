"""10.1(A), lichá n ≥ 300001: dolní mez O(n) (dolni.py) vs horní mez E(n) (horni.py)."""
from mpmath import mp, mpf, pi, sqrt, exp, log
import dolni, horni
mp.dps=60
def pomer(n):
    L=dolni.dolni(n)[0]*exp(pi*sqrt(mpf(n)/3))
    E=horni.horni(n)[0]
    return L/E
if __name__=='__main__':
    for n in (300001,300003,400001,10**6+1,10**7+1,10**8+1,10**10+1,10**12+1):
        print(n,' dolní O / horní E ≥',mp.nstr(pomer(n),6),flush=True)
