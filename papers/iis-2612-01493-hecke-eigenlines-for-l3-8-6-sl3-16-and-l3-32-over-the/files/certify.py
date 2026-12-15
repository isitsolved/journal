"""Independent dual eigenspace and simultaneous matrix checks, using archived inputs."""
from rebuild import CHOICES
from factorline import extract,signature
import check,sys,json,math,hashlib
from pathlib import Path
from itertools import combinations
def rank(V):
    P={}
    for x in V:
        while x:
            k=x.bit_length()-1
            if k not in P:P[k]=x;break
            x^=P[k]
    return len(P)
def read(q):
    r=json.loads(Path(f'evidence/Py{q}.dat').read_bytes())
    lines=iter(Path(f'evidence/C{q}.dat').read_text(encoding='ascii').splitlines())
    level,num,n=map(int,next(lines).split())
    assert q==level==r['q'] and n==r['n'] and num==len(r['red'])
    half=q//2
    reps=[(0,0,1)]+[(0,i,1) for i in range(1,half+1) if i<=min(pow(i,-1,q),q-pow(i,-1,q))]
    reps+=[(1,b,c) for c in range(half+1) for b in range(c+1)]
    positions=dict(zip(reps,r['red'],strict=True))
    J=[positions[tuple(map(int,next(lines).split()))]for _ in range(n)]
    assert rank(J)==n and max(J)<1<<n
    A={};C={};count=0
    for p,t in zip(CHOICES[q],r['ops'],strict=True):
        assert p==t['p'] and len(t['cols'])==2
        for k,m in enumerate(t['cols'],1):
            a,b,*chunks,leaves=map(int,next(lines).split())
            assert (a,b)==(p,k) and len(chunks)==4*n and leaves>=n*(1+p+p*p)
            l=[sum(chunks[4*i+j]<<(64*j) for j in range(4)) for i in range(n)]
            assert len(m)==n and all(0<=x<1<<n for x in m+l)
            assert all(check.apply(m,x)==check.apply(J,y) for x,y in zip(J,l))
            count+=n
            A[p,k]=m;C[p,k]=l
    assert next(lines,None) is None
    for M,L in combinations(A.values(),2):
        assert all(check.apply(M,x)==check.apply(L,y)for x,y in zip(L,M))
    return A,C,count
def op(A,p):
    if p==19:return A[p,1]
    return [x^y for x,y in zip(A[p,1],A[p,2])]
def dual(C,p,f):
    """Solve (D^t - alpha) v = 0 by expanding each F_{2^d} entry into d bits."""
    d=f.bit_length()-1
    def times(a,b):
        z=0
        for i in range(d):
            if (b>>i)&1:z^=a
            a*=2
            if a>=1<<d:a^=f
        return z
    D=op(C,p);n=len(D)
    piv={}
    for j,c in enumerate(D):
        for i in range(d):
            row=c<<(n*i)
            for k in range(d):
                if (times(2,1<<k)>>i)&1:row^=1<<(j+k*n)
            while row:
                h=row.bit_length()-1
                if h not in piv:piv[h]=row;break
                row^=piv[h]
    assert len(piv)==(n-1)*d
    u=0
    for i in range(n*d):
        if i not in piv:
            if not u:u|=1<<i
        elif (piv[i]&u).bit_count()%2:u|=1<<i
    vec=[sum(((u>>(j+n*k))&1)<<k for k in range(d))for j in range(n)]
    h=next(i for i,x in enumerate(vec) if x)
    ans={}
    for key,M in C.items():
        w=[sum((((u>>(i*n))&m).bit_count()%2)<<i for i in range(d))for m in M]
        a=next(a for a in range(1<<d)if times(a,vec[h])==w[h])
        assert all(times(a,x)==y for x,y in zip(vec,w))
        ans[key]=a
    return ans
def fullorder(f,x):
    from beyond import pm
    t=1
    for i in range(1,1<<(f.bit_length()-1)):
        t=pm(check.product(t,x),f)[1]
        if t==1:return i
    raise ArithmeticError
def prove(q,A,C,p,f):
    D=op(A,p)
    sc,U=extract(D,[0]*len(D),f)
    assert sc(D)==2
    values={k:sc(v)for k,v in A.items()}
    assert values==dual(C,p,f)
    Q=1<<(f.bit_length()-1)
    out={}
    for ell in CHOICES[q]:
        a,b=values[ell,1],values[ell,2]
        roots,o,x,sep=signature(f,a,b)
        h=o*fullorder(f,x)
        if sep!='simple':
            assert len(roots)==2 and h==2*math.lcm(*(fullorder(f,z) for z in roots))
        out[ell]=dict(a=a,b=b,roots=roots,companion_projective=o,scalar=x,orders=[h] if sep=='simple' else [h//2,h])
    orders=[t['orders'][0] for t in out.values() if len(t['orders'])==1]
    assert Q*Q+Q+1 in orders and Q*Q-1 in orders
    return dict(level=q,field=Q,dimension=len(D),test=p,f=f,chi=check.charpoly(D),pairs=out)
def subgroups(q):
    A=q*q+q+1;B=q*q-1;G=A*B*q**3*(q-1);m=math.lcm(A,B);r=G//m
    R,S={8:(73,3),16:(91,17),32:(1057,33)}[q]
    poss=[]
    for j in range(1,r+1):
        if r%j:continue
        h=G//j
        for u in [1,3]:
            for v in [1,2]:
                na,a=divmod(h,u*A);nb,b=divmod(h,v*B)
                if a or b or na%R!=1 or nb%S!=1:continue
                if q==8 and na*72+nb*56>=h:continue
                poss.append((j,u,v))
    assert poss==[(1,3,2)]
    return poss
def audit():
    rows=[];cols=0
    for q,fs in zip(CHOICES,[[11],[11],[13],[13],[11,19],[61],[11]],strict=True):
        A,C,k=read(q);cols+=k
        for f in fs:
            r=prove(q,A,C,19 if q==593 else 3,f);rows.append(r)
            print(q,f,len(next(iter(A.values()))),k,'columns',[(l,z['a'],z['b'],z['orders'])for l,z in r['pairs'].items()],flush=True)
    for Q in (8,16,32):subgroups(Q)
    distinct=[]
    for a,b in combinations([r for r in rows if r['field']==8],2):
        x,y=a['pairs'],b['pairs']
        p=next(p for p in sorted(x.keys()&y.keys()) if set(x[p]['orders']).isdisjoint(y[p]['orders']))
        distinct.append([a['level'],b['level'],p])
    assert len(distinct)==15
    return (json.dumps(dict(columns=cols,lines=rows,distinct=distinct),indent=1)+'\n').encode()
def manifest():
    path=Path('SHA256SUMS')
    if not path.exists():return
    for row in path.read_text().splitlines():
        h,name=row.split('  ',1)
        if hashlib.sha256(Path(name).read_bytes()).hexdigest()!=h:raise ValueError(name)
if __name__=='__main__':
    if not __debug__:raise SystemExit('Run without -O')
    manifest()
    assert audit()==Path('certified.json').read_bytes()
    print('OK')
