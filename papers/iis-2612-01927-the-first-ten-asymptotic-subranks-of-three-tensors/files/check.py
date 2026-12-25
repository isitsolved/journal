"""Finite certificates for The first ten asymptotic subranks of three-tensors.

Run: python3 -I -B anc/check.py
Requires Python 3.9+ and only the standard library. Uses no external files.
All logarithm comparisons use integer bounds. The classification proof is
in the paper; in particular this is not a test of a finite sample of tensors.
"""
from functools import lru_cache
from itertools import permutations, product
from math import prod

SCALE = 1 << 144
TERMS = 50


def require(test, message):
    if not test:
        raise ArithmeticError(message)


def ln_bounds(a, b):
    """Return integer bounds in units of 1/SCALE for ln(a/b), 1 <= a/b <= 2."""
    require(0 < b <= a <= 2*b, "argument reduction")
    x, y = a-b, a+b
    # Floor each exact odd-series term independently. The sum of the losses
    # is at most TERMS grid units. The geometric remainder is below one unit.
    require(2*SCALE*9 < 8*(2*TERMS+1)*3**(2*TERMS+1), "tail")
    lo = sum((2*SCALE*x**k)//(k*y**k) for k in range(1, 2*TERMS, 2))
    return lo, lo+TERMS+1


LN2 = ln_bounds(2, 1)


@lru_cache(maxsize=None)
def log2(n):
    require(n > 0, "positive argument required")
    k = n.bit_length()-1
    if n == 1 << k:
        return k*SCALE, k*SCALE
    a, b = ln_bounds(n, 1 << k)
    return k*SCALE + a*SCALE//LN2[1], k*SCALE + ceil_div(b*SCALE, LN2[0])


def ceil_div(a, b):
    return -((-a)//b)


def diff(x, y):
    return x[0]-y[1], x[1]-y[0]


def shift(x, n, d):
    return x[0]+n*SCALE//d, x[1]+ceil_div(n*SCALE, d)


def entropy(w):
    require(min(w) > 0, "positive masses")
    n = sum(w)
    lower = sum(t*log2(t)[0] for t in w)//n
    upper = ceil_div(sum(t*log2(t)[1] for t in w), n)
    return diff(log2(n), (lower, upper))


def bracket(log_value, a, d):
    """Prove a/d < 2**log_value < (a+1)/d for the whole interval."""
    require(log_value[0] > diff(log2(a), log2(d))[1], "lower endpoint")
    require(log_value[1] < diff(log2(a+1), log2(d))[0], "upper endpoint")


def words(s):
    return [tuple(map(int,t)) for t in s.split()]


def counts(support, weights):
    require(len(support) == len(weights), "number of masses")
    return [[sum(m for x,m in zip(support,weights) if x[i] == j)
             for j in range(1+max(x[i] for x in support))] for i in range(3)]


P = words("002 011 020 101 110 200")
U = words("000 011 121 222")
L3 = words("000 011 022 101 212")
L4 = L3 + words("302")
V = words("002 020 111 200")
B = words("002 011 101 120 210")
R = words("000 011 122 220 321")
C = words("000 011 022 101 112 220")
NULL = words("000 011 022 101 202")


def triangular(which, z):
    # q = z/m. Compute the integers proportional to the probabilities
    # in the proof, with Z and t written over a common denominator.
    m = 10**18
    Z = m*m + z*m + z*z
    t = m*m - z*z
    require(5*t > Z and 50*t < 13*Z, "range of t")
    row = [m*m, m*z, z*z]
    J = entropy(row)
    if which == 3:
        first = [Z-2*t, t, t]
        masses = [z*z, z*m-t, z*z, t, t]
        support = L3
    else:
        v = t*(Z-t)
        first = [(Z-t)**2, v, v, t*t]
        masses = [z*z*Z, z*m*Z-v, z*z*Z, v, v, t*t]
        row = [a*Z for a in row]
        support = L4
    require(min(masses) > 0, "strictly positive masses")
    require(counts(support,masses)==[first, row, row[::-1]], "triangular marginals")
    return diff(entropy(first), J), J


def numeric():
    d = 10**16
    u = 4359548774597885
    def f(x):
        h1 = entropy([x,d-x])
        h2 = entropy([2*x,d-2*x])
        return shift(diff(h2,h1),x,d), shift(h1,x,d)
    lo, a = f(u)
    hi, b = f(u+1)
    require(lo[0]>0>hi[1], "null algebra crossing")
    bracket((a[0],b[1]),268344639853865,10**14)

    # The truncated algebra has tau in (t/d, (t+1)/d).
    t = 5930703308172535
    def poly(x):
        return 4*x*x+x*d-2*d*d
    def Z(x):
        return d*d+x*d+x*x
    require(poly(t)<0<poly(t+1), "tau")
    n, D = 27551046130236, 10**13
    require(Z(t)**3*D**3>n**3*(t+1)**2*d**4, "truncated lower")
    require(Z(t+1)**3*D**3<(n+1)**3*t*t*d**4, "truncated upper")

    for i,q,v in [(3,673746788828457702,28536054957058),
                  (4,711257478305000107,28892817547831)]:
        lo, a = triangular(i,q)
        hi, b = triangular(i,q+1)
        require(lo[0]>0>hi[1], "triangular crossing")
        bracket((a[0],b[1]), v, D)

    end = 28898815748423
    require(4*(end-D)**3<27*D**3<4*(end+1-D)**3, "direct sum")
    sq = 282842712
    require(sq**2 < 8*10**16 < (sq+1)**2, "upper triangular algebra")
    # Endpoints on the common 10**14 grid. Nonintegral lower endpoints
    # below are strict and are paired with the indicated widths.
    bounds = [(0,0),(10**14,0),((end-D)*10,10),(2*10**14,0),
              (268344639853865,1),(n*10,10),(sq*10**6,10**6),
              (285360549570580,10),(288928175478310,10),(end*10,10)]
    last = -1
    printed = []
    for a,width in bounds:
        require(last<a, "strict ordering")
        x = a//10**6
        require(a+width <= (x+1)*10**6, "rounded decimal")
        printed.append(f"{x//10**8}.{x%10**8:08d}")
        last = a+width
    require(last<29*10**13,"endpoint below 2.9")
    print("Values rounded down:",", ".join(printed))


def costs(S, w):
    return [sum(w[i][x[i]] for i in range(3)) for x in S]


def tight(S,w):
    require(all(len(set(u))==len(u) for u in w),"injectivity")
    require(len(set(costs(S,w)))==1,"constant total weight")


def face(S,w):
    c=costs(S,w)
    return [x for x,t in zip(S,c) if t==min(c)]


def relabel(S,order=(0,1,2),labels=((0,1,2),)*3):
    require(sorted(order)==[0,1,2],"factor permutation")
    require(all(sorted(p)==[0,1,2] for p in labels),"basis permutation")
    return {tuple(labels[i][x[j]] for i,j in enumerate(order)) for x in S}


def path_check(S):
    def path_in_order(p):
        common=lambda x,y:[i for i in range(3) if x[i]==y[i]]
        pairs=[common(p[i],p[i+1]) for i in range(3)]
        return sorted(pairs)==[[0],[1],[2]] and all(
            not common(p[i],p[j]) for i,j in [(0,2),(0,3),(1,3)])
    return len(S)==4 and any(path_in_order(p) for p in permutations(S))


def supports():
    I = (0,1,2)
    tight(NULL,(I,I,(0,-1,-2)))
    tight(P,(I,I,I))
    tight(U,(I,(0,2,1),(0,-2,-3)))
    tight(L3,(I,(0,1,3),(0,-1,-3)))
    tight(L4,((0,1,2,3),(0,1,3),(0,-1,-3)))
    tight(V,((0,1,3),(0,1,3),(-3,-2,0)))
    tight(B,(I,I,(-3,-1,0)))
    tight(R,((0,-5,-3,-2),(0,1,3),(0,-1,2)))
    tight(C,((0,1,-2),I,(0,-1,-2)))
    tight(list(permutations(I)),(I,I,I))
    for S,masses in [(B,[6,3,3,5,5]),(R,[28,28,22,11,11])]:
        for marg in counts(S,masses):
            n = sum(marg)
            require((10*n)**n>29**n*prod(j**j for j in marg),"entropy above log2(2.9)")
    require(counts(C[:3],[1]*3)[1:]==counts(C[3:],[1]*3)[1:]==[[1]*3]*2,"cyclic law")
    require(sorted(x[0] for x in C[3:])==[1,1,2],"cyclic split")
    ij=[(1,1),(1,2),(2,2)]
    require(set(U)=={(a,b,c) for a,b,c in product(I,repeat=3)
                     if ij[a][1]==ij[b][0] and ij[c]==(ij[a][0],ij[b][1])},"UT2")
    for s in (U,words("000 011 122 220"),words("120 010 001 202")):
        require(path_check(s),"path")
    require(all(sorted(m)==[1,1,2] for m in counts(U,[1]*4)), "uniform path")
    # A cyclic slice with two eigenvalues.
    require(relabel(words("000 011 122 101 212"),labels=(I,I,(2,1,0)))==set(B),"entry 23")
    require(relabel(words("000 011 122 202 221"),(1,2,0),
                    ((1,2,0),(2,1,0),(0,2,1)))==set(B),"both crossings")
    require(relabel(words("000 011 122 101 202"),(1,0,2))==set(L3),"entry 13")
    sub=face(words("000 011 122 101 201 202"),((0,1,0),(0,0,-2),(0,0,1)))
    require(relabel(sub,labels=(I,(0,2,1),(2,0,1)))==set(V),"isolated scalar")
    # A cyclic slice with just one eigenvalue.
    full=words("000 011 022 101 112")+[(2,i,j) for i,j in product(I,repeat=2)]
    w=((0,-1,2),(2,1,0),(-2,-1,0))
    require(set(face(full,w))==set(C),"entry 31")
    w=((0,-1,1),(2,1,0),(-2,-1,0))
    sub=face([x for x in full if x!=(2,2,0)],w)
    require(set(sub)==set(words("000 011 022 101 112 210 221")),"reverse arrows")
    sub=face(sub,((1,0,0),(0,1,0),(0,1,0)))
    require(relabel(sub,labels=(I,(2,0,1),(1,0,2)))==set(permutations(I)),"permutations")
    # For r >= 3 the codimension is nondecreasing in r at each fixed j.
    for r,c in ((1,3),(2,5),(3,7)):
        require(min((r-j)*(3-j)+3*j for j in range(min(3,r)+1))==c,"codimension")
    print("Supports, tight weights, entropy witnesses and codimensions verified.")


# Sparse polynomials over Z. An exponent is represented by the sorted
# string of its variables, e.g. axx for a*x^2. Empty dictionaries are zero.
def var(word):
    return {''.join(sorted(word)):1}


def sum_poly(*terms):
    out={}
    for scalar,p in terms:
        for word,v in p.items():
            out[word]=out.get(word,0)+scalar*v
    return {k:v for k,v in out.items() if v}


def mul(*terms):
    acc=var("")
    for p in terms:
        acc=sum_poly(*[(a*b,var(x+y)) for x,a in acc.items() for y,b in p.items()])
    return acc


def sub(p,q):
    return sum_poly((1,p),(-1,q))


def plus(p,q):
    return sum_poly((1,p),(1,q))


def coeff(p,x,n):
    return {k.replace(x,""):v for k,v in p.items() if k.count(x)==n}


def det(M):
    out={}
    for p in permutations(range(3)):
        inv=sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
        term=mul(*(M[i][p[i]] for i in range(3)))
        out=sum_poly((1,out),((-1)**inv,term))
    return out


def pencil_checks():
    t,a,b,c,d,e,f,g,s=map(var,'tabcdefgs')
    one=var('')
    def char(x):
        return det([[sub(x,mul(t,a)),sub({},plus(one,mul(t,b))),sub({},mul(t,c))],
                    [sub({},mul(t,d)),sub(x,mul(t,e)),{}],
                    [{},sub({},mul(t,f)),sub(x,plus(one,mul(t,g)))]])
    chi=char(s)
    product=sub(mul(sub(s,plus(one,mul(t,g))),
                    sub(mul(sub(s,mul(t,a)),sub(s,mul(t,e))),
                        mul(t,d,plus(one,mul(t,b))))),mul(t,t,t,c,f,d))
    require(chi==product,"pencil characteristic polynomial")
    z,y,x,lead=(coeff(chi,'s',j) for j in range(4))
    require(lead==one and coeff(x,'t',0)=={'':-1},"leading terms")
    require(not coeff(y,'t',0) and not coeff(z,'t',0) and coeff(z,'t',1)==d,"constant terms")
    discr=sum_poly((1,mul(x,x,y,y)),(-4,mul(y,y,y)),(-4,mul(x,x,x,z)),
                   (-27,mul(z,z)),(18,mul(x,y,z)))
    require(coeff(discr,'t',1)=={'d':4},"discriminant")
    trace=plus(one,mul(t,plus(plus(a,e),g)))
    value=char(trace)
    require(coeff(value,'t',1)==plus(a,e),"trace substitution")
    equal=sum_poly(*[(u,var(w.replace('e','a'))) for w,u in value.items()])
    require({w:u%2 for w,u in equal.items() if u%2}==mul(t,t,t,c,f,d),"modulo two")
    u,v,w=map(var,"uvw")
    row=det([[u,v,w],[{},u,w],[mul(d,v),mul(b,u),{}]])
    require(row==mul(w,sub(sub(mul(d,v,v),mul(d,u,v)),mul(b,u,u))),"new slicing")
    # The linear term of the sum of principal minors at E12+E23.
    rows=range(3)
    M=[[plus(one if j==i+1 else {},mul(t,var(str(3*i+j)))) for j in rows] for i in rows]
    second=sum_poly(*[(1,sub(mul(M[i][i],M[j][j]),mul(M[i][j],M[j][i])))
                      for i in rows for j in rows if i<j])
    require(coeff(second,'t',1)=={'3':-1,'7':-1},"single-eigenvalue pencil")
    print("Pencil identities verified over the integers and in characteristic two.")


if __name__=='__main__':
    numeric()
    supports()
    pencil_checks()
