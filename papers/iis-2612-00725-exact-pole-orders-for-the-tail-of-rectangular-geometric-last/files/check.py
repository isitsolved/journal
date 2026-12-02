"""Exact square-queue means from the minimal recurrence and a separate queue chain."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import factorial
import argparse


def binom(n, k):
    return factorial(n) // (factorial(k) * factorial(n-k))


def determinant(A):
    A = [row[:] for row in A]
    det = F(1)
    for j in range(len(A)):
        k = next((i for i in range(j, len(A)) if A[i][j]), None)
        if k is None:
            return F(0)
        if k != j:
            A[j], A[k] = A[k], A[j]
            det *= -1
        value = A[j][j]
        det *= value
        for i in range(j+1, len(A)):
            multiplier = A[i][j] / value
            for k in range(j+1, len(A)):
                A[i][k] -= multiplier * A[j][k]
    return det


def poly_mult(A, B):
    P = [F(0)] * (len(A) + len(B) - 1)
    for i, c in enumerate(A):
        for j, d in enumerate(B):
            P[i+j] += c*d
    return P


def denominator(m, n, q):
    P = [F(1)]
    for r in range(1, n+1):
        multiplicity = r*(m+n-2*r) + 1
        P = poly_mult(P, [binom(multiplicity, j)*(-q**r)**j for j in range(multiplicity+1)])
    assert len(P)-1 == n+n*(n+1)*(3*m-n-2)//6
    return P


def truncated_tails(m, n, q, count):
    d = m-n
    moments = [1/(1-q)]
    for k in range(1, 2*n-1+d):
        moments.append(q/(1-q)*sum(binom(k,i)*moments[i] for i in range(k)))
    coeff = [F(1)]
    for i in range(1,d+1):
        coeff = poly_mult(coeff, [F(1),F(1,i)])
    weighted = [sum(c*moments[k+j] for j,c in enumerate(coeff)) for k in range(2*n-1)]
    def hankel(v):
        return determinant([[v[i+j] for i in range(n)] for j in range(n)])
    normalizer = hankel(weighted)
    v = [F(0)] * len(weighted)
    tails = []
    for x in range(n-1+count):
        weight = binom(x+d,d)*q**x
        for k in range(len(v)):
            v[k] += weight * x**k
        if x >= n-1:
            tails.append(1-hankel(v)/normalizer)
    return tails


def rational_mean(m, n, q):
    P = denominator(m, n, q)
    D = len(P) - 1
    tails = truncated_tails(m, n, q, D+5)
    for j in range(D, len(tails)):
        assert sum(P[k]*tails[j-k] for k in range(D+1)) == 0
    numerator = [sum(P[k]*tails[j-k] for k in range(j+1)) for j in range(D)]
    return m+n-1+sum(numerator)/sum(P)


def queue_mean(m, n, q):
    @lru_cache(None)
    def value(done):
        active = [i for i in range(m) if done[i]<n and (i==0 or done[i-1]>done[i])]
        if not active:
            return F(0)
        rhs = F(1)
        for k in range(1, len(active)+1):
            probability = (1-q)**k*q**(len(active)-k)
            for passed in combinations(active, k):
                successor = list(done)
                for i in passed:
                    successor[i] += 1
                rhs += probability * value(tuple(successor))
        return rhs / (1-q**len(active))
    return value((0,)*m)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--max-n', type=int, default=5)
    ap.add_argument('--failure', default='1/2')
    args = ap.parse_args()
    q = F(args.failure)
    assert 0 < q < 1
    print('n  recurrence order  exact expected rounds')
    for n in range(1,args.max_n+1):
        mean = rational_mean(n,n,q)
        assert mean == queue_mean(n,n,q)
        print(n, n*(n*n+2)//3, mean)
    if q==F(1,2):
        assert queue_mean(1,1,q)==2 and queue_mean(2,2,q)==F(20,3)
    for n in range(1,min(4,args.max_n)+1):
        for m in (n+1,n+2):
            assert rational_mean(m,n,q)==queue_mean(m,n,q)
    print('Rectangles with 1 <= n <= min(4,max-n) and m=n+1,n+2 agree.')


if __name__ == '__main__':
    main()
