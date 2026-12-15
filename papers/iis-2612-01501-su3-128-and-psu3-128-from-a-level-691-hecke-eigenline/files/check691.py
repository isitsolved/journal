"""Standalone audit from the scalar modular-symbol presentation. No data inputs."""
from itertools import product, permutations
from math import gcd, prod
from collections import Counter
import sys
if not __debug__: raise SystemExit("Run without -O")
N=691
def plane(p):
    for x in range(p):
        for y in range(p):yield x,y,1
        yield x,1,0
    yield 1,0,0
inv=[0]+[pow(i,-1,N) for i in range(1,N)]
def normal(x,y,z):
    x,y,z=x%N,y%N,z%N
    t=inv[z or y or x]
    assert t
    return (t*x%N,t*y%N,t*z%N)
def quotient():
    reps=[]; idx={}
    for t in plane(N):
        if t in idx:continue
        j=len(reps);reps.append(t)
        for a,b,c in permutations(t):
            for i,k in product([1,-1],repeat=2):
                assert idx.setdefault(normal(a,i*b,k*c),j)==j
    assert len(idx)==N*N+N+1 and len(reps)==20185
    relations=set()
    for (a,b,c),i in idx.items():
        key=tuple(sorted((i,idx[normal(a+b,b,c)],idx[normal(a,a+b,c)])))
        relations.add(key)
    print('points, orbits, distinct sorted triples',len(idx),len(reps),len(relations),flush=True)
    # Row additions are recorded as straight-line substitutions. Eliminate
    # low incidence variables first. No saved basis or quotient is used.
    fans=[set()for _ in reps];rows=[]
    for a,b,c in sorted(relations):
        r={a}^{b}^{c}
        for j in r:fans[j].add(len(rows))
        rows.append(r)
    small=[[]for _ in range(6)]
    def queue(i):
        if rows[i]:small[min(5,len(rows[i]))].append(i)
    for i in range(len(rows)):queue(i)
    history=[];pending=set(range(len(reps)))
    while True:
        t=next((k for k in range(1,5)if small[k]),0)
        if not t:break
        i=small[t].pop()
        if len(rows[i])!=t:continue
        j=min(rows[i],key=lambda j:(len(fans[j]),j))
        r=rows[i].copy()
        history.append((j,r-{j}));pending.remove(j)
        for k in sorted(fans[j]):
            rows[k]^=r
            for v in r:fans[v].symmetric_difference_update([k])
            queue(k)
    rem=sorted(pending)
    col={v:1<<i for i,v in enumerate(rem)}
    piv={}
    for r in rows:
        mask=sum(col[v]for v in r)
        while mask:
            i=mask.bit_length()-1
            if i not in piv:piv[i]=mask;break
            mask^=piv[i]
    val={};basis=[]
    for i,j in enumerate(rem):
        if i not in piv:
            val[j]=1<<len(basis);basis.append(reps[j])
        else:
            x=piv[i]^(1<<i);y=0
            while x:
                k=x.bit_length()-1;y^=val[rem[k]];x^=1<<k
            val[j]=y
    for j,r in reversed(history):
        v=0
        for u in r:v^=val[u]
        val[j]=v
    assert all(val[a]^val[b]^val[c]==0 for a,b,c in relations)
    assert len(basis)==178 and len(val)==20185
    print('substitutions, residual rank, dimension',len(history),len(piv),len(basis),flush=True)
    return basis,lambda t:val[idx[normal(*t)]]
def det(A):
    a,b,c=A
    return sum(a[i]*(b[i-2]*c[i-1]-b[i-1]*c[i-2]) for i in range(3))
def row(x,A):return tuple(sum(u*v for u,v in zip(x,c))for c in zip(*A))
def inverse(A,p):
    # Gauss-Jordan on rows, independent of the subdivision step.
    m=[list(x)+[int(i==j)for j in range(3)] for i,x in enumerate(A)]
    for i in range(3):
        j=next(j for j in range(i,3)if m[j][i]%p)
        m[i],m[j]=m[j],m[i]
        h=pow(m[i][i],-1,p)
        m[i]=[x*h%p for x in m[i]]
        for k in range(3):
            if k!=i:m[k]=[(x-m[k][i]*y)%p for x,y in zip(m[k],m[i])]
    return [r[3:]for r in m]
def lattices(p,k):
    # Lift each line (k=2) or annihilator of a line (k=1) modulo p.
    for t in plane(p):
        j=max(i for i in range(3)if t[i]);A=[]
        for i in range(3):
            r=[0]*3
            if k==2:
                if i==j:r=list(t)
                else:r[i]=p
            else:
                if i==j:r[i]=p
                else:r[i]=1;r[j]=-t[i]
            A.append(r)
        assert det(A)==p**k
        yield A
def subdivide(A):
    d=abs(det(A))
    if d==1:yield A;return
    p=next(t for t in range(2,d+1) if d%t==0)
    # Search all small integer combinations until one is divisible by p.
    # This avoids adjugate columns. Divide common content before recursion.
    for u in plane(p):
        v=[x if 2*x<=p else x-p for x in u]
        w=[sum(x*y for x,y in zip(r,v))for r in A]
        if all(x%p==0 for x in w):break
    else:raise ArithmeticError
    g=gcd(*w)
    assert g>=p
    for i,x in enumerate(v):
        if x:
            B=[list(r) for r in A]
            for j in range(3):B[j][i]=w[j]//g
            assert 0<abs(det(B))<d
            yield from subdivide(B)
def matrix(p,k,basis,lookup):
    terms=set()
    for H in lattices(p,k):
        V=inverse(H,N)
        for U in subdivide(H):
            # H inverse times U, up to scale, acting on projective rows
            M=tuple(tuple(a%N for a in row(x,U))for x in V)
            terms.symmetric_difference_update([M])
    return [fold(lookup(row(x,M)) for M in terms)for x in basis]
def fold(ns):
    x=0
    for v in ns:x^=v
    return x
def test():
    B,F=quotient()
    D={}
    for p in (2,3,7,13):
        for k in (1,2):
            D[p,k]=matrix(p,k,B,F)
            print(p,k,len(D[p,k]),flush=True)
    return D
# Generate all nonzero elements from 1 by multiplication by x^2+x+1.
# A single orbit of length 16383 also proves the quotient is a field.
Q=128
size=Q*Q
def dbl(t):
    t*=2
    return t^26887 if t>=size else t
exp=[];log={};v=1
for i in range(size-1):
    assert v and v not in log
    exp.append(v);log[v]=i
    v=v^dbl(v)^dbl(dbl(v))
assert v==1
def mul(x,y):return exp[(log[x]+log[y])%(size-1)]if x and y else 0
def rec(x):return exp[-log[x]]
def dot(x,y):return fold(mul(a,b)for a,b in zip(x,y,strict=True))
def transpose(A):return list(zip(*A))
def eigen(M):
    # Gaussian elimination over the extension itself.
    n=len(M)
    rows=[[x^(2 if i==j else 0)for j,x in enumerate(r)]for i,r in enumerate(M)]
    piv=[]
    for j in range(n):
        k=len(piv)
        h=next((i for i in range(k,n)if rows[i][j]),None)
        if h is None:continue
        piv.append(j)
        rows[k],rows[h]=rows[h],rows[k]
        u=rec(rows[k][j])
        rows[k]=[mul(u,x)for x in rows[k]]
        for i in range(k+1,n):
            c=rows[i][j]
            if c:rows[i]=[x^mul(c,y)for x,y in zip(rows[i],rows[k])]
    assert len(piv)==n-1
    v=[0]*n
    v[next(iter(set(range(n))-set(piv)))]=1
    for j,row in reversed(list(zip(piv,rows[:-1]))):v[j]=dot(row,v)
    assert all(dot(row,v)==mul(2,x)for row,x in zip(M,v))
    return v
def check_orders(a,b,m,j,root_count):
    assert mul(a,b)!=1
    roots=[x for x in range(size) if mul(x,mul(x,x^a)^b)==1]
    assert len(roots)==root_count
    # Trace the companion action on e1, a cyclic vector. A return to
    # the initial line forces a scalar on all three cyclic basis vectors.
    x,y,z=1,0,0
    first=None
    for k in range(1,m+1):
        x,y,z=z,x^mul(z,b),y^mul(z,a)
        if not (y or z):
            if first is None:first=k
            if x==1:break
    assert (x,y,z)==(1,0,0) and k==m and first==j
    print('roots, linear and projective orders',roots,k,first)
def factors(n):
    d=2;out=Counter()
    while d*d<=n:
        while n%d==0:out[d]+=1;n//=d
        d+=1
    if n>1:out[n]+=1
    return out
def sylow():
    q=128;g=q**3*(q*q-1)*(q**3+1)
    A=q*q-q+1;B=q*q-1
    assert factors(A)=={3:1,5419:1} and factors(B)=={3:1,43:1,127:1}
    r=5419;s=127
    assert pow(q*q,3,r)==1 and q*q%r!=1
    assert gcd(q**3+1,q**4+q*q+1)==A
    assert (q-1)%s==0 and factors(g)[r]==factors(g)[s]==1
    # Use only the counts of order-r and order-s Sylow subgroups.
    # No element-count inequality is needed.
    a,b=zip(*factors(g).items())
    out=[];tried=0
    for ex in product(*(range(v+1)for v in b)):
        h=prod(p**e for p,e in zip(a,ex))
        if h%A or h%B:continue
        tried+=1
        for u,v in product((1,3),(1,2)):
            i,rem1=divmod(h,u*A);j,rem2=divmod(h,v*B)
            if rem1==rem2==0 and i%r==1 and j%s==1:out.append((h,u,v))
    print('candidate orders and survivors',tried,out)
    assert out==[(g,3,2)] and g==72053230349058048 and tried==132
def audit():
    D=test()
    Md=[[v>>i&1 for v in D[3,1]]for i in range(178)]
    w=eigen(Md);z=eigen(transpose(Md))
    assert dot(w,z)
    print('simple eigenvalue 2, left/right pairing',dot(w,z),flush=True)
    values={}
    for (p,k),op in D.items():
        v=[fold(w[i]for i,u in enumerate(op) if (u>>j)&1)for j in range(178)]
        a=v[w.index(1)]
        assert v==[mul(a,t)for t in w]
        assert [fold(z[i]for i in range(178)if u>>i&1)for u in op]==[mul(a,t)for t in z]
        values.setdefault(p,[]).append(a)
    print(values)
    assert values=={2:[12305,1834],3:[2,15151],7:[3296,11756],13:[9042,12601]}
    assert all(exp[log[a]*128%(size-1)]==b for a,b in values.values())
    assert mul(1834,1834)^12305==600
    for p,m,j,r in [(3,5419,5419,0),(7,16257,5419,0),(13,16383,5461,3)]:
        check_orders(*values[p],m,j,r)
    sylow()
    print('Level 691 verified')
if __name__=='__main__':audit()
