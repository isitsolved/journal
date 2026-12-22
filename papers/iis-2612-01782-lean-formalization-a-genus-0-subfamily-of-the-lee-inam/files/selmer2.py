"""
Exact 2-Selmer rank of Y^2=(X-e1)(X-e2)(X-e3), e_i distinct integers, via complete 2-descent.
Sel^(2) = {(d1,d2) in Q(S,2)^2 : loc_v(d1,d2) in phi_v(E(Q_v)) for all v in S u {inf}},
where phi(X,Y) = (X-e1, X-e2) mod squares (with the usual rule at 2-torsion points).
Local images are generated from 2-torsion and sampled local points until they reach the
known size |E(Q_v)/2E(Q_v)| = 4 (v odd), 8 (v=2), 2 (v=inf); hence they are exact.
Returns s = dim Sel^(2) - 2, an upper bound for rank E(Q).
All arithmetic is with Python integers / Fractions.
"""
from fractions import Fraction as F
from math import gcd
import itertools, random

def factor_small(n):
    n=abs(n); fs={}
    d=2
    while d*d<=n:
        while n%d==0:
            fs[d]=fs.get(d,0)+1; n//=d
        d+=1 if d==2 else 2
    if n>1: fs[n]=fs.get(n,0)+1
    return fs

def vp(n,p):
    v=0
    while n%p==0: n//=p; v+=1
    return v

def local_class(q, p):
    """class of nonzero rational q in Q_p*/Q_p*^2 as a tuple of bits."""
    q=F(q)
    if p==0:  # real place
        return (1 if q<0 else 0,)
    num,den=q.numerator,q.denominator
    v=vp(abs(num),p)-vp(den,p)
    u_num=num//p**vp(abs(num),p); u_den=den//p**vp(den,p)
    if p==2:
        u=(u_num*u_den)%8   # u_num/u_den ~ u_num*u_den mod squares (den odd => den^2 = 1 mod 8)
        return (v%2, 1 if u%4==3 else 0, 1 if u%8 in (5,7) else 0)
    else:
        u=(u_num*u_den)%p
        leg=pow(u,(p-1)//2,p)
        return (v%2, 0 if leg==1 else 1)

def is_local_square(q,p):
    return q!=0 and not any(local_class(q,p))

class Curve:
    def __init__(self,e):
        self.e=[F(x) for x in e]
        e1,e2,e3=self.e
        assert len({e1,e2,e3})==3
    def f(self,X):
        e1,e2,e3=self.e
        return (X-e1)*(X-e2)*(X-e3)
    def phi(self,X):
        e1,e2,e3=self.e
        out=[]
        for ei,ej,el in ((e1,e2,e3),(e2,e1,e3)):
            d=X-ei
            out.append(d if d!=0 else (ei-ej)*(ei-el))
        return out

def span_size(vecs):
    piv=[]
    for v in vecs:
        w=v
        for p in piv: w=min(w,w^p)
        if w: piv.append(w)
    return piv

def tobits(t):
    r=0
    for i,b in enumerate(t): r|=b<<i
    return r

def local_image(C,p,maxtries=200000,seed=1):
    """returns list of pivot vectors (ints) spanning phi_p(E(Q_p)) in V_p^2."""
    nb = 1 if p==0 else (3 if p==2 else 2)
    target = 1 if p==0 else (3 if p==2 else 2)   # log2 of size
    def enc(pair):
        return tobits(local_class(pair[0],p)) | (tobits(local_class(pair[1],p))<<nb)
    piv=[]
    def add(pair):
        nonlocal piv
        w=enc(pair)
        for q in piv: w=min(w,w^q)
        if w: piv.append(w)
    for ei in C.e:
        add(C.phi(ei))
    rnd=random.Random(seed)
    tries=0
    while len(piv)<target and tries<maxtries:
        tries+=1
        if p==0:
            X=F(rnd.randint(-10**6,10**6),rnd.randint(1,1000))
        else:
            j=rnd.randint(-6,6)
            X=F(rnd.randint(-10**6,10**6))*F(p)**j + F(rnd.choice([0,1,-1]))*C.e[rnd.randint(0,2)]
            if rnd.random()<0.5:
                X=C.e[rnd.randint(0,2)]+F(rnd.randint(-10**4,10**4))*F(p)**rnd.randint(-4,12)
        fx=C.f(X)
        if fx==0: continue
        if p==0:
            if fx>0: add(C.phi(X))
        elif is_local_square(fx,p):
            add(C.phi(X))
    assert len(piv)==target, ('local image incomplete',p,len(piv),target)
    return piv, nb

def selmer_rank(e):
    C=Curve(e)
    e1,e2,e3=C.e
    disc=int((e1-e2)*(e1-e3)*(e2-e3))
    S=sorted(set([2])|set(factor_small(disc).keys()))
    places=[0]+S
    # basis of Q(S,2): -1 and primes in S
    gens=[-1]+S
    n=len(gens)
    # Global vector space V = Q(S,2)^2, dimension 2n. Build map to sum over places of V_p^2 / W_p.
    rows=[]  # for each basis vector of V, its image in concatenated quotient coordinates
    locdata=[]
    for p in places:
        piv,nb=local_image(C,p)
        locdata.append((p,piv,nb))
    def reduce(w,piv):
        # reduce modulo span of piv (in echelon-ish form via min trick)
        # build proper echelon basis
        for q in piv: w=min(w,w^q)
        return w
    # make echelon bases
    ech=[]
    for p,piv,nb in locdata:
        basis=[]
        for v in piv:
            w=v
            for q in basis: w=min(w,w^q)
            if w: basis.append(w)
        basis.sort(reverse=True)
        # full reduction: ensure min trick works -> use standard Gaussian with leading bits
        eb=[]
        for v in basis:
            w=v
            for q in eb:
                if w ^ q < w: w ^= q
            if w:
                eb.append(w); eb.sort(reverse=True)
        ech.append((p,eb,nb))
    def red_full(w,eb):
        changed=True
        while changed:
            changed=False
            for q in eb:
                hb=q.bit_length()-1
                if (w>>hb)&1:
                    w^=q; changed=True
        return w
    # recompute eb as reduced row echelon with distinct leading bits
    ech2=[]
    for p,eb,nb in ech:
        rr=[]
        for v in eb:
            w=red_full(v,rr)
            if w:
                rr.append(w)
                rr.sort(key=lambda z:-z.bit_length())
        ech2.append((p,rr,nb))
    # map each basis vector
    def image(vec_bits):
        # vec_bits: tuple (d1,d2) as rationals
        out=[]
        for p,rr,nb in ech2:
            w=tobits(local_class(vec_bits[0],p)) | (tobits(local_class(vec_bits[1],p))<<nb)
            out.append(red_full(w,rr))
        return out
    # The quotient map is linear; we evaluate on all basis elements then do F2 kernel computation.
    # Because red_full is a linear projection only if rr is in RREF w.r.t. leading bits — it is.
    basisV=[]
    for i,g in enumerate(gens):
        basisV.append((F(g),F(1)))
    for i,g in enumerate(gens):
        basisV.append((F(1),F(g)))
    # concatenate coordinates
    widths=[2*nb for p,rr,nb in ech2]
    def concat(parts):
        r=0; sh=0
        for w,wd in zip(parts,widths):
            r|=w<<sh; sh+=wd
        return r
    imgs=[concat(image(bv)) for bv in basisV]
    # kernel dimension = dim V - rank(imgs)
    piv=[]
    for v in imgs:
        w=v
        for q in sorted(piv,key=lambda z:-z.bit_length()):
            if (w>>(q.bit_length()-1))&1: w^=q
        if w: piv.append(w)
    dimSel=2*n-len(piv)
    return dimSel-2, S

if __name__=='__main__':
    # sanity: y^2 = x^3 - x  (e = 0,1,-1): rank 0, Sel rank 0
    print(selmer_rank([0,1,-1]))
    # y^2 = x(x-1)(x+3)? test a few
    print(selmer_rank([0,-1,-9]))
