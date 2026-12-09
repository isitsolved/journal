from fractions import Fraction
from collections import deque, defaultdict
import sys
def build(Aa,Bb,center):
    # base: c=0; cycle i: c-A_i-B_i-D_i-E_i-c
    parts={}; idx=0; part_of=[]; clique_of=[]
    names=['c','A1','B1','D1','E1','A2','B2','D2','E2']
    sizes={'A1':[Aa],'E1':[Aa],'A2':[Aa],'E2':[Aa],'B1':[Bb],'D1':[Bb],'B2':[Bb],'D2':[Bb],'c':center}
    for nm in names:
        for ci,s in enumerate(sizes[nm]):
            for _ in range(s): part_of.append(nm); clique_of.append((nm,ci))
    base=set()
    for i in '12':
        cyc=['c','A'+i,'B'+i,'D'+i,'E'+i]
        for j in range(5): base.add(frozenset((cyc[j],cyc[(j+1)%5])))
    N=len(part_of)
    bypart=defaultdict(list); byclique=defaultdict(list)
    for v in range(N): bypart[part_of[v]].append(v); byclique[clique_of[v]].append(v)
    adj=[[] for _ in range(N)]
    for v in range(N):
        nb=list(u for u in byclique[clique_of[v]] if u!=v)
        for e in base:
            if part_of[v] in e:
                (o,)=tuple(e-{part_of[v]}); nb+=bypart[o]
        adj[v]=nb
    return N,adj,clique_of
def brandes_from(s,N,adj):
    S=[];P=[[] for _ in range(N)];sig=[0]*N;sig[s]=1;d=[-1]*N;d[s]=0;Q=deque([s])
    while Q:
        v=Q.popleft();S.append(v)
        for w in adj[v]:
            if d[w]<0: d[w]=d[v]+1;Q.append(w)
            if d[w]==d[v]+1: sig[w]+=sig[v];P[w].append(v)
    delta=[Fraction(0)]*N
    while S:
        w=S.pop()
        for v in P[w]: delta[v]+=Fraction(sig[v],sig[w])*(1+delta[w])
    return delta
def check(Aa,Bb,center):
    N,adj,cl=build(Aa,Bb,center)
    # orbit representatives under clique-permutation symmetry (vertices in same clique equivalent)
    reps=defaultdict(list)
    for v in range(N): reps[cl[v]].append(v)
    B=[Fraction(0)]*N
    for key,vs in reps.items():
        dl=brandes_from(vs[0],N,adj)
        # by symmetry swapping vs[0] with other members of its clique, sum over sources in this clique:
        # contribution to x outside the clique = len(vs)*dl[x]; to x inside the clique needs care: same by transposition symmetry
        for x in range(N):
            if x==vs[0]: continue
            B[x]+= dl[x]*len(vs) if x not in set(vs) else 0
        # for x in same clique as source: delta_s(x) summed over s!=x in clique = (len(vs)-1)*dl[y] for some y!=s in clique
        if len(vs)>1:
            y=vs[1]
            for x in vs: B[x]+=dl[y]*(len(vs)-1)
    B=[b/2 for b in B]
    vals=defaultdict(set)
    for v in range(N): vals[cl[v][0]].add(B[v])
    return N,dict(vals)
if __name__=='__main__':
    print(check(100,5,[604,8,4]+[1]*25))
    print(check(288,24,[1882,41,3,1,1]))
