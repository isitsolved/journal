import itertools, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
cols={1:['ABC','DEF','GHI'],2:['ADG','BEH','CFI'],3:['AEI','BFG','CDH'],4:['AFH','BDI','CEG']}
tri=[(c,t) for c in cols for t in cols[c]]
# sanity: each pair of K9 in exactly one triangle
pairs={}
for c,t in tri:
    for a,b in itertools.combinations(t,2): pairs.setdefault(frozenset((a,b)),[]).append(c)
assert len(pairs)==36 and all(len(v)==1 for v in pairs.values())
def sizes(n):
    w,s=divmod(n-118,3)
    return {'A':4+s,'B':32+w,'C':17,'D':1,'E':1,'F':4,'G':1,'H':35+w,'I':23+w}
internal={'A':3,'B':2,'C':1,'D':3,'E':3,'F':3,'G':3,'H':3,'I':4}
def feasible(choice,sz):
    # variables x[p,X] for X in triangle of path p
    var=[(p,X) for p,(c,t) in enumerate(choice) for X in t]
    idx={v:i for i,v in enumerate(var)}; nv=len(var)
    A=[];lb=[];ub=[]
    for X in 'ABCDEFGHI':
        row=np.zeros(nv)
        for (p,Y),i in idx.items():
            if Y==X: row[i]=1
        A.append(row);lb.append(sz[X]);ub.append(sz[X])
    for p,(c,t) in enumerate(choice):
        for X in t:
            if internal[X]!=c:
                row=np.zeros(nv); row[idx[(p,X)]]=1
                for Y in t:
                    if Y!=X: row[idx[(p,Y)]]-=1
                A.append(row);lb.append(-np.inf);ub.append(1)
    r=milp(np.zeros(nv),constraints=LinearConstraint(np.array(A),lb,ub),integrality=np.ones(nv),bounds=Bounds(0,np.inf))
    return r.status==0
for n in [118,119,120,121,150]:
    sz=sizes(n); found=None; checked=0
    for k in range(1,5):
        for choice in itertools.combinations_with_replacement(tri,k):
            if set(''.join(t for c,t in choice))!=set('ABCDEFGHI'): continue
            checked+=1
            if feasible(choice,sz): found=choice;break
        if found: break
    print('n',n,'covering choices checked',checked,'partition into <=4 mono paths:',found)
# control: 5 paths should be possible
sz=sizes(118); ok5=None
for choice in itertools.combinations_with_replacement(tri,5):
    if set(''.join(t for c,t in choice))!=set('ABCDEFGHI'): continue
    if feasible(choice,sz): ok5=choice;break
print('5-path partition exists at n=118:',ok5)
bad=[]
import time; t0=time.time()
for n in range(118,401):
    sz=sizes(n)
    for k in range(1,5):
        hit=False
        for choice in itertools.combinations_with_replacement(tri,k):
            if set(''.join(t for c,t in choice))!=set('ABCDEFGHI'): continue
            if feasible(choice,sz): bad.append((n,choice)); hit=True; break
        if hit: break
print('n=118..400: counterexamples to the claim:',bad,'time',round(time.time()-t0))
