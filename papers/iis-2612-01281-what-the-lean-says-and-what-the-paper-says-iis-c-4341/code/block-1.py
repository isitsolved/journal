from math import comb
from collections import defaultdict
A=[{}, {(1,0):1}, {(1,0):1}, {(0,1):1}]
P=[{(0,0):1}]
for n in range(1,41):
    p=defaultdict(int)
    for i in range(1,n+1):
        for (u,v),a in A[i].items():
            for (w,z),b in P[n-i].items():
                p[u+w,v+z]+=comb(n-1,i-1)*a*b
    P.append(dict(p))
    A.append({(u,v+1):c for (u,v),c in p.items()})
    def coeff(t):
        return {v:c for (u,v),c in A[-1].items() if u==n-t and c}
    if n>=2:
        assert coeff(2)==({1:3*comb(n,4)} if n>=4 else {})
        assert comb(comb(n,2),2)-3*comb(n,4)==3*comb(n,3)
    if n>=3:
        expect={1:15*comb(n,6),2:2**n-1-n-comb(n,2)}
        assert coeff(3)=={v:c for v,c in expect.items() if c}
        if n<=7:print(n, coeff(2),coeff(3))
print('All symbolic identities checked through n=40')
