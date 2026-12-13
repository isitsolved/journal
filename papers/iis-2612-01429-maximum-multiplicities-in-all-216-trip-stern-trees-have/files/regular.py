"""Exact finite automata for 32 normalized rules. Standard library only."""
from paths import *
from fractions import Fraction
from itertools import combinations_with_replacement
def gather(f,N=80):
    name=maximum(*f)
    p={'A271485':2,'A271487':3,'A271489':3}.get(name,1)
    co={'A271485':(-1,1,2),'A271487':(1,2,2),'A271489':(1,1,2),'Padovan':(1,1,0),'Narayana':(1,0,1)}[name]
    vs=list(front(f,N))
    es=[cover_edges(f,a,b) for a,b in zip(vs,vs[1:])]
    ms=list(map(masks,vs))
    # Every child is covered. Every next representative must be reachable.
    for n in range(1,N-5*p):
        if not all(es[k]==es[k+p] and ms[k]==ms[k+p] for k in range(n,n+4*p)):continue
        def compare(x):
            if all(a==0 for a in x):return True
            return min(x)>0 and (co[0]>0 or x[0]<x[1]<x[2])
        good=True
        for k in range(n,n+p):
            levels=vs[k:k+4*p:p]
            if not all(len(a)==len(levels[0]) for a in levels):good=False;break
            for u,v,w,t in zip(*levels):
                if not all(sum(a*b for a,b in zip(co,y))==y[3] for y in zip(u,v,w,t)):good=False
            triples=[(vs[j],vs[j+1]) for j in range(k,k+3*p,p)]
            for j in range(len(vs[k+1])):
                if not any(all(child(f,A[i],b)==B[j] for A,B in triples)
                           for i in range(len(vs[k])) for b in (0,1)):good=False
            for i,edges in enumerate(es[k]):
                for b,(j,m) in enumerate(edges):
                    for d in range(3):
                        if not compare([B[j][d]-child(f,A[i],b)[d] for A,B in triples]):good=False
            for i in range(len(vs[k])):
                for d in range(3):
                    if not compare([max(map(max,A))-A[i][d] for A,B in triples]):good=False
        if good:return n,p,co,vs[:n+4*p],es[:n+p],ms[:n+p]
    raise ValueError(f)
def build(initial,out,delta):
    S=[initial];I={initial:0};A=[];E=[]
    for s in S:
        A.append(out(s));r=[]
        for b in range(2):
            t=delta(s,b)
            if t not in I:I[t]=len(S);S.append(t)
            r.append(I[t])
        E.append(r)
    return A,E
def fibdfa(f):
    # Three coordinates and the sums missing coordinate i, all tested for tightness.
    def delta(s,b):
        x,y=s
        # sum of two retained entries is strictly below f[n+2], even at n=0
        # missing retained entry means including the other retained entry
        u,v=(0,1) if b else (1,2)
        return perm(f[b],(0,0,y[1])),perm(f[b],(y[1]*x[v],y[1]*x[u],0))
    return build(((1,1,1),(1,1,1)),lambda s:sum(x<<i for i,x in enumerate(s[0])),delta)
def minimize(A,E):
    def label(S):
        d={}
        return [d.setdefault(x,len(d)) for x in S]
    c=label(A)
    while True:
        t=label([(c[i],c[l],c[r]) for i,(l,r) in enumerate(E)])
        if c==t:break
        c=t
    rep=[c.index(i) for i in range(max(c)+1)]
    return [A[i] for i in rep],[[c[j] for j in E[i]] for i in rep]
def dfa(f):
    if maximum(*f)=='Fibonacci':return minimize(*fibdfa(f))
    n,p,co,vs,es,ms=gather(f)
    def delta(s,b):
        k,i,u=s
        j,m=es[k][i][b]
        return (n if k+1==n+p else k+1,j,m&move(f,u,b))
    return minimize(*build((0,0,7),lambda s:ms[s[0]][s[1]]&s[2],delta))
def boolean(A,E):return minimize(list(map(bool,A)),E)
def cycles(A,E):
    found=[]
    def visit(path):
        for j in sorted(set(E[path[-1]])):
            if j==path[0]:found.append(path)
            if j>path[0] and j not in path:visit(path+[j])
    for i in range(len(E)):visit([i])
    assert max(Counter(i for path in found for i in path).values())==1
    return sorted(set(Fraction(sum(A[i] for i in path),len(path)) for path in found))
def trim(A,E):
    T={i for i,x in enumerate(A) if x}
    while True:
        S={i for i in T if any(j in T for j in E[i])}
        if S==T:return T
        T=S
def perfect(A,E):
    T=trim(A,E);ans=[]
    def dfs(v,w):
        i=v[-1]
        if i not in T:return
        if i in v[:-1]:
            j=v.index(i)
            assert all(sum(y in T for y in E[x])==1 for x in v[j:])
            ans.append(w[:j]+'('+w[j:]+')')
        else:
            for b,x in enumerate(E[i]):dfs(v+[x],w+str(b))
    dfs([0],'')
    return ans
def cover(A,E,K):
    # Ordered synchronous product, pruned by the requirement to hit at every step.
    T=[(0,)*K];I={T[0]:0};edges=[];words=list(product(range(2),repeat=K))
    for state in T:
        row=[]
        for w in words:
            u=tuple(E[i][b] for i,b in zip(state,w))
            if not any(A[i] for i in u):continue
            if u not in I:I[u]=len(T);T.append(u)
            row.append((I[u],w))
        edges.append(row)
    live=trim([True]*len(T),[[i for i,w in row] for row in edges])
    if not live:return []
    seen={};i=0;ss=['']*K
    while i not in seen:
        seen[i]=len(seen)
        i,w=next((j,w) for j,w in edges[i] if j in live)
        ss=[s+str(b) for s,b in zip(ss,w)]
    j=seen[i]
    return [s[:j]+'('+s[j:]+')' for s in ss]
def terminal(A,E):
    v={0}
    for _ in range(12):v={j for i in v for j in E[i]}
    u=v
    for _ in range(3):u={j for i in u for j in E[i]}
    assert u==v
    assert all(not A[j] and E[j]==[j,j] for i in v if A[i] for j in E[i])
def series(A,E,n):
    d=[1]+[0]*(len(A)-1)
    for i in range(n):
        yield sum(c for x,c in zip(A,d) if x),sum(x.bit_count()*c for x,c in zip(A,d))
        t=[0]*len(A)
        for c,(a,b) in zip(d,E):t[a]+=c;t[b]+=c
        d=t

def periods(A,E):
    # d successive zeros of the difference propagate by Cayley-Hamilton.
    d=len(A);S=list(series(A,E,4*d+1))
    for start in range(d+1):
        for p in range(1,d+1):
            if S[start:start+d]==S[start+p:start+p+d]:return S[:start],S[start:start+p]
    raise ValueError
if __name__=='__main__':
    for f in pairs:
        name=maximum(*f)
        if name in ('A271486','A271488'):continue
        A,E=dfa(f);a,e=boolean(A,E)
        rays=perfect(a,e)
        if name=='A271487':terminal(a,e)
        print(f,rays or (name!='A271487' and cover(a,e,2 if name=='A271485' else 3)),cycles(a,e),periods(A,E)[1])

