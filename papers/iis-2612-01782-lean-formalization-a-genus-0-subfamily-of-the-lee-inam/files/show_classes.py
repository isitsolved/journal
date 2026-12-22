# Print the 2-descent images (X-e1, X-e2) mod squares over Q(m) for family A, in readable form.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sympy as sp
from verify_rank4 import m, k, setup, sqclass, Q
kA=-(m**2+21)/(m**2+119)
a,b,c=setup(kA)
e=(sp.factor(-b*c),sp.factor(-a*c),sp.factor(-a*b))
def show(cl):
    parts=[]
    for t in sorted(cl,key=str):
        if t[0]=='const': parts.append(str(t[1]))
        else: parts.append('('+str(sp.Poly(list(t[1]),m).as_expr())+')')
    return '*'.join(parts) if parts else '1'
pts=[('P',sp.Integer(0)),('R',Q(3,40)/(3*k+1)),('S1',-1/(2*(4*k+1))),('S2',-1/(10*(3*k+1)))]
for nm,xv in pts:
    xv=sp.together(xv.subs(k,kA)); X=sp.factor(a*b*c*xv)
    c1=sqclass(sp.factor(X-e[0]),m); c2=sqclass(sp.factor(X-e[1]),m)
    print(f'{nm:3s}: X-e1 ~ {show(c1):45s} X-e2 ~ {show(c2)}')
for nm,i in (('T1',0),('T2',1)):
    X=e[i]
    out=[]
    for j in (0,1):
        d=sp.factor(X-e[j])
        if d==0:
            o=[x for x in range(3) if x!=j]
            d=sp.factor((e[j]-e[o[0]])*(e[j]-e[o[1]]))
        out.append(show(sqclass(d,m)))
    print(f'{nm:3s}: X-e1 ~ {out[0]:45s} X-e2 ~ {out[1]}')
