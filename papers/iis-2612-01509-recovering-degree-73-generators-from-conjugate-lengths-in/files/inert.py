"""Python 3.11+. All lists of integer coefficients are in ascending order."""
from math import factorial, isqrt, comb
from fractions import Fraction as Q
import json,sys
from pathlib import Path
assert __debug__

def mul(x,y):
    z=0
    while y:
        if y&1:z ^= x
        y>>=1
        x=(x<<1) ^ (11 if x>=4 else 0)
    return z

def recover(raw):
    v=raw['right']
    assert len(v)==54 and any(v) and all(0<=x<8 for x in v)
    ans={}
    for m in raw['columns']:
        p,k=m['p'],m['k']
        cols=m['columns']
        assert len(cols)==54 and all(0<=i<1<<54 for i in cols)
        y=[0]*54
        for c,x in zip(cols,v):
            for i in range(54):
                if c>>i&1:y[i]^=x
        lam,=[s for s in range(8)if all(mul(s,x)==z for x,z in zip(v,y))]
        assert (p,k) not in ans
        ans[p,k]=lam
    pp=[p for p in range(3,252,2) if p!=157 and all(p%d for d in range(2,isqrt(p)+1))]
    assert len(ans)==104 and len(pp)==52
    assert (ans[3,1],ans[3,2],ans[7,1],ans[7,2])==(0,2,5,0)
    result={}
    for p in pp:
        a,b=ans[p,1],ans[p,2]
        result[p]=not any(mul(mul(x^a,x)^b,x)==1 for x in range(8))
    return result

def bound(a,b):
    # Projected Blichfeldt inequality, upper bound for T2 inclusive of trace cost
    # pi > 3.14159.
    D=2**a*157**b
    base=(Q(200000,314159)**72)*(factorial(37)**2)*Q(D,73)
    def ok(t):return t>18 and (t-Q(36**2,73))**72>base
    l,r=0,1
    while not ok(r):r*=2
    while r-l>1:
        m=(l+r)//2
        if ok(m):r=m
        else:l=m
    assert ok(r) and not ok(r-1)
    return r

def disc_max(p):
    def cost(e):
        v=0
        x=e
        while x%p==0:x//=p;v+=1
        return e-1+v*e
    d=[0]
    for n in range(1,74):d.append(max(d[n-e]+cost(e) for e in range(1,n+1)))
    return d[-1]

def cyclic():
    # Period generator for the subgroup of order 4 in (Z/293)*, via Newton identities
    i=next(i for i in range(293) if (i*i+1)%293==0)
    H=[1,-1,i,-i];v=[1]+[0]*292; sums=[]; coeff=[1]
    for k in range(1,74):
        v=[sum(v[(j-h)%293] for h in H) for j in range(293)]
        t=293*v[0]-sum(v)
        assert t%4==0
        sums.append(t//4)
        val=-sum(x*y for x,y in zip(coeff,sums[::-1]))
        assert val%k==0
        coeff.append(val//k)
    return coeff[::-1]

def irred(f,p):
    # Degree 73 is prime. Test X^(p^73)=X and exclude a fixed root.
    assert len(f)==74 and f[-1]==1
    a=[c%p for c in f[:-1]]
    def ev(t):
        v=1
        for c in reversed(a):v=(v*t+c)%p
        return v
    if any(ev(t)==0 for t in range(p)):return False
    # Kronecker substitution with each convolution digit bounded by 73*(p-1)^2
    width=((73*(p-1)**2).bit_length()+7)//8
    enc=lambda g:int.from_bytes(b''.join(c.to_bytes(width,'little')for c in g),'little')
    def prod(x,y):
        v=(x*y).to_bytes(145*width,'little')
        r=[int.from_bytes(v[j:j+width],'little')for j in range(0,len(v),width)]
        for j in range(144,72,-1):
            c=r[j]%p
            if c:
                for k,rk in enumerate(a):r[j-73+k]-=c*rk
        return enc([c%p for c in r[:73]])
    x=enc([0,1]);y=1
    for bit in bin(p**73)[2:]:
        y=prod(y,y)
        if bit=='1':y=prod(y,x)
    return y==x

def test(f,bits):
    for p,b in bits.items():
        if irred(f,p)!=b:return p
    return None

if __name__=='__main__':
    if not __debug__:raise SystemExit('enable assertions')
    bits=recover(json.loads(Path('inputs.json').read_text()))
    print('positive tests',sum(bits.values()),[p for p in bits if bits[p]])
    print('negative tests',len(bits)-sum(bits.values()),[p for p in bits if not bits[p]])
    print('CRT fraction',float(__import__('math').prod(Q(p**73-p,73*p**73) if flag else 1-Q(p**73-p,73*p**73) for p,flag in bits.items())))
    assert (disc_max(2),disc_max(157))==(478,72)
    for a,b in [(478,72),(478,52),(240,52)]:
        T=bound(a,b)
        print('exponents',a,b,'T2 <',T,'|norm| <=',isqrt(T**73//73**73))
    F=cyclic()
    assert irred(F,3) and pow(3,4,293)!=1
    j=test(F,bits)
    assert j and irred(F,j)==(pow(j,4,293)!=1)
    print('cyclic control, first mismatch',j)
    if len(sys.argv)>1:
        f=json.loads(Path(sys.argv[1]).read_text())
        assert len(f)==74 and f[-1]==1 and all(type(x)==int for x in f)
        p=test(f,bits)
        print('mismatch at '+str(p) if p else 'all 52 match (necessary only)')
