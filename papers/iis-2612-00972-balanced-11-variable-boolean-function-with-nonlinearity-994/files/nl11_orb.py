import numpy as np, sys, time
N=2048; n=11
cls=sys.argv[1]; seed=int(sys.argv[2]); LIM=60; MARG=int(sys.argv[3]); TLIM=float(sys.argv[4])
rng=np.random.default_rng(seed)
def rot(x,k,width):   # rotate low `width` bits by k
    m=(1<<width)-1; lo=x&m
    return ((lo<<k | lo>>(width-k))&m) | (x&~m)
gens={'rsbf':[lambda x: rot(x,1,11)],
      'rs10x2':[lambda x: rot(x,2,10)],          # rotation by 2 on first 10 vars, var 10 free
      'rs10':[lambda x: rot(x,1,10)]}[cls]
orb=-np.ones(N,dtype=int); reps=[]
for x in range(N):
    if orb[x]>=0: continue
    st=[x]; orb[x]=len(reps)
    while st:
        y=st.pop()
        for g in gens:
            z=g(y)
            if orb[z]<0: orb[z]=len(reps); st.append(z)
    reps.append(x)
K=len(reps)
Hm=np.array([[1]],dtype=np.int32)
while Hm.shape[0]<N: Hm=np.block([[Hm,Hm],[Hm,-Hm]])
M=np.zeros((N,K),dtype=np.int32)
for x in range(N): M[:,orb[x]]+=Hm[:,x]
size=np.bincount(orb)
print(cls,'orbits',K,flush=True)
def cost(w): 
    e=np.maximum(np.abs(w)-(LIM-MARG),0); return (e*e).sum(0)+ 4*w[0]**2 if w.ndim==1 else (e*e).sum(0)+4*w[0]**2
best_nl=0; t0=time.time(); restarts=0
while time.time()-t0<TLIM:
    s=rng.choice([-1,1],K)
    w=M@s; cur=cost(w); T=float(sys.argv[5]) if len(sys.argv)>5 else 2000.0
    for it in range(12000):
        if time.time()-t0>TLIM: break
        nw=w[:,None]-2*M*s[None,:]          # all single flips
        c=cost(nw)
        cand=rng.choice(K,24,replace=False)
        k=cand[np.argmin(c[cand])]
        if c[k]<=cur or rng.random()<np.exp((cur-c[k])/T):
            w=nw[:,k].copy(); s[k]=-s[k]; cur=c[k]
        T=max(5.0,T*0.999)
        if it%2000==0 and restarts==0: print("it",it,"cost",int(cur),"t",round(time.time()-t0,1),flush=True)
        if w[0]==0:
            mx=int(np.abs(w).max()); nl=1024-mx//2
            if nl>best_nl:
                best_nl=nl; print(f'{cls} seed{seed} r{restarts} it{it} balanced NL {nl}',flush=True)
                f=((1-s[orb])//2); np.save(f'best_{cls}_{seed}.npy',f)
                if nl>=994: print('FOUND',flush=True); sys.exit()
    restarts+=1
print('end',cls,seed,'best balanced NL',best_nl,'restarts',restarts)
