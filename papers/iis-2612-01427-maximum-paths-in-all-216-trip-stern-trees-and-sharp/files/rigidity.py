"""Two exact invariant polytopes and the rank obstructions. Python >= 3.10."""
from paths import child,maximum,mx
from fractions import Fraction
from itertools import combinations
BASIS=((1,0,0),(0,1,0),(0,0,1))
Y='01'+'0011'*3
X='1100'
WY=['', '0', '1', '00', '01', '001', '010', '011', '0100', '0101', '01001', '01010', '01011', '010010', '010011', '0100101', '0100110', '01001010', '01001011', '01001100', '01001101', '010011001', '010011010', '010011011', '0100110011', '01001100110', '010011001100', '010011001101', '0100110011001', '0100110011010', '0100110011011']
WX=['', '0', '1', '10', '11', '100', '110']
def run(f,v,w):
    for x in w:v=child(f,v,int(x))
    return v
def cross(u,v):
    a,b,c=u;x,y,z=v
    return b*z-c*y,c*x-a*z,a*y-b*x
def strict(upper,lower):
    # A nonempty section of this cone by sum(c)=1 would have a vertex.
    normals=[tuple(a-b for a,b in zip(upper,v)) for v in lower]+list(BASIS)
    for u,v in combinations(normals,2):
        a,b,c=cross(u,v)
        if a+b+c<0:a,b,c=-a,-b,-c
        if min(a,b,c)<0 or a+b+c==0:continue
        if all(a*x+b*y+c*z>=0 for x,y,z in normals):return False
    return True
def poly(f,P,W):
    p=len(P)
    assert all(w[:-1] in W for w in W+[P]) and P not in W
    assert len({(P*2)[i:i+p] for i in range(p)})==p
    C=list(zip(*(run(f,x,P) for x in BASIS)))
    assert C==([(26,15,41),(36,21,56),(35,20,56)] if P==Y else [(3,0,1),(2,1,1),(2,0,1)])
    D=10**30;B=D**p
    def poly_at(x):
        a=x**p
        return a**3-103*a*a*B+83*a*B**2-B**3 if P==Y else a*a-4*a*B+B**2
    l=138*D//100;r=140*D//100
    assert poly_at(l)<0<poly_at(r)
    while r-l>1:
        m=(r+l)//2
        if poly_at(m)<0:l=m
        else:r=m
    def vec(x):
        a=x**p
        if P==X:return B,B,a-3*B
        assert a>102*B
        return 840*B**2+41*(a-21*B)*B,1476*B**2+56*(a-26*B)*B,(a-26*B)*(a-21*B)-540*B**2
    def bound(w,sign):
        # sign = -1 lower, +1 upper. The common B or B^2 scale is immaterial.
        t=run(f,vec(l if sign<0 else r),w)
        return tuple(-sign*((-sign*y*D**len(w))//(r if sign<0 else l)**len(w)) for y in t)
    lower=[bound(w,-1) for w in W]
    cut=[w+b for w in W for b in '01' if w+b not in W and w+b!=P]
    for v in cut:assert strict(bound(v,1),lower),v
    print(P,len(W),'vertices,',len(cut),'strict transitions')
def rank(rows):
    pivots=[]
    for row in rows:
        u=list(map(Fraction,row))
        for i,v in pivots:
            if u[i]:u=[a-u[i]*b for a,b in zip(u,v)]
        for i,t in enumerate(u):
            if t:
                pivots.append((i,[x/t for x in u]));break
    return len(pivots)
def solution(V,W):
    # Cramer's rule on the first three rows, with full consistency checked above.
    a,b,c=V[:3]
    x,y,z=(r[-1] for r in W[:3])
    u,v,w=cross(b,c),cross(c,a),cross(a,b)
    d=sum(t*s for t,s in zip(a,u))
    assert d
    return tuple(Fraction(x*i+y*j+z*k,d) for i,j,k in zip(u,v,w))
def verify(f,P,L,bad):
    p=len(P);family=maximum(*f)
    assert L%p==0
    ms=[mx(family,L+i) for i in range(7*L+p)]
    hankel=[[ms[bad+(j+k)*L] for j in range(4)] for k in range(4)]
    assert rank(hankel)==4
    a=BASIS;rows=[]
    for i in range(4*L):
        rows.append(list(zip(*a)))
        a=[child(f,v,int(P[i%p])) for v in a]
    # At phase i after >=6 cycles coordinate c always attains the largest value.
    coords=[]
    for i in range(p):
        t=rows[i+6*p]
        coords.append([c for c in range(3) if all(x==max(col) for x,col in zip(t[c],zip(*t)))])
    print(f,'eventual peaks',coords)
    possible=set();edges=set()
    for r in range(p):
        ok={}
        for i in range(L):
            for c in coords[i%p][:1] or range(3):
                V=[rows[i+j*L][c] for j in range(4)]
                W=[v+(ms[i+r+j*L],) for j,v in enumerate(V)]
                if rank(V)==rank(W):
                    ok[i,c]=(V,W)
                    possible.add((r+i)%p)
        if P==Y:
            buckets={}
            for (i,c),(v,w) in ok.items():
                key=solution(v,w)
                assert buckets.setdefault(key,i%p)==i%p
            continue
        for ((i,c),(v,w)),((j,d),(x,y)) in combinations(ok.items(),2):
            if i%p!=j%p and rank(v+x)==rank(w+y):
                edges.add(tuple(sorted(((r+i)%p,(r+j)%p))))
    print(f,'possible absolute residues',sorted(possible),'possible pairs',sorted(edges))
    if P==Y:
        assert not edges and possible=={1,3,4,7,8,11,12}
    else:
        assert possible=={0,1,2} and edges=={(1,2)}
        for i,k in [(24,1),(28,2)]:
            x,y,z=[mx(family,i+8*j) for j in range(3)]
            assert Fraction(x-14*y+z,-12)==Fraction(-k,3)
        for j in range(3):
            n=L+2+4*j
            assert run(f,(1,1,1),(X*10)[:n])[2]==mx(family,n)
        assert max(run(f,(1,1,1),(X*10)[:25]))<mx(family,25)
    # Witness. With step L the 486 formula at phase 4 has only a single power.
    # For 488 the step-4 witnesses and m satisfy the same cubic there.
    for i,c in ([(4,0)] if P==Y else [(1,2),(2,1)]):
        for j in range(3):
            n=L+i+j*p
            ray=('' if P==Y else '100')+P*(n//p+2)
            assert run(f,(1,1,1),ray[:n])[c]==mx(family,n)
    print(f,'Hankel rank 4 at',L+bad,'step',L,'and witness checked')
if __name__=='__main__':
    assert __debug__
    for f,P,W,L,bad in [(('13','23'),Y,WY,168,6),(('23','e'),X,WX,24,3)]:
        poly(f,P,W)
        verify(f,P,L,bad)

