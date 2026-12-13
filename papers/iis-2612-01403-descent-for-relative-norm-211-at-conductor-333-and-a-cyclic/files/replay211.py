#!/usr/bin/env python3
"""Alternate check for the four-constraint calculation at conductor 333.

Reconstruct the Jacobi sum over the cubic field, compute valuations in a
different presentation of its lift, use four different auxiliary primes,
then enumerate signs directly, without grouping them into triples.
"""
from array import array
from collections import Counter
from math import gcd, isqrt, prod

m, q = 333, 211
Q = q**3
PARAMS = ((561529,4861718083), (523,6966361), (19,37963), (9,131203))
ONE = (1,0,0)
G = (1,1,0)
# The coefficients of ring elements are in the basis 1, u, u^2, with u^3=2.


def prime(n):
    return n > 1 and all(n % i for i in range(2,isqrt(n)+1))


def rep(t):
    return min(t*pow(q,k,m)%m for k in range(3))


R = [i for i in range(m) if rep(i)==i]
T = [i for i in R if gcd(m,i)==1]
S = [i for i in T if i < rep(-i)]
TWO = S+[rep(-i) for i in S]
S_INDEX = {x:i for i,x in enumerate(TWO)}


def multiply(x,y):
    a,b,c = x
    d,e,f = y
    return ((a*d+2*(b*f+c*e))%Q, (a*e+b*d+2*c*f)%Q, (a*f+b*e+c*d)%Q)


def power(x,n):
    result = ONE
    while n:
        if n%2:
            result = multiply(result,x)
        x = multiply(x,x)
        n //= 2
    return result


def construct_J():
    """Optional independent reconstruction over F_(211^3). No number theory library."""
    logs = array('h',[-1])*Q
    a,b,c = ONE
    for i in range(Q-1):
        t = a+q*(b+q*c)
        assert t and logs[t]==-1
        logs[t] = i%m
        a,b,c = (a+2*c)%q,(a+b)%q,(b+c)%q  # multiply by 1+u
    assert (a,b,c)==ONE
    J = [-(Q-1)//m]*m
    for x in range(2,Q):
        a,b,c = x%q, (x//q)%q, x//(q*q)
        y = (1-a)%q+q*((-b)%q+q*((-c)%q))
        J[(logs[x]+2*logs[y])%m] += 1
    assert all(J[i]==J[rep(i)] for i in range(m))
    return [J[i] for i in R]


def valuation_matrix(packed):
    assert prime(q) and pow(q,3,m)==1 and q%m!=1
    assert gcd(1+q+q*q,m)==111 and gcd(q-1,m)==3
    assert q%3==1 and pow(2,(q-1)//3,q)!=1
    assert len(T)==72 and len(S)==36 and sorted(TWO)==T
    assert len(R)==len(packed)==113 and all(type(v) is int for v in packed)
    coeff = dict(zip(R,packed))
    J = [coeff[rep(i)] for i in range(m)]
    assert all(J[i]==J[i*q%m] for i in range(m))
    # (1-X^9)(1-X^111)(J J*-Q) vanishes modulo X^333-1.
    corr = [sum(a*J[i-j] for i,a in enumerate(J)) for j in range(m)]
    corr[0] -= Q
    assert all(corr[i]-corr[i-9]-corr[i-111]+corr[i-120]==0 for i in range(m))

    omega = power(G,(Q-1)//m*Q)
    powers = [power(omega,i) for i in range(m)]
    assert power(omega,m)==ONE
    assert len({tuple(t%q for t in z) for z in powers})==m
    C = {}
    for t in T:
        coords = [sum(a*powers[i*t%m][k] for i,a in enumerate(J))%Q for k in range(3)]
        C[t] = next((j for j in range(3) if any(x%q**(j+1) for x in coords)),3)
    assert all(C[t]+C[rep(-t)]==3 for t in T)
    B = [[2*C[rep(b*pow(t,-1,m))]-3 for t in S] for b in S]
    return J,omega,C,B


def root(L,n):
    assert (L-1)%n==0
    factors = [j for k in range(2,isqrt(n)+1) if n%k==0 for j in (k,n//k)]
    for a in range(2,L):
        w = pow(a,(L-1)//n,L)
        if w!=1 and all(pow(w,k,L)!=1 for k in factors):
            assert pow(w,n,L)==1
            return w
    raise ArithmeticError


def logarithm(L,d,z):
    """Project onto the order-d subgroup and use exact baby steps / giant steps."""
    size = isqrt(d)+1
    baby = {pow(z,i,L): i for i in range(size)}
    jump = pow(z,-size,L)

    def evaluate(x):
        assert x%L
        y = t = pow(x,(L-1)//d,L)
        for i in range(size):
            if t in baby:
                a = (i*size+baby[t])%d
                assert pow(z,a,L)==y
                return a
            t = t*jump%L
        raise ArithmeticError
    return evaluate


def left_rows(A,d):
    """Find potential witnesses. The verifier checks their products directly."""
    n = len(A)
    width = len(A[0])
    M = [[x%d for x in row]+[int(i==j) for j in range(n)] for i,row in enumerate(A)]
    k = 0
    for level in ([1,3] if d==9 else [1]):
        for col in range(width):
            pivot = next((i for i in range(k,n) if gcd(M[i][col],d)==level),None)
            if pivot is None:
                continue
            M[pivot],M[k] = M[k],M[pivot]
            z = pow(M[k][col]//level,-1,d)
            M[k] = [(x*z)%d for x in M[k]]
            for i in range(k+1,n):
                mult = M[i][col]//level
                M[i] = [(x-mult*y)%d for x,y in zip(M[i],M[k])]
            k += 1
    return [r[width:] for r in M[k:] if not any(r[:width])]


def left_product(v,A,d):
    return [sum(x*y for x,y in zip(v,col))%d for col in zip(*A)]


def constraint(J,B,d,L):
    assert prime(L) and L!=q and (L-1)%d==0 and (L-1)%m==0 and d%2==1
    w,z = root(L,m),root(L,d)
    log = logarithm(L,d,z)
    vals = {t: log(sum(a*pow(w,i*t,L) for i,a in enumerate(J))) for t in T}
    U = [[vals[rep(b*pow(t,-1,m))]-vals[rep(-b*pow(t,-1,m))]
          for t in S] for b in S]
    A = [row+[-2*111*b*log(w)] for b,row in zip(S,B)]
    witness = next(r for r in left_rows(A,d) if any(left_product(r,U,d)))
    assert len(witness)==len(S) and all(type(x) is int and 0<=x<d for x in witness)
    assert not any(left_product(witness,A,d))
    weights = left_product(witness,U,d)
    assert any(weights)
    result = dict(d=d,L=L,w=w,z=z,log_w=log(w),left=witness,weights=weights)
    return result


def signed_sums(weights,N):
    # Every mask occurs once. A set bit means +1.
    values = [-sum(weights)%N]
    for x in weights:
        values += [(k+2*x)%N for k in values]
    return values


def evaluate(weights,mask,d):
    return sum(x if mask>>i&1 else -x for i,x in enumerate(weights))%d


def exhaustive(rows):
    # Combine the first three constraints by the Chinese remainder theorem.
    N = prod(r['d'] for r in rows[:3])
    weights = [0]*36
    for r in rows[:3]:
        d = r['d']
        u = (N//d)*pow(N//d,-1,d)
        weights = [(x+u*y)%N for x,y in zip(weights,r['weights'])]
    for r in rows[:3]:
        assert [x%r['d'] for x in weights]==r['weights']
    buckets = {}
    for lo,key in enumerate(signed_sums(weights[:18],N)):
        buckets.setdefault(key,[]).append(lo)
    answers = []
    for hi,key in enumerate(signed_sums(weights[18:],N)):
        for lo in buckets.get(-key%N,()):
            answers.append(lo+(hi<<18))
    assert len(set(answers))==len(answers)==4258
    for r in rows[:3]:
        assert all(evaluate(r['weights'],e,r['d'])==0 for e in answers)
    fourth = {e:evaluate(rows[3]['weights'],e,9) for e in answers}
    distribution = Counter(fourth.values())
    assert distribution=={0:4096,3:81,6:81}
    keep = {e for e,v in fourth.items() if v==0}

    assert 112%111==1 and pow(112,3,m)==1
    perm = [S_INDEX[rep(112*t)] for t in TWO]
    assert sorted(perm)==list(range(72))
    for e in keep:
        bits = [(e>>i)&1 for i in range(36)]
        bits += [1-x for x in bits]
        assert all(bits[i]==bits[j] for i,j in enumerate(perm))
    phi = sum(gcd(i,111)==1 for i in range(111))
    assert phi*q==15192 > 111**2
    return dict(N=N,first_three=len(answers),mod9=sorted(distribution.items()),
                stable=len(keep),energy=phi*q,upper=111**2)


def run():
    if not __debug__:
        raise RuntimeError('Enable Python assertions.')
    packed = construct_J()
    J, omega, C, B = valuation_matrix(packed)
    rows = [constraint(J, B, d, ell) for d, ell in PARAMS]
    print('Valuation counts:', sorted(Counter(C.values()).items()))
    print('Exact verification passed.', exhaustive(rows))


if __name__ == '__main__':
    run()
