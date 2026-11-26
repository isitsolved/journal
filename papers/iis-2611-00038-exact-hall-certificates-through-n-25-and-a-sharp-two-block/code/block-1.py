from collections import deque
from itertools import combinations, pairwise
from math import factorial, prod

def level(n,k):
    return {sum(1<<(i-1) for i in t): factorial(n)//prod(
        factorial(v-u) for u,v in pairwise((0,)+t+(n,)))
        for t in combinations(range(1,n),k-1)}

def network(n,j):
    a,b=level(n,j),level(n,j+1)
    parents=[]
    for v in b:
        t=v; p=[]
        while t:
            bit=t&-t; p.append(v^bit); t-=bit
        parents.append(p)
    return a,b,parents

def normalized2(n):
    a,b,P=network(n,2); A,B=sum(a.values()),sum(b.values())
    s,t=-1,-2; g={i:{} for i in [s,t,*a,*b]}
    def edge(u,v,x): g[u][v]=x; g[v][u]=0
    for u in a: edge(s,u,a[u]*B)
    for v,ps in zip(b,P):
        for u in ps: edge(u,v,A*B)
        edge(v,t,b[v]*A)
    f=0
    while f<A*B:
        pred={s:s}; queue=deque([s])
        while queue and t not in pred:
            u=queue.popleft()
            for v,x in g[u].items():
                if x and v not in pred: pred[v]=u; queue.append(v)
        if t not in pred: return False
        v=t; d=A*B
        while v!=s: u=pred[v]; d=min(d,g[u][v]); v=u
        v=t
        while v!=s: u=pred[v]; g[u][v]-=d; g[v][u]+=d; v=u
        f+=d
    return True

def hall(n,j):
    a,b,P=network(n,j); keys=list(b); X=[[1]*j for _ in keys]
    A,B=sum(a.values()),sum(b.values())
    def rows():
        R=dict.fromkeys(a,0)
        for p,x in zip(P,X):
            for u,z in zip(p,x): R[u]+=z
        return R
    for _ in range(10):
        R=rows()
        for p,x in zip(P,X):
            for h,u in enumerate(p): x[h]=(x[h]*a[u]+R[u]-1)//R[u]
        C=list(map(sum,X))
        if A<=B and all(z<=b[v] for z,v in zip(C,keys)):
            return all(z>=a[u] for u,z in rows().items())
        for x,z,v in zip(X,C,keys):
            for h in range(j): x[h]=(x[h]*b[v]+z-1)//z
        if A>B and all(z<=a[u] for u,z in rows().items()):
            return all(sum(x)>=b[v] for x,v in zip(X,keys))
    return False

assert [sum(level(16,k).values()) for k in (11,12)]==[1155068769254400,1320663933388800]
assert all(3**n>2**n*(2+n%2)*2**(n//2) for n in (12,13))
assert all(normalized2(n) for n in range(3,12))
N=[1]+[0]*25
for n in range(1,26):
    N=[0]+[k*(N[k]+N[k-1]) for k in range(1,26)]
    p=N.index(max(N))
    assert all(N[k]<=N[k+1] for k in range(1,p))
    assert all(N[k]>=N[k+1] for k in range(p,n))
    for j in range(1,n):
        if 3*j>2*n and 39*j>28*n-36 and 11*j<8*n-2 and 18*j<13*n+5:
            assert hall(n,j)
            print(n,j,'OK')
