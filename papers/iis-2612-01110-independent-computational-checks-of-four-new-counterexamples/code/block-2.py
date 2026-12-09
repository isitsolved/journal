import itertools, networkx as nx
t=2
A=[('a',i) for i in range(t)];B=[('b',i) for i in range(t)];C=[('c',i) for i in range(t)]
X=[('x',a,b,c) for a in range(t) for b in range(t) for c in range(t)]
V=A+B+C+X; G=nx.Graph(); G.add_nodes_from(V)
col={}
def add(u,v,c): G.add_edge(u,v); col[frozenset((u,v))]=c
fresh=itertools.count()
for P,Q in [(A,B),(A,C),(B,C)]:
    for u in P:
        for v in Q: add(u,v,('R',u[1],v[1]) if (P,Q)==(A,B) else ('f',next(fresh)))
for x,y in itertools.combinations(X,2): add(x,y,('f',next(fresh)))
for x in X:
    for u in A+B+C:
        if u[0]=='c' and False: pass
        add(x,u,('R',x[1],x[2]) if (u[0]=='c' and u[1]==x[3]) else ('f',next(fresh)))
k=t**3+2
def rainbow(S): 
    cs=[col[frozenset(e)] for e in itertools.combinations(S,2)]; return len(set(cs))==len(cs)
def has_rainbow(H,m,avoid=None):
    for cl in nx.enumerate_all_cliques(H):
        if len(cl)==m and rainbow(cl) and (avoid is None or all(col[frozenset(e)]!=avoid for e in itertools.combinations(cl,2))): return True
        if len(cl)>m: break
    return False
print('V',len(V),'k',k)
print('P1 no rainbow K_{k+1}:', not has_rainbow(G,k+1))
print('P2:', all(has_rainbow(G.subgraph([u for u in V if u!=v]),k) for v in V))
print('P3:', all(has_rainbow(G,k,c) for c in set(col.values())))
