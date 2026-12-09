import numpy as np, itertools, time
S=np.load('tri_chk/split.npy'); good=~S          # nonsplit char poly; excludes 0
D=np.array(list(itertools.product(range(3),repeat=9)),dtype=np.int64)  # digits, index = base-3 number (first digit most significant)
W=3**np.arange(8,-1,-1)
def idx(d): return (d%3)@W
def trans(x):  # array T with T[y] = index of (y + x)
    return idx(D+D[x])
# orbit representatives of nonsplit matrices under conjugation: pick one per (charpoly) class
M=D.reshape(-1,3,3)
def cp(A):
    t=np.trace(A)%3
    c2=(A[0,0]*A[1,1]-A[0,1]*A[1,0]+A[0,0]*A[2,2]-A[0,2]*A[2,0]+A[1,1]*A[2,2]-A[1,2]*A[2,1])%3
    dd=int(round(np.linalg.det(A)))%3
    return (t,c2,dd)
reps={}
for i in np.nonzero(good)[0]:
    k=cp(M[i])
    if k not in reps: reps[k]=i
print('nonsplit char-poly classes:',len(reps))
t0=time.time(); found=None; pairs=0
for k,a in reps.items():
    Ta=trans(a); T2a=trans(idx(2*D[a]))
    # b with a+b, a+2b ... all nonsplit: span(a,b) nonzero = {±a, ±b, ±(a+b), ±(a-b)}; good is invariant under negation (char poly of -X splits iff X's does)
    cand_b=np.nonzero(good & good[Ta] & good[T2a])[0]
    for b in cand_b:
        pairs+=1
        span=[a,b,idx(D[a]+D[b]),idx(D[a]+2*D[b])]
        C=good.copy()
        for s in span:
            C&=good[trans(s)]; C&=good[trans(idx(2*D[s]))]
            if not C.any(): break
        if C.any():
            c=np.nonzero(C)[0][0]; found=(a,b,c); break
    if found: break
print('pairs examined',pairs,'time',round(time.time()-t0),'found 3-dim all-nonsplit Z:',found)
if found:
    for v in found: print(M[v])
