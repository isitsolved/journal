"""Jacobians over finite fields and the local tangent at 11. Run next to rank.py."""
from rank import C, val, trim, rem, gcf, gcd, product
def remainder(g,u,p):
    g=list(g)
    while len(g)>=len(u):
        a=g[-1]
        if a:
            for j in range(len(u)-1):g[j-len(u)]=(g[j-len(u)]-a*u[j])%p
        g.pop()
    while g and not g[-1]:g.pop()
    return g
def symbol(u,g,p):
    # quadratic character of Res(u,g); u monic
    c=1
    while True:
        n=len(u)-1
        g=remainder(g,u,p)
        if not g:return 0
        m=len(g)-1
        b=g[-1]
        if n%2:
            if m%2:c=-c
            c=c*b%p
        if not m:break
        inv=pow(b,-1,p)
        u,g=[x*inv%p for x in g],u
    return 1 if pow(c,(p-1)//2,p)==1 else -1
def order(G,p):
    g=(len(G)-2)//2
    f=[t%p for t in G]
    assert f[-1] and len(G)%2==0
    a=[1]
    for n in range(1,g+1):
        a.append(sum(symbol(u+(1,),f,p) for u in product(range(p),repeat=n)))
    N=sum((1+p**(g-i))*x for i,x in enumerate(a[:-1]))+a[-1]
    return a,N

def add(a,b,p,s=1):
    v=[0]*max(len(a),len(b))
    for j,k in enumerate(a):v[j]+=k
    for j,k in enumerate(b):v[j]+=k*s
    return trim(v,p)
def mul(a,b,p):
    v=[0]*(len(a)+len(b))
    for j,x in enumerate(a):
        for k,y in enumerate(b):v[j+k]+=x*y
    return trim(v,p)
def div(a,b,p):
    v=[]
    while len(a)>=len(b):
        t=a[-1]*pow(b[-1],-1,p)%p
        v.append(t)
        for j,k in enumerate(b):a[j-len(b)]-=t*k
        a.pop()
    assert not any(t%p for t in a)
    return v[::-1]
def step(u,v,a,b,p):
    # add point (a,b), generic or cancelling
    t=val(u,a)%p
    if t:
        c=(b-val(v,a))*pow(t,-1,p)%p
    elif (val(v,a)+b)%p==0:
        u=div(u,[-a,1],p)
        return u,rem(v,u,p)
    else:
        W=div(add(C,mul(v,v,p),p,-1),u[:],p)
        c=val(W,a)*pow(2*b,-1,p)%p
    V=add(v,u,p,c)
    U=mul(u,[-a,1],p)
    if len(U)<=4:return U,V
    A=div(add(C,mul(V,V,p),p,-1),U,p)
    u=mul(A,[pow(A[-1],-1,p)],p)
    return u,rem([-j for j in V],u,p)
def cycle(a,b,p):
    u,v=[1],[]
    T=[]
    while True:
        T.append((u,v))
        u,v=step(u[:],v[:],a,b,p)
        if len(u)==1:return T

def main():
    for p,N in [(5,276),(11,1320),(13,2650),(17,5148),(23,13695)]:
        a,r=order(C,p)
        print('prime',p,'zeta coefficients',a,'Jacobian',r)
        assert r==N
    assert gcd(gcd(2650,5148),13695)==1
    assert 13695%13 and 13695%17 and 2650%23
    for p,n in [(5,138),(11,11),(13,2650)]:
        T=cycle(0,3,p)
        assert len(T)==n
        print('order of D at',p,n)
        if p==11:
            assert [i for i,(u,v) in enumerate(T) if len(u)<=2]==[0,1,10]
    # Lift 5D and 6D to modulus 11 squared.
    u,v=[1],[]
    for i in range(6):
        u,v=step(u[:],v[:],0,3,121)
        if i==4:
            assert u==[101,82,78,1] and v==[71,115,15]
            u5=u[:]
    assert u==[79,82,100,1] and v==[72,6,84]
    d=[(s-t)//11 for s,t in zip(u,u5)]
    assert d==[-2,0,2,0]
    u=trim(u,11)
    v=trim(v,11)
    assert len(gcf(u,v,11))==len(gcf(u,[5,2,3],11))==1
    q=[8,5,10]
    assert rem(mul(q,v,11),u,11)==trim(d,11)
    w=[(rem(mul(q,[0]*k+[1],11),u,11)+[0]*3)[2] for k in range(3)]
    assert w==[10,6,7]
    print('Direction of 11D up to scale',w)
if __name__=='__main__':main()

