# distributions: M_k(2m) (mixed by smallest odd 2k+1) vs R_k(m) (by smallest repeated part)
import sys
from functools import lru_cache
def parts_gen(n, maxp, minp=1):
    if n==0: yield (); return
    for p in range(min(n,maxp), minp-1, -1):
        for rest in parts_gen(n-p, p, minp): yield (p,)+rest
for m in range(2,int(sys.argv[1])+1):
    Mk={}; D=0; Rk={}; q=0
    for lam in parts_gen(2*m, 2*m, 2):
        ev=[x for x in lam if x%2==0]; od=[x for x in lam if x%2]
        if len(set(ev))!=len(ev): continue
        if od and ev and max(ev)>min(od): continue
        if not od: D+=1; continue
        k=(min(od)-1)//2; Mk[k]=Mk.get(k,0)+1
    P=0
    for lam in parts_gen(m,m):
        P+=1
        rep=[x for x in set(lam) if lam.count(x)>1]
        if not rep: q+=1; continue
        k=min(rep); Rk[k]=Rk.get(k,0)+1
    print(m, 'Q',D+sum(Mk.values()),'p',P,'| D',D,'q',q,'| M',sum(Mk.values()),'P-q',P-q,'| Mk',dict(sorted(Mk.items())),'Rk',dict(sorted(Rk.items())))
