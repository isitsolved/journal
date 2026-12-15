"""Independent check on C columns. Requires only Python 3.11+."""
from pathlib import Path
import json
from itertools import combinations
if not __debug__: raise SystemExit("Disable Python optimization.")
def act(M,x):
    z=0
    while x:
        b=x & -x
        z ^= M[b.bit_length()-1]
        x-=b
    return z
def poly(M,a,x):
    z=0
    for bit in bin(a)[2:]:
        z=act(M,z) ^ (x if bit=='1' else 0)
    return z
def kernel(M):
    piv={}
    null=[]
    for i,y in enumerate(M):
        x=1<<i
        while y:
            j=y.bit_length()
            if j not in piv:
                piv[j]=x,y
                break
            u,v=piv[j]
            x^=u
            y^=v
        if not y:null.append(x)
    return null
def cdata(N,n):
    it=iter(Path('evidence/C%d.dat'%N).read_text().splitlines())
    a,_,b=map(int,next(it).split())
    assert (a,b)==(N,n)
    for i in range(n):next(it)
    ops={}
    for row in it:
        p,k,*v,_=map(int,row.split())
        assert len(v)==4*n
        ops[p,k]=[sum(t<<(64*j) for j,t in enumerate(v[i:i+4]))for i in range(0,len(v),4)]
    return ops
def product(x,y,f):
    z=0
    while y:
        if y&1:z^=x
        y>>=1
        x<<=1
        if x.bit_length()==f.bit_length():x^=f
    return z
def order(q,f,a,b):
    # Iterate the companion matrix on each basis vector until the identity.
    orig=((1,0,0),(0,1,0),(0,0,1))
    T=orig
    for m in range(1,q*q+q+2):
        T=tuple((z,x^product(z,b,f),y^product(z,a,f)) for x,y,z in T)
        if T==orig:
            if product(a,b,f)!=1:return [m]
            roots=[x for x in range(q) if product(x,product(x,x^a,f)^b,f)==1]
            assert len(roots)==2 and m%2==0 and m%4==2
            return [m//2,m]
    raise ValueError
rows=json.loads(Path('certified.json').read_bytes())['lines']
assert len(rows)==8
for r in rows:
    N,n,f,q,p=[r[k] for k in ('level','dimension','f','field','test')]
    assert N>4 and all(N%i for i in range(2,N))
    d=q.bit_length()-1
    assert 1<<d==q and f>>d==1
    assert all(len({product(x,y,f) for y in range(q)})==q for x in range(1,q))
    M=cdata(N,n)
    D=M[p,1] if p==19 else [x^y for x,y in zip(M[p,1],M[p,2])]
    F=[poly(D,f,1<<i) for i in range(n)]
    K=kernel(F)
    assert len(K)==len(kernel([act(F,x)for x in F]))==d
    found=[]
    for k,t in r['pairs'].items():
        for j,c in enumerate(('a','b'),1):
            v=next(h for h in range(q) if all(act(M[int(k),j],x)==poly(D,h,x)for x in K))
            assert v==t[c]
        o=order(q,f,t['a'],t['b'])
        assert o==t['orders']
        if len(o)==1:found+=o
    assert {q*q+q+1,q*q-1}<=set(found)
    print(N,q,'nullities',d,d,'all scalars and orders OK')
    if N==593:
        E=[x^y for x,y in zip(M[3,1],M[3,2])]
        B=[poly(E,11,1<<i) for i in range(n)]
        B2=[act(B,x)for x in B]
        assert len(kernel(B2))==len(kernel([act(B,x)for x in B2]))==6
for a,b in combinations([r for r in rows if r['field']==8],2):
    assert any(set(a['pairs'][p]['orders']).isdisjoint(b['pairs'][p]['orders']) for p in a['pairs'].keys()&b['pairs'].keys())
print("OK")
