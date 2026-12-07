import numpy as np, sys
from f9 import *
N=2048; LIM=int(sys.argv[1]) if len(sys.argv)>1 else 60; seed=int(sys.argv[2]) if len(sys.argv)>2 else 0
rng=np.random.default_rng(seed)
idx=np.arange(N)
pc=lambda v: np.array([bin(int(t)).count('1')&1 for t in np.ravel(v)]).reshape(np.shape(v))
Hm=np.array([[1]],dtype=np.int16)
while Hm.shape[0]<N: Hm=np.block([[Hm,Hm],[Hm,-Hm]])
def build(hi,a0):
    t9=tt(H[hi]); dot=pc(np.arange(512)&a0); g9=t9^dot
    f=np.zeros(N,dtype=np.int64)
    for y in range(4): f[y*512:(y+1)*512]=g9^((y&1)&(y>>1))
    return f
MARG=int(sys.argv[3]) if len(sys.argv)>3 else 4
def cost(w): e=np.maximum(np.abs(w)-(LIM-MARG),0); return int((e*e).sum())
t9=tt(H[seed%3]); w9=W(t9); a0s=np.where(np.abs(w9)==4)[0]
f=build(seed%3, int(rng.choice(a0s))); s=1-2*f; w=(Hm.astype(np.int64)@s)
assert abs(w[0])==8
# balance greedily: flip points with s==sign(w0), choosing min cost
while w[0]!=0:
    cand=np.where(s==np.sign(w[0]))[0]
    sub=rng.choice(cand,256,replace=False)
    nw=w[:,None]-2*Hm[:,sub]*s[sub][None,:]
    e=np.maximum(np.abs(nw)-LIM,0); c=(e*e).sum(0)
    x=sub[np.argmin(c)]; w=w-2*Hm[:,x]*s[x]; s[x]=-s[x]
cur=cost(w); T=float(sys.argv[4]) if len(sys.argv)>4 else 40.0; best=cur
for it in range(200000):
    # swap move: flip one +1 and one -1 point (keeps balance)
    p=rng.choice(np.where(s==1)[0],128); q=rng.choice(np.where(s==-1)[0],128)
    dp=-2*Hm[:,p]*s[p][None,:]          # change from flipping p
    dq=-2*Hm[:,q]*s[q][None,:]
    nw=w[:,None]+dp+dq
    e=np.maximum(np.abs(nw)-(LIM-MARG),0); c=(e*e).sum(0); k=np.argmin(c)
    if c[k]<=cur or rng.random()<np.exp((cur-c[k])/T):
        w=nw[:,k].copy(); s[p[k]]*=-1; s[q[k]]*=-1; cur=int(c[k])
    T=max(2.0,T*0.99997)
    if cur<best: best=cur
    if np.abs(w).max()<=LIM:
        f=(1-s)//2; wv=W(f); mx=int(np.abs(wv).max())
        print('FOUND seed',seed,'it',it,'W0',wv[0],'max',mx,'NL',1024-mx//2,flush=True)
        np.save(f'f11_{seed}.npy',f); sys.exit()
    if it%5000==0: print('it',it,'cost',cur,'best',best,'n>LIM',int((np.abs(w)>LIM).sum()),'T',round(T,2),flush=True)
print('fail seed',seed,'best',best)
