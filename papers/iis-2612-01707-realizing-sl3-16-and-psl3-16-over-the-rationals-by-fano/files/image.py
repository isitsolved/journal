"""Run python3 -B image.py in the directory containing model71.gp."""
from pathlib import Path
from itertools import product
from math import gcd
from fractions import Fraction
if not __debug__:
    raise RuntimeError("Enable assertions")
# Rows are coefficients of 1, z, z^2, y. Entries give the coefficients
# of 88 P0 in ascending powers of x. Check against the GP file below.
def row(*args):
    return [int(Fraction(a)*88) for a in args]
rows=[
 row("-150903/11","-63693/4",3563,"-15981/8",-77,77,0,1),
 row("-54907146/11","-7327215/2",595154,-136906,-7007,5929,0,0),
 row(-117661005,"-473258709/4",41544503,"60718889/8",0,0,0,0),
 row("-84015792/11",-4148928,2333772,"713097/2",0,0,0,0)]
def check_input():
    # Read arithmetic only, using a restricted polynomial parser.
    import ast
    text=Path(__file__).with_name("model71.gp").read_text(encoding="utf-8")
    expr=ast.parse('('+text.split('P0=')[1].split(';')[0].replace('^','**')+')',mode='eval').body
    def parse(t):
        if isinstance(t,ast.Name):
            assert t.id in ('x','z','y')
            return {tuple(int(v==t.id) for v in ('x','z','y')):Fraction(1)}
        if isinstance(t,ast.Constant):
            return {(0,0,0):Fraction(t.value)}
        a,b=parse(t.left),parse(t.right)
        if isinstance(t.op,ast.Pow):
            assert list(b)==[(0,0,0)] and len(a)==1
            (m,v),=a.items()
            n=int(b[0,0,0])
            return {tuple(n*i for i in m):v**n}
        if isinstance(t.op,ast.Div):
            assert list(b)==[(0,0,0)]
            return {m:v/b[0,0,0] for m,v in a.items()}
        if isinstance(t.op,ast.Mult):
            c={}
            for m,u in a.items():
                for h,v in b.items():
                    k=tuple(i+j for i,j in zip(m,h))
                    c[k]=c.get(k,0)+u*v
            return c
        assert isinstance(t.op,(ast.Add,ast.Sub))
        for m,v in b.items():
            a[m]=a.get(m,0)+(v if isinstance(t.op,ast.Add) else -v)
        return a
    assert parse(expr)=={(i,j,k):Fraction(a,88) for r,(j,k) in zip(rows,[(0,0),(1,0),(2,0),(0,1)]) for i,a in enumerate(r) if a}
def field(p,n):
    # Find a monic polynomial for which multiplication by T cycles
    # through all p^n-1 nonzero vectors. This also proves it is a field.
    q=p**n
    vectors=[tuple(i//(p**j)%p for j in range(n)) for i in range(q)]
    def code(v):return sum(x*p**j for j,x in enumerate(v))
    for c in vectors[1:]:
        a=1;L=[-1]*q;E=[]
        while a and L[a]<0:
            L[a]=len(E);E.append(a)
            v=vectors[a]
            a=code((x+y*v[-1])%p for x,y in zip((0,)+v,c))
        if a==1 and len(E)==q-1:break
    else:raise ValueError()
    E*=2
    def mul(i,j):return E[L[i]+L[j]] if i and j else 0
    def inv(i):
        assert i
        return E[q-1-L[i]]
    zech=[code(((vectors[i][0]+1)%p,)+vectors[i][1:]) for i in E]
    def add(i,j):
        if not i or not j:return i or j
        return mul(i,zech[L[j]-L[i]])
    neg=[mul(i,p-1) for i in range(q)]
    return add,mul,inv,neg
def counts(p,n):
    q=p**n
    add,mul,inv,neg=field(p,n)
    def sub(i,j):return add(i,neg[j])
    def trim(v):
        while v and not v[-1]:v.pop()
        return v
    def monic(v):
        a=inv(v[-1])
        return [mul(a,x) for x in v]
    def rem(v,w):
        v=v[:]
        while len(v)>=len(w):
            a=v.pop()
            if a:
                k=len(v)+1-len(w)
                for j,b in enumerate(w[:-1]):v[k+j]=sub(v[k+j],mul(a,b))
        return trim(v)
    def gd(f,g):
        while g:f,g=g,rem(f,monic(g))
        return len(f)-1
    def roots(f):
        f=monic(f)
        assert gd(f,trim([mul(i,a) for i,a in enumerate(f) if i]))==0
        def prod(a,b):
            v=[0]*(len(a)+len(b)-1)
            for i,s in enumerate(a):
                for j,t in enumerate(b):v[i+j]=add(v[i+j],mul(s,t))
            return rem(v,f)
        r=[1]
        for bit in bin(q)[2:]:
            r=prod(r,r)
            if bit=='1':r=prod(r,[0,1])
        r+=[0,0];r[1]=sub(r[1],1)
        return gd(f,trim(r))
    # E' in coordinates X and h=(2Y-1)/2.
    def plus(P,Q):
        if P is None:return Q
        if Q is None:return P
        x,y=P;u,v=Q
        if x==u:
            if add(y,v)==0:return None
            m=mul(sub(sub(mul(3,mul(x,x)),add(x,x)),10),inv(add(y,y)))
        else:m=mul(sub(y,v),inv(sub(x,u)))
        w=sub(add(mul(m,m),1),add(x,u))
        return w,sub(mul(m,sub(x,w)),y)
    def multiple(P,k):
        R=None
        while k:
            if k&1:R=plus(R,P)
            P=plus(P,P);k//=2
        return R
    squares=[[] for i in range(q)]
    for i in range(q):squares[mul(i,i)].append(i)
    pts=[None]
    for x in range(q):
        f=sub(mul(x,sub(mul(x,sub(x,1)),10)),20%p)
        pts.extend((x,h) for h in squares[add(f,inv(4))])
    N=len(pts)
    N1={13:10,17:20,59:55}[p]
    assert N=={13:[10,180,2290],17:[20,320,4820],59:[55,3575]}[p][n-1]
    assert N1%5==0 and N1%25
    def frob(x):
        a=1
        for _ in range(p):a=mul(a,x)
        return a
    def trace(P):
        if P is None or n==1:return P
        s=Q=P
        for _ in range(1,n):
            Q=tuple(map(frob,Q))
            s=plus(s,Q)
        assert s is None or all(x<p for x in s)
        return s
    D=(5,mul((-11)%p,inv(2)))
    assert D in pts and multiple(D,5) is None
    tags={multiple(D,i*(N1//5)):i for i in range(5)}
    assert len(tags)==5
    R=[[a%p for a in r] for r in rows]
    hist=[0]*5
    for P in pts:
        j=tags[multiple(trace(P),N1//5)]
        if P is None:
            v=roots(R[0])
        elif P==D:
            v=3+len(squares[2])
        else:
            x,h=P
            b=sub(mul(12,x),71%p)
            if b==0:
                B=[add(i,mul(k,add(h,h))) for i,k in zip(R[2][:4],R[3])]
                C=[mul(B[3],inv(88%p)),5929%p,1]
                assert C[0]
                v=roots(B)+roots(C)
            else:
                z=inv(b);z2=mul(z,z);y=mul(add(h,h),z2)
                v=roots([add(add(a,mul(z,b)),add(mul(z2,c),mul(y,d))) for a,b,c,d in zip(*R)])
        hist[j]+=v
    return hist
def times(a,b):
    v=[0]*5
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            v[(i+j)%5]+=x*y
    return [x-v[4] for x in v[:4]]
def red(v):return sum((a%2)<<i for i,a in enumerate(v))
def unpack(n):return [(n>>i)&1 for i in range(4)]
m=[[red(times(unpack(i),unpack(j))) for j in range(16)] for i in range(16)]
def power(i,n):
    t=1
    for _ in range(n%15):t=m[t][i]
    return t
def coeffs(rows):
    c=[[1,0,0,0]]
    for n in range(1,len(rows)+1):
        ts=[times(c[n-j],rows[j-1]) for j in range(1,n+1)]
        assert all(sum(t)%n==0 for t in zip(*ts))
        c.append([sum(t)//n for t in zip(*ts)])
    return tuple(map(red,c))
def dual(f):
    return [m[power(f[-1],-4)][power(x,4)] for x in f[::-1]]
def poly(f,g):
    v=[0]*(len(f)+len(g)-1)
    for i,a in enumerate(f):
        for j,b in enumerate(g):v[i+j]^=m[a][b]
    return tuple(v)
def root(f,r):
    a=0
    for c in f:a=m[a][r]^c
    return a==0
# euler factors at closed points of degrees 1, 2 and (if needed) 3
def euler(hist):
    out=[1]+[0]*len(hist)
    for n,h in enumerate(hist,1):
        for j,k in enumerate(h):
            if n>1:k-=hist[0][j*pow(n,-1,5)%5]
            assert k>=0 and k%n==0
            for _ in range(k//n):
                for i in range(n,len(out)):
                    out[i]^=m[power(2,j)][out[i-n]]
    return tuple(out)

def projorder(f):
    _,a,b,c=f
    # In characteristic two, a repeated root would satisfy X^2=b, c=ab
    assert m[a][b]!=c
    x,y,z=1,0,0
    for i in range(1,274):
        x,y,z=m[c][z],x^m[b][z],y^m[a][z]
        if y==z==0:return i
    raise AssertionError()

def check(p,h):
    cs=euler(h)
    assert cs==coeffs(h)
    possible=[]
    for a,b,d in product(range(16),range(16),range(1,16)):
        if p==59 and power(d,5)!=1:continue # after proving the determinant condition
        f=[1,a,b,d]
        if poly(f,dual(f))[:len(cs)]==cs:possible.append(f)
    print(p,h,cs,possible,flush=True)
    assert possible=={
        13:[[1,4,10,2],[1,9,15,2]],
        17:[[1,12,6,2],[1,14,7,2]],
        59:[[1,1,13,2],[1,5,2,2]]}[p]
    assert dual(possible[0])==possible[1]
    for f in possible:
        assert power(f[3],5)==1
        assert sum(root(f,r) for r in range(16))==int(p==59)
        assert projorder(f)==(85 if p==59 else 91)

def sylow():
    order=16**3*(16**3-1)*(16**2-1)//3
    assert order==1425715200
    def allowed(h,r,Ns):
        return any(h%t==0 and (h//t)%r==1 for t in Ns)
    small=[h for h in range(91*85,order+1,91*85)
           if order%h==0 and allowed(h,91,(91,273))]
    print("Sylow 7 and 13:",small)
    assert small==[116025,348075,2227680,475238400,1425715200]
    assert [h for h in small if allowed(h,17,(85,170))]==[order]

if __name__=="__main__":
    check_input()
    for p in (13,17):check(p,[counts(p,n) for n in (1,2,3)])
    assert 13%7==6 and pow(13,2,9)!=1
    assert 17%9==8 and pow(17,2,7)!=1
    check(59,[counts(59,n) for n in (1,2)])
    sylow()
    print("PASS")
