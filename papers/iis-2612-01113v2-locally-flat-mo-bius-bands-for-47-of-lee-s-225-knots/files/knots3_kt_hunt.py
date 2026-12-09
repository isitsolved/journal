import warnings; warnings.filterwarnings('ignore')
import snappy, random, sys, json, time
from pinch import PD, ki_name, knot_det
from twist import moves
from alex import alexander
task=sys.argv[1]; nd=int(sys.argv[2]); kmax=int(sys.argv[3]); seed=int(sys.argv[4])
rng=random.Random(seed); name=ki_name(task); K0=snappy.Link(PD(name)); found={}
T=time.time()
for t in range(nd):
    K=K0.copy(); K.backtrack(steps=rng.randint(5,60)); K.simplify('basic')
    pd=K.PD_code(); B=snappy.Link(pd)
    for ci,fam,k,h,M in moves(B,kmax):
        try:
            P=M.PD_code()
            if abs(knot_det(P))!=1: continue
            K2=snappy.Link(P); K2.simplify('global')
            if len(K2.crossings)==0:
                print('UNKNOT (smooth band to unknot!)',t,ci,fam,k,h,flush=True); json.dump(dict(pd=pd,move=[ci,fam,k,h]),open(f'kthunt_unknot_{task}_{seed}.json','w')); continue
            X=K2.exterior()
            if alexander(X)!=(1,): continue
            try: ident=str(X.identify())
            except Exception: ident='?'
            if ident=='[]': ident='vol%.6f'%float(X.volume())
            if ident not in found:
                found[ident]=dict(pd=pd,move=[ci,fam,k,h],J=K2.PD_code())
                print(round(time.time()-T),'diag',t,'J=',ident,'cr',len(K2.crossings),flush=True)
                json.dump(found,open(f'kthunt_{task}_{seed}.json','w'))
        except Exception: pass
    if t%100==0: print('diag',t,round(time.time()-T),flush=True)
print('done',list(found),flush=True)
