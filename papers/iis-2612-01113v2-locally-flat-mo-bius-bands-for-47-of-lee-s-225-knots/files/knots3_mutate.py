"""Conway mutants of a diagram (given by PD), avoiding a protected crossing; for each planar mutant B'
apply the same band move and identify the result J'.  Used to look for a band from a knot to the
Kinoshita-Terasaka knot (ribbon) when a band to its mutant, the Conway knot, is known."""
import warnings;warnings.filterwarnings('ignore')
import json,sys,itertools,snappy
import spherogram as S
from twist import twisted
from pinch import PD
def slots(pd):
    where={}
    for ci,X in enumerate(pd):
        for p,e in enumerate(X): where.setdefault(e,[]).append((ci,p))
    return where
def build(pd,conn,flipset):
    n=len(pd); C=[S.Crossing(i) for i in range(n)]
    pos=lambda ci,p: (3-p) if ci in flipset else p
    for (a,b) in conn:
        (ca,pa),(cb,pb)=a,b
        C[ca][pos(ca,pa)]=C[cb][pos(cb,pb)]
    return S.Link(C)
def four_cuts(pd):
    n=len(pd); where=slots(pd); edges=list(where)
    L=snappy.Link(pd)
    # faces as sets of edge labels: walk faces using the PD (ccw order): face corner (ci,p)->(ci,p+1 side)
    # simpler: use spherogram faces on a Link built with labels
    nxt={}
    for e,[(c1,p1),(c2,p2)] in where.items():
        nxt[(c1,p1)]=(c2,p2); nxt[(c2,p2)]=(c1,p1)
    seen=set(); faces=[]
    for ci in range(n):
        for p in range(4):
            if (ci,p) in seen: continue
            f=[]; cur=(ci,p)
            while cur not in seen:
                seen.add(cur); f.append(pd[cur[0]][cur[1]])
                o=nxt[cur]; cur=(o[0],(o[1]-1)%4)
            faces.append(f)
    assert len(faces)==n+2, ('nonplanar input',len(faces),n)
    fe=[set(f) for f in faces]
    adj={}
    for i,j in itertools.combinations(range(len(fe)),2):
        for e in fe[i]&fe[j]: adj.setdefault(i,[]).append((j,e)); adj.setdefault(j,[]).append((i,e))
    cuts=set()
    for f0 in range(len(fe)):
        for (f1,e1) in adj.get(f0,[]):
            for (f2,e2) in adj.get(f1,[]):
                if f2 in(f0,) or e2==e1: continue
                for (f3,e3) in adj.get(f2,[]):
                    if f3 in (f0,f1) or e3 in(e1,e2): continue
                    for (f4,e4) in adj.get(f3,[]):
                        if f4!=f0 or e4 in(e1,e2,e3): continue
                        cuts.add((e1,e2,e3,e4))
    return cuts,where
def side(pd,where,cut):
    n=len(pd); cutset=set(cut); par=list(range(n))
    def f(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    for e,[(c1,_),(c2,_)] in where.items():
        if e not in cutset: par[f(c1)]=f(c2)
    comps={}
    for c in range(n): comps.setdefault(f(c),set()).add(c)
    return list(comps.values())
def mutants(pd,protect):
    cuts,where=four_cuts(pd); out=[]; done=set()
    for cut in cuts:
        comps=side(pd,where,cut)
        if len(comps)!=2: continue
        for Sset in comps:
            if protect in Sset or len(Sset)<2 or len(pd)-len(Sset)<2: continue
            key=(frozenset(Sset),frozenset(cut))
            if key in done: continue
            done.add(key)
            inner=[];outer=[]
            for e in cut:
                a,b=where[e]
                if a[0] in Sset: inner.append(a); outer.append(b)
                else: inner.append(b); outer.append(a)
            base=[tuple(v) for e,v in where.items() if e not in cut]
            for flip in (False,True):
                for sig in ((1,0,3,2),(2,3,0,1),(3,2,1,0)):
                    conn=base+[(outer[i],inner[sig[i]]) for i in range(4)]
                    try:
                        Bp=build(pd,conn,Sset if flip else set())
                    except Exception as ex: continue
                    if len(Bp.link_components)!=1: continue
                    if len(Bp.faces())!=len(Bp.crossings)+2: continue
                    out.append((tuple(sorted(Sset)),cut,flip,sig,Bp))
    return out
if __name__=='__main__':
    task=sys.argv[1]; r=json.load(open(f'twtopo_{task}.json')); name=r['name']
    pd,ci,fam,k,h,res=r['topo'][0]
    E0=snappy.Link(PD(name)).exterior()
    Ms=mutants(pd,ci); print('planar mutants (avoiding band crossing):',len(Ms),flush=True)
    seen={}
    for (Sset,cut,flip,sig,Bp) in Ms:
        idx=[i for i,c in enumerate(Bp.crossings) if c.label==ci]
        if len(idx)!=1: continue
        try:
            iso=Bp.exterior().is_isometric_to(E0)
        except Exception: iso='?'
        M=twisted(Bp,idx[0],fam,k,h)
        if len(M.link_components)!=1: continue
        K2=snappy.Link(M.PD_code()); K2.simplify('global'); X=K2.exterior()
        try: ident=str(X.identify())
        except Exception: ident='?'
        g=K2.knot_floer_homology()['seifert_genus']
        key=(iso,ident,g)
        if key not in seen:
            seen[key]=(Sset,cut,flip,sig); print('B\'~K:',iso,'| J\':',ident,'genus',g,'| tangle',Sset,'flip',flip,'sig',sig,flush=True)
            if iso is True and 'K11n42' in ident:
                json.dump(dict(knot=name,B_mut_pd=Bp.PD_code(),ci=idx[0],fam=fam,k=k,h=h,J_pd=M.PD_code()),open(f'KT_{task}.json','w')); print('*** BAND TO KINOSHITA-TERASAKA FOUND',flush=True)
