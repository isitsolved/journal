import warnings; warnings.filterwarnings('ignore')
import snappy, random, sys, json, time
from pinch import PD, ki_name, knot_det, sq, is_slice_known
from twist import moves
import ribbon
from alex import alexander
def search(task, ndiag, kmax=3, seed=1):
    rng=random.Random(seed); name=task if '_' in task else ki_name(task); pd0=PD(name)
    K0=snappy.Link(pd0)
    hits=[]; tried=cand=errs=rib=0; seen={}; unid=[]; topo=[]
    for t in range(ndiag):
        K=K0.copy()
        if t>0: K.backtrack(steps=rng.randint(5,40)); K.simplify('basic')
        pd=K.PD_code(); B=snappy.Link(pd)
        for ci,fam,k,h,M in moves(B,kmax):
            tried+=1
            try:
                K2=snappy.Link(M.PD_code()); K2.simplify('global')
                if len(K2.crossings)==0: hits.append(('0_1',pd,ci,fam,k,h,[])); continue
                d=knot_det(K2.PD_code())
                if not sq(d): continue
                cand+=1
                if d in (1,-1) and len(topo)<3:
                    try:
                        if alexander(K2.exterior())==(1,): topo.append((pd,ci,fam,k,h,K2.PD_code()))
                    except Exception: pass
                s=is_slice_known(K2)
                if s: hits.append((s,pd,ci,fam,k,h,K2.PD_code())); continue
                v=float(K2.exterior().volume()); key=round(v,5) if v>0.5 else ('nh',d,len(K2.crossings))
                if key in seen: continue
                seen[key]=1; rib+=1
                rb=ribbon.ribbon_one_band(K2.PD_code(),12,seed=t)
                if rb: hits.append(('ribbon',pd,ci,fam,k,h,K2.PD_code(),rb)); continue
                if len(unid)<40: unid.append(K2.PD_code())
            except Exception as e:
                errs+=1
        if hits: break
    return dict(task=task,name=name,tried=tried,cand=cand,errs=errs,ribtested=rib,unid=len(unid),unid_pd=unid,hits=hits[:3],topo=topo,diagrams=t+1)
if __name__=='__main__':
    tasks=sys.argv[1].split(','); nd=int(sys.argv[2]); km=int(sys.argv[3]) if len(sys.argv)>3 else 3
    for tk in tasks:
        t0=time.time(); r=search(tk,nd,km)
        out={k:v for k,v in r.items() if k not in('unid_pd','hits','topo')}; out['topo']=len(r['topo']); out['hits']=[(h[0],)+tuple(h[2:6]) for h in r['hits']]; out['sec']=round(time.time()-t0)
        print(json.dumps(out),flush=True)
        if r['unid_pd']: json.dump(r['unid_pd'],open(f'twunid_{tk}.json','w'))
        if r['hits']: json.dump(r,open(f'twhit_{tk}.json','w'))
        if r['topo']: json.dump(r,open(f'twtopo_{tk}.json','w'))
