"""Verify the septic order, principality, and the rank-one 2-descent. Python 3.10+."""
from math import gcd,isqrt,comb
from fractions import Fraction as Q
from itertools import product
assert __debug__
def det(M):
    n=len(M)
    M=[list(r) for r in M]
    sign=last=1
    for i in range(n):
        if M[i][i]==0:
            k=next((k for k in range(i+1,n) if M[k][i]),None)
            if k is None:return 0
            M[i],M[k]=M[k],M[i]
            sign*=-1
        for j in range(i+1,n):
            for k in range(i+1,n):
                M[j][k]=(M[j][k]*M[i][i]-M[j][i]*M[i][k])//last
        last=M[i][i]
    return sign*last
def disc(f):
    n=len(f)-1
    g=[x*i for i,x in enumerate(f)][1:]
    return (-1)**(n*(n-1)//2)*det([[0]*i+f[::-1]+[0]*(n-2-i) for i in range(n-1)]+[[0]*i+g[::-1]+[0]*(n-1-i) for i in range(n)])//f[-1]

def trim(a,p):
    a=[t%p for t in a]
    while a and not a[-1]:a.pop()
    return a
def rem(a,b,p):
    a=trim(a,p)
    while len(a)>=len(b):
        c=a[-1]*pow(b[-1],-1,p)%p
        for j,x in enumerate(b):a[j-len(b)]-=x*c
        a=trim(a,p)
    return a
def gcf(a,b,p):
    while b:a,b=b,rem(a,b,p)
    return a

def primes(x):
    return [t for t in range(2,x+1) if all(t%p for p in range(2,isqrt(t)+1))]

B=[72,-108,102,71,-156,108,-30,3]

M=[v*3**(6-i) for i,v in enumerate(B[:-1])]+[1]
n=7
E=[[int(i==j) for j in range(n)] for i in range(n)]
def transpose(X):return list(map(list,zip(*X)))
def lin(a,X):return [sum(c*d for c,d in zip(a,b)) for b in zip(*X)]
def mod(v,p):return [x%p for x in v]
def rref(X,p):
    k=0
    Y=[mod(r,p) for r in X]
    pivots=[]
    for j in range(len(X[0])):
        r=next((i for i in range(k,len(Y)) if Y[i][j]),None)
        if r is None:continue
        Y[r],Y[k]=Y[k],Y[r]
        t=pow(Y[k][j],-1,p)
        Y[k]=[(c*t)%p for c in Y[k]]
        for i in range(len(Y)):
            if i!=k and Y[i][j]:
                t=Y[i][j]
                Y[i]=[(a-t*b)%p for a,b in zip(Y[i],Y[k])]
        k+=1
        pivots.append(j)
    return Y[:k],pivots
def null(X,p):
    B,P=rref(X,p)
    return [[(int(i==j) if j not in P else -B[P.index(j)][i]%p)
            for j in range(len(X[0]))] for i in range(len(X[0])) if i not in P]
def integral(X):
    assert all(v==int(v) for v in X)
    return [int(v) for v in X]
def mul0(a,b):
    v=[0]*(2*n-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):v[i+j]+=x*y
    for i in reversed(range(n,2*n-1)):
        for j,c in enumerate(M[:-1]):v[i+j-n]-=v[i]*c
    return v[:n]
def inverse(X):
    A=[list(map(Q,v))+w for v,w in zip(X,E)]
    for j in range(n):
        k=next(i for i in range(j,n) if A[i][j])
        A[k],A[j]=A[j],A[k]
        c=A[j][j]
        A[j]=[Q(x)/c for x in A[j]]
        for i in range(n):
            if i!=j:
                t=A[i][j]
                A[i]=[x-t*y for x,y in zip(A[i],A[j])]
    return [r[n:] for r in A]
class Order:
    def __init__(self,T):
        self.T=T
        self.I=inverse(T)
        self.C=[[integral(lin(mul0(x,y),self.I)) for y in T]for x in T]
        self.e=integral(lin(E[0],self.I))
    def matrix(self,a):return [lin(a,M) for M in self.C]
    def mul(self,a,b):return lin(a,self.matrix(b))
    def pow(self,a,k,p):
        v=self.e
        while k:
            if k%2:v=mod(self.mul(v,a),p)
            a=mod(self.mul(a,a),p)
            k//=2
        return v
    def nil(self,p):
        k=p
        while k<n:k*=p
        return null(transpose([self.pow(a,k,p) for a in E]),p)
    def enlarge(self,p):
        N=self.nil(p)
        if not N:return None
        F=null(N,p)
        A=[]
        for x in N:
            P=[self.mul(x,y) for y in N]
            A.extend(transpose(P))
            for w in F:
                H=[sum(a*b for a,b in zip(r,w)) for r in P]
                assert all(t%p==0 for t in H)
                A.append([t//p for t in H])
        U=null(A,p)
        if not U:return None
        S,piv=rref([lin(x,N) for x in U],p)
        B=[r[:] for r in self.T]
        for x,i in zip(S,piv):
            B[i]=[Q(v,p) for v in lin(x,self.T)]
        return Order(B),len(piv)

T=[[1143072, 0, 0, 0, 0, 0, 0], [259524, -205092, -75843, 39420, -15228, 1824, -71], [1338444, -698868, -115749, 98820, -17172, 1224, -33], [-787320, 1127520, -51138, -117720, 42120, -4584, 166], [-901044, -337284, 288387, -65340, 1836, 408, -25], [-2883924, 1087668, 30375, -52812, 10476, -864, 27], [-2714796, 251748, 216405, -136836, 24948, -1848, 49]]
O=Order([[Q(v,1143072) for v in x]for x in T])
def norm(x):return det(O.matrix(x))
def projectors(p):
    # idempotents over Fp by joint eigenspaces of Frobenius-fixed subalgebra
    F=null(transpose([mod([u-v for u,v in zip(O.pow(a,p,p),a)],p) for a in E]),p)
    I=[E[0]]
    for x in F[1:]:
        J=[]
        for i in range(p):
            y=mod([a-i*b for a,b in zip(x,E[0])],p)
            y=mod([a-b for a,b in zip(E[0],O.pow(y,p-1,p))],p)
            for t in I:
                z=mod(O.mul(t,y),p)
                if any(z):J.append(z)
        I=J
        if len(I)==len(F):break
    assert len(I)==len(F)
    for z in I:
        D=len(rref(O.matrix(z),p)[0])
        F=len(rref([O.pow(row,256 if p==2 else p*p if p==3 else p,p) for row in O.matrix(z)],p)[0])
        yield z,D//F,F

def small():
    for x in product((0,-1,1),repeat=n):
        if next((k for k in x if k),0)>0:yield x

def prove():
    I={(5,None),(13,None)}
    factors={}
    for p in primes(211):
        if p in (2,3,7):continue
        if p<=13:factors[p]=[f for _,e,f in projectors(p)]
        for t in range(p):
            if sum(x*t**i for i,x in enumerate(M))%p==0:I.add((p,t))
    print(len(I),I,flush=True)
    return I
def rows(I,x):
    F=norm(x)
    A=abs(F)
    assert A
    R={}
    for p in [2,3,7]:
        while A%p==0:A//=p
    for p in sorted({p for p,t in I}):
        if A%p:continue
        k=0
        while A%p==0:k+=1;A//=p
        if p in (5,13):
            d={5:3,13:2}[p]
            if k!=d:return
            R[p,None]=1
            continue
        if p==11 and k>1:return
        hits=[]
        z=lin(x,T)
        for q,t in I:
            if q==p and sum(c*t**i for i,c in enumerate(z))%p==0:hits.append((q,t))
        if k!=len(hits):return
        for v in hits:R[v]=1
    if A==1 and R:return set(R)
def solve(I):
    done=set()
    out=[]
    R={}
    for x in small():
        r=rows(I,x)
        if r:R[x]=r
    for k in range(10):
        for x,S in R.items():
            left=S-done
            if len(left)==1:
                out.append((next(iter(left)),x))
                done.update(left)
    print('missing',I-done,flush=True)
    return out,done

bad=(2,3,7)
gen={2:[[1,1,1,0,0,1,0],E[1]],3:[[1,0,0,1,-1,-1,-1],[0,1,0,-1,1,1,0]],7:[[0,1,1,1,1,0,0]]}
def div(a,t):
    v=lin(a,inverse(O.matrix(t)))
    return integral(v) if all(x.denominator==1 for x in v) else None
gen[7].insert(0,[7]+[0]*6)
for i in range(4):gen[7][0]=div(gen[7][0],gen[7][1])
assert [abs(norm(x)) for p in bad for x in gen[p]]==[2,2,3,3,343,7]
def productof(elements):
    w=E[0]
    for x in elements:w=O.mul(w,x)
    return w

def prodmod(elements,m):
    w=E[0]
    for x in elements:w=mod(O.mul(w,x),m)
    return w
def normalize(x,p):
    r=[]
    for z in gen[p]:
        k=0
        while True:
            u=div(x,z)
            if u is None:break
            x=u;k+=1
        r.append(k%2)
    assert norm(x)%p
    return tuple(r),mod(x,8 if p==2 else p)
def units2():
    v=set()
    for a in product(range(2),repeat=n):
        if norm(a)%2==0:continue
        z=O.mul(a,a)
        # (a+2b)^2=z+4(ab+b²) mod 8
        for b in product(range(2),repeat=n):
            w=O.mul(b,[i+j for i,j in zip(a,b)])
            v.add(tuple((t+4*j)%8 for t,j in zip(z,w)))
    return v
squares=units2()

A=integral(lin([-6,1,0,0,0,0,0],O.I))
def kum(a,b=1):
    return O.mul(A,[3*b*(a*s-3*b*t)for s,t in zip(A,E[0])])
D=[-x for x in A]
def val(F,a,b=1):return sum(x*a**j*b**(len(F)-1-j)for j,x in enumerate(F))
C=[9,36,0,-108,69,720,1152,768]
def sq(v,p):
    while v%p==0:
        v//=p
        if v%p:return False
        v//=p
    return v%8==1 if p==2 else pow(v,(p-1)//2,p)==1

def main():
    # The septic, discriminant, and signature.
    assert C==[3*sum(v*comb(i,j)*2**(i-j) for i,v in enumerate(B) if i>=j)
            for j in reversed(range(8))]
    assert disc(C)==-(2**24*3**20*7**13)
    for l,h in [(0,2),(2,4)]:
        assert all(sum(v*comb(i,j)*l**(i-j)*h**j*comb(7-i,k-j)
            for i,v in enumerate(B)for j in range(min(i,k)+1)if k-j<=7-i)>0 for k in range(8))
    assert all(sum(v*comb(i,j)*4**(i-j) for i,v in enumerate(B) if i>=j)>0 for j in range(8))
    assert [(-1)**i*v>0 for i,v in enumerate(B)]==[True]*3+[False]*5
    assert disc(M)==-(2**24*3**38*7**13)
    assert disc(M)*det(T)**2==-256048128*1143072**14
    assert O.e==E[0] and all(x==int(x) for r in O.I for x in r)
    for p in bad:
        assert O.enlarge(p) is None
        P=list(projectors(p))
        print('Prime',p,'(e,f)',[(e,f)for z,e,f in P])
        assert len(P)==2
        for (z,e,f),v in zip(P,gen[p]):
            assert abs(norm(v))==p**f
            assert not any(O.pow(O.mul(v,z),p**3,p))
    assert gen[7][0]==[883,308,148,216,-722,-1098,-758]
    assert [abs(norm(v))for p in bad for v in gen[p]]==[2,2,3,3,343,7]
    assert norm(D)==432**2 and D==[1,1,-1,1,1,-2,-1]
    assert normalize(D,3)[0]==(1,1)
    # Irreducibility by reduction at 23. Small ideals of residual degree >1.
    assert [(e,f)for z,e,f in projectors(23)]==[(1,7)]
    for p,F in [(5,[3,4]),(11,[1,3,3]),(13,[2,5])]:
        assert sorted(f for z,e,f in projectors(p))==F
    I=prove()
    relations,done=solve(I)
    assert len(I)==35 and done==I
    for v,x in relations:print('principal',v,'using',x,'norm',norm(x))
    # Local dimension at 7 is one. The residue at alpha = 2 is nonsquare.
    assert sq(val(C,2),7) and norm(kum(2))%7
    assert sum(c*2**j for j,c in enumerate(M))%7==0
    assert (3*(2*(2-6)-3)*(2-6))%7==6
    # Global unit candidates and the actual image at 2.
    units=[[2,5,6,4,5,2,-1],[-1,0,-1,1,1,2,1],[84,-7,36,-17,-22,23,40]]
    assert all(norm(v)==1 for v in units)
    assert len(squares)==1024
    pts=[(0,1),(2,1),(-2,1),(1,48)]
    assert all(sq(b*val(C,a,b),2) for a,b in pts)
    L=[normalize(kum(a,b),2)for a,b in pts]
    G=[normalize(x,2)for x in units+[D]]
    assert all(v==(0,0)for v,w in L+G)
    assert G[-1]==L[0]
    print('Global and local classes mod 8',G,L)
    S=[i for i in range(128) if tuple(prodmod([w for j,(r,w) in enumerate(G+L[1:]) if (i>>j)&1],8)) in squares]
    assert S==[0]
    print('All seven classes independent at 2. Rank-one certificate passed.')
if __name__=='__main__':main()

