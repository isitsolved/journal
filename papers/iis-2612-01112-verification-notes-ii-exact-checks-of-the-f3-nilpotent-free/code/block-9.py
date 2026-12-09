import numpy as np, itertools
rng=np.random.default_rng(0)
def h(x,k):
    # complete homogeneous symmetric polynomial via generating function recursion
    n=len(x); H=np.zeros(k+1); H[0]=1
    for xi in x:
        for j in range(1,k+1): H[j]+=xi*H[j-1]
    return H[k]
def f(x,l,r): return (h(x,l+r)/h(x,l))**(1/r)
worst=1e9
for trial in range(60000):
    n=rng.integers(1,7); l=int(rng.integers(0,6)); r=int(rng.integers(1,6))
    sc=rng.choice([1,1e-3,1e3],size=2)
    x=rng.exponential(size=n)*sc[0]; y=rng.exponential(size=n)*sc[1]
    if rng.random()<0.3: x[rng.random(n)<0.5]=0
    if rng.random()<0.3: y[rng.random(n)<0.5]=0
    if x.sum()==0 or y.sum()==0: continue
    s=(f(x,l,r)+f(y,l,r)-f(x+y,l,r))/(f(x,l,r)+f(y,l,r))
    if s<worst: worst=s; w=(n,l,r,x,y)
print('min relative slack f(x)+f(y)-f(x+y):',worst); print(w[:3])
