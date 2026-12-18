"""Rectangular sieve on inner and Tate parameters. No abscissa bound."""
from Elliptic import family,pencil,inner
from Height import pairs
from math import gcd,isqrt
from collections import Counter
if not __debug__:raise SystemExit('enable assertions')
def red(x,p):return x.numerator*pow(x.denominator,-1,p)%p
def local(p,t):
    if t in (0,1,None):return None
    a,b,d=map(lambda x:red(x,p),family(t)[:3])
    if not d:return None
    out={-64*a**3*pow(d,-1,p)%p}
    for r in range(p):
        f=(r**3+a*r+b)%p
        if pow(f,(p-1)//2,p)==p-1:continue
        k=(3*r*r+a)%p;q=(12*r*f-k*k)%p;u=8*f*f%p
        I=(32*k**3-108*u+36*q*k)**2+81*(4*k*k*q*q+4*q**3-108*u*u+72*q*k*u)
        P=3*q*q-36*k*u+4*k*k*q
        den=-729*1728*f*f*d*P**3%p
        if den:
            out.add(I**3*pow(den,-1,p)%p)
        elif I%p:out.add(None)
        else:return None
    return out
def block(p,T):
    vals=[pencil(inner(i,p),p) for i in [*range(p),None]]
    groups=[0]*(p+1)
    for k,(u,v) in enumerate(T):
        t=u*pow(v,-1,p)%p if v%p else p
        groups[t]|=1<<k
    cells={k:0 for k in set(vals)}
    for t,bits in enumerate(groups):
        if not bits:continue
        J=local(p,t if t<p else None)
        for k in cells:
            if J is None or k in J:cells[k]|=bits
    return [cells[k] for k in vals]
def run(U,V,maxP):
    T=list(pairs(V))
    full=(1<<len(T))-1
    print('T',len(T),flush=True)
    data=[]
    for p in range(11,maxP+1):
        if any(p%i==0 for i in range(2,isqrt(p)+1)):continue
        g=block(p,T)
        data.append((sum(x.bit_count()for x in g)/(p+1),p,g))
    data.sort()
    print('primes',[p for _,p,g in data],flush=True)
    cs=Counter();left=[];total=0
    for b in range(1,U+1):
        row=[(p,pow(b,-1,p) if b%p else None,g)for _,p,g in data]
        for a in range(-U,U+1):
            if (b==1 and abs(a)==1) or gcd(a,b)!=1:continue
            bits=full
            total+=1
            for p,k,g in row:
                bits&=g[a*k%p if k!=None else p]
                if not bits:
                    cs[p]+=1;break
            while bits:
                low=bits&-bits; bits-=low
                left.append(((a,b),T[low.bit_length()-1]))
    print('total s',total,'last obstruction',dict(cs),'survivors',len(left),left[:5])
    return left
if __name__=='__main__':
    import sys
    assert not run(*map(int,sys.argv[1:]))
