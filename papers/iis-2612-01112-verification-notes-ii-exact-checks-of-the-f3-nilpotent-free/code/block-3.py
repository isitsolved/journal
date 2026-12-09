import numpy as np, itertools, random
nil=np.load('tri_chk/nilp.npy')
D=np.array(list(itertools.product(range(3),repeat=9)),dtype=np.int64); W=3**np.arange(8,-1,-1)
def span(basis):
    B=D[basis]; co=np.array(list(itertools.product(range(3),repeat=len(basis))))
    return ((co@B)%3)@W
rng=random.Random(5); cand=[i for i in range(1,19683) if not nil[i]]
def dfs(basis,depth):
    if len(basis)==5: return basis
    sp=span(basis) if basis else np.array([0])
    tries=rng.sample(cand,400)
    for v in tries:
        nb=basis+[v]; s=span(nb)
        if len(set(s.tolist()))==3**len(nb) and not nil[s[s!=0]].any():
            r=dfs(nb,depth+1)
            if r: return r
    return None
for attempt in range(50):
    r=dfs([],0)
    if r:
        s=span(r); print('5-dim nilpotent-free subspace found; basis:'); 
        for v in r: print(D[v].reshape(3,3).tolist())
        print('distinct elements',len(set(s.tolist())),'nilpotent nonzero elements',int(nil[s[s!=0]].sum())); break
