"""Alexander polynomial from a diagram: Wirtinger presentation + Fox calculus, signs from spherogram."""
import sympy as sp, snappy
t=sp.symbols('t')
def alex_diagram(L):
    # arcs: walk components via crossing strands; spherogram gives PD in same crossing order as L.crossings
    pd=L.PD_code(); n=len(pd)
    par={}
    def f(x):
        par.setdefault(x,x)
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    for (a,b,c,d) in pd: par[f(b)]=f(d)   # over strand is one arc
    # under strand: a (in) and c (out) are different arcs; edges labels else connect through
    arcs=sorted(set(f(x) for X in pd for x in X)); idx={a:i for i,a in enumerate(arcs)}
    assert len(arcs)==n, (len(arcs),n)
    M=sp.zeros(n,n)
    for r,((a,b,c,d),C) in enumerate(zip(pd,L.crossings)):
        k,i,j=idx[f(b)],idx[f(a)],idx[f(c)]
        if C.sign==1: M[r,k]+=1-t; M[r,i]+=t; M[r,j]+=-1
        else:         M[r,k]+=t-1; M[r,i]+=1; M[r,j]+=-t
    m=M[1:,1:]
    p=sp.Poly(sp.expand(m.det(method='berkowitz')),t)
    cs=p.all_coeffs()[::-1]
    while cs and cs[0]==0: cs.pop(0)
    if cs and cs[0]<0: cs=[-x for x in cs]
    return tuple(int(x) for x in cs)
