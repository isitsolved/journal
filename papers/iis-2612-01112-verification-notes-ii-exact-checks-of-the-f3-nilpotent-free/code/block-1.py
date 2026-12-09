import numpy as np, itertools, random
q=3
M=np.array(list(itertools.product(range(3),repeat=9)),dtype=np.int64).reshape(-1,3,3)  # all 19683 matrices, index = base-3 number
def charpoly(A):
    # x^3 - t x^2 + c2 x - d (mod 3)
    t=np.trace(A,axis1=1,axis2=2)%3
    c2=(A[:,0,0]*A[:,1,1]-A[:,0,1]*A[:,1,0]+A[:,0,0]*A[:,2,2]-A[:,0,2]*A[:,2,0]+A[:,1,1]*A[:,2,2]-A[:,1,2]*A[:,2,1])%3
    d=np.round(np.linalg.det(A)).astype(np.int64)%3
    return t,c2,d
t,c2,d=charpoly(M)
# split over F3 iff p(x)=x^3 - t x^2 + c2 x - d has all roots in F3 with multiplicity: check factorization by testing roots
def splits(t,c2,d):
    # polynomial coefficients [1,-t,c2,-d]
    p=[1,(-t)%3,c2%3,(-d)%3]
    roots=0; cur=p
    for _ in range(3):
        found=False
        for r in range(3):
            # evaluate
            v=0
            for c in cur: v=(v*r+c)%3
            if v==0:
                # synthetic division
                new=[cur[0]]
                for c in cur[1:-1]: new.append((new[-1]*r+c)%3)
                cur=new; roots+=1; found=True; break
        if not found: break
    return roots==3
S=np.array([splits(a,b,c) for a,b,c in zip(t,c2,d)])
nilp=np.array([np.all(np.linalg.matrix_power(A,3)%3==0) for A in M])
print('nilpotent count',nilp.sum(),' split count',S.sum(),' nonsplit fraction among nonzero',(~S).sum()/19682)
np.save('tri_chk/split.npy',S); np.save('tri_chk/nilp.npy',nilp)
