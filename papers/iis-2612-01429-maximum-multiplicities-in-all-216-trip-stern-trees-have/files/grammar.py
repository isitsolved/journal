"""Strict frontier certificates for all winning words. Standard library only."""
from rules import step
from itertools import product
import re
F=('e','13','23')
G=('e','23','e')
root=(1,1,1)
K='0100110011'
X='0011'
Z=['','011','0110011']
T=['','001','0011001']
A6=[K+X*r for r in range(3)]
A8=['100','1100']
R=[(1000,y,z) for y in (1406,1410) for z in (1318,1323)]
lo=[1000,2677,10032];hi=[1000,2690,10069]
def run(f,v,w):
    for b in w:v=step(f,v,int(b))
    return v
def box(v):
    x,y,z=v
    return x>0 and 1406*x<=1000*y<=1410*x and 1318*x<=1000*z<=1323*x
def cone(v):
    x,y,z=v
    return x==y and 4*z<=3*x<=5*z and z>0
def check_cones():
    seeds=[run(F,root,z+K) for z in Z]
    for i,x in enumerate(seeds):
        assert box(x)
        for j,y in enumerate(seeds):
            assert all(lo[j]*a<=hi[i]*b for a,b in zip(x,y))
    for p in (X*r+K for r in range(3)):
        for v in R:assert box(run(F,v,p))
    for v in [root,(4,4,3),(5,5,3)]:
        for p in A8:assert cone(run(G,v,p))
def dom(i,u,j,v):
    a,b=(1,1) if i==j else (hi[i],lo[j])
    for x,y in zip(u,v):
        if a*x>=b*y:return False
    return True
def flat(v,c):
    return tuple(v[k+c] for k in range(0,len(v),3) for _ in range(3))
def prune(f,inputs,ages,prefixes,limit,window=None):
    V=[];sizes=[];tails=[]
    for n in range(limit+1):
        U=[(i,w+str(b),sum((step(f,v[k:k+3],b) for k in range(0,len(v),3)),()))
           for i,w,v in V for b in (0,1)]
        if n in ages:U.append((ages.index(n),'',sum(inputs,())))
        V=[]
        for i,w,u in sorted(U,key=lambda t:-sum(t[2])*lo[t[0]]):
            if not any(dom(i,u,j,v) for j,s,v in V):V.append((i,w,u))
        sizes.append(len(V))
        if window is not None and window<=n<limit:
            # One fixed coordinate of a competitor must beat all three on every ray.
            rivals=[(j,flat(v,c)) for j,s,v in V for c in range(3)]
            keep=[(i,w) for i,w,u in V if not any(dom(i,u,j,v) for j,v in rivals)]
            assert keep
            for i,w in keep:
                if f==F:
                    assert re.fullmatch('(?:0011){0,2}(?:01(?:0011){2,4})*01(?:001|0011001)?0[01]',w),(n,i,w)
                else:
                    assert re.fullmatch('(?:100|1100)*1{1,2}[01]',w),(n,i,w)
                tails.append([n,i,w])
    assert V and all(any(w.startswith(p) for p in prefixes) for i,w,u in V)
    return dict(widths=sizes,tails=tails,final=[[i,w] for i,w,u in V])
def certify():
    check_cones()
    cases=[(F,[root],[0],[z+K for z in Z],39),
           (F,R,[0,3,7],[X*r+K for r in range(3)],61,43),
           (G,[root],[0],A8,11),
           (G,[(4,4,3),(5,5,3)],[0],A8,19,15)]
    return [prune(*row) for row in cases]
if __name__=='__main__':
    for d in certify():print(len(d['widths'])-1,max(d['widths']),len(d['final']),len(d['tails']))

