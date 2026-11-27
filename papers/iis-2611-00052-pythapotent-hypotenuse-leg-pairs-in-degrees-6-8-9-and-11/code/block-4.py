def enclosure(a,N,H):
    assert 4*(H-1)**2*104348**2 < N*33215**2
    assert N*33102**2 < 4*H**2*103993**2
    M=20*H; S=1<<100; K=1<<32
    def up(a,b): return -((-a)//b)
    def ex(n):
        v=S-up(S*n,(H-1)*K); w=up(S*H*K,H*K+n)
        for _ in range(32): v=v*v//S; w=up(w*w,S)
        return v,w
    cuts=[1]
    for end in (M+1,40*H+1):
        while cuts[-1]<end:
            l=cuts[-1]; cuts.append(min(end,l+1+l//8192))
    lo=0; hi=S>>40; L=U=0; r=cuts[-1]; emin,_=ex(r)
    for l in reversed(cuts[:-1]):
        prev=lo; em,ep=ex(l)
        lo+=(r-l)*emin//r; hi+=up((r-l)*ep,l)
        if l<=M:
            b=a[l:r]; p=int(b.sum(where=b>0,dtype=np.int64)); q=int(b.sum(where=b<0,dtype=np.int64))
            L+=p*prev//(r-1)+q*hi//l; U+=up(p*hi,l)+up(q*prev,r-1)
        r=l; emin=em
    err=up(4*S*H*H*3**20,M*8**20)
    return (2*L-err)//S,up(2*U+err,S)
for c,d,h,N,H,want in [(13,12,6,2512706474517486,7977945,(77,87)),(5,4,8,1568828579210,199347,(33,40)),(5,4,11,24017779770600410,24665310,(110,121))]:
    assert enclosure(coefficients(c,d,h,N,H),N,H)==want
