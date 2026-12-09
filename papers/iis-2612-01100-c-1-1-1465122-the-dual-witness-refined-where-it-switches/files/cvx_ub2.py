import numpy as np, cvxpy as cp, sys, time, json
from ub import g_abs
Tmax=float(sys.argv[1]); dt=float(sys.argv[2]); X=float(sys.argv[3]); nx=int(sys.argv[4])
tk=np.arange(0,Tmax+dt/2,dt); K=len(tk)-1
x=np.concatenate([np.linspace(0,2,1000,endpoint=False),np.linspace(2,X,nx)])
a=np.pi-2j*np.pi*x[:,None]
E=np.exp(a*tk[None,:]); B=(E[:,1:]-E[:,:-1])
w=2/np.abs(1-2j*x)
c=cp.Variable(K); M=cp.Variable()
re=1-B.real@c; im=-B.imag@c
V=cp.abs(1+c[0])+cp.sum(cp.multiply(np.exp(np.pi*tk[1:-1]),cp.abs(cp.diff(c))))+np.exp(np.pi*tk[-1])*cp.abs(c[-1])
cons=[cp.abs(c)<=1, cp.multiply(w, cp.norm(cp.vstack([re,im]),2,axis=0))<=M, V<=M*X]
t0=time.time(); p=cp.Problem(cp.Minimize(M),cons); p.solve(solver='CLARABEL')
cv=np.clip(c.value,-1,1)
def fine_max(cv, xmax, n=400000, chunk=20000):
    best=(0,0)
    for s in range(0,n,chunk):
        xf=np.linspace(0,xmax,n)[s:s+chunk]; vf=g_abs(xf,tk,cv); i=vf.argmax()
        if vf[i]>best[0]: best=(vf[i],xf[i])
    return best
Vv=abs(1+cv[0])+np.sum(np.exp(np.pi*tk[1:-1])*np.abs(np.diff(cv)))+np.exp(np.pi*tk[-1])*abs(cv[-1])
fm=fine_max(cv,X,n=int(X*2000))
print(f'Tmax={Tmax} dt={dt} K={K} X={X} cvx={p.value:.8f} {p.status} fine-max(0..X)={fm[0]:.8f} at {fm[1]:.4f} V={Vv:.2f} tailbound={Vv/X:.4f} t={time.time()-t0:.0f}s',flush=True)
json.dump({'tk':tk.tolist(),'c':cv.tolist(),'val':p.value,'X':X},open(f'ub2_{Tmax}_{dt}_{X}.json','w'))
