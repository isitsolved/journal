"""Pokrytí lichých n ∈ [300001, 1e12] bloky [a,b]: O(n) ≥ O(a) ≥ L(a), E(n) ≤ E(b) ≤ U(b) (obě neklesající v lichých n) ⇒ stačí L(a) > U(b)."""
import math, time
from mpmath import mp, mpf, pi, sqrt, exp
import dolni, horni
mp.dps=20
Lf=lambda n: dolni.dolni(n)[0]*exp(pi*sqrt(mpf(n)/3))
Uf=lambda n: horni.horni(n)[0]
a=300001; cnt=0; worst=mpf(9e9); T0=time.time()
while a<=10**12:
    La=Lf(a); r=La/Uf(a)
    step=int(float((sqrt(3)/pi*mp.log(r/mpf('1.05')))*2*sqrt(a)*mpf('0.9')))
    step=max(2,step-step%2)
    while True:
        b=a+step; q=La/Uf(b)
        if q>1: break
        step=max(2,(step//2)-(step//2)%2)
    worst=min(worst,q); a=b+2; cnt+=1
    if cnt%20000==0: print(cnt,a,mp.nstr(worst,5),round(time.time()-T0),flush=True)
print('bloky:',cnt,' min L(a)/U(b) =',mp.nstr(worst,6),' čas',round(time.time()-T0))
