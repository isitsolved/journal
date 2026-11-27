from fractions import Fraction as Q
from itertools import permutations
from math import prod
w=list(map(Q,['1/5','1/4','1/3','2/5','1/2','3/5']))
m=len(w); B=max(w)/min(w); h=Q(1,2)
for d in range(1,m+1):
    tab={}
    for order in permutations(range(m),d):
        p=prod(w[j] for j in order)*prod(1-h*w[j] for j in range(m) if j not in order)
        for i,j in enumerate(order):
            b=tab.setdefault(order[:i],{}); b[j]=b.get(j,0)+p
    assert all(max(b.values())<=2*B*min(b.values()) for b in tab.values())
for m in [7,8]:
    l,r=4,2; s=(m-l)//2; X=[(2*i,m+i,2*i+1) for i in range(r)]
    S=list(range(2*r,m)); Y=list(range(m+r,m+l))+S[:s]; S=S[s:]
    if (m-l)%2: X.append(tuple(S[:2])); S=S[2:]
    X += [(j,) for j in S]; N=len(X); assert len(Y)==N
    for v in permutations(Y):
        for pi in permutations(range(1,N)):
            pi=(0,)+pi; seq=[z for i in pi for z in (*X[i],v[i])]
            assert sorted(seq)==list(range(m+l))
            assert all(seq[(seq.index(v[i])+1)%len(seq)]==X[pi[(k+1)%N]][0] for k,i in enumerate(pi))
print('verified')
