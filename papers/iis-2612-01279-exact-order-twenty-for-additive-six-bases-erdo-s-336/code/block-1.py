"""Small finite checks for order six. Python 3. No external packages."""
from itertools import combinations
from math import gcd

def require(ok, detail):
    if not ok:
        raise ValueError(detail)

def add(X, D, n):
    return {(x+d) % n for x in X for d in D}

def layers(D, n, k=6):
    S = {0}
    L = []
    for j in range(k):
        S = add(S,D,n)
        L.append(S)
    return L

L = layers([8,9],21,20)
require(set(range(21)) - set.union(*L[:5]) == {7,10}, L[:5])
require(len(set.union(*L[:6])) == 21, L[:6])
require([len(S) for S in L] == list(range(2,22)), L)
print('Lower example: weak order 6 and exact order 20.')
for n in range(22,28):
    best = max(len(set.union(*layers([x,x+1], n))) for x in range(n))
    require(best<n,(n,best))
    print('Pair modulus', n, 'best coverage', best)

total = slow = tested = 0
for n in range(42,84):
    for x,y in combinations(range(1,n),2):
        if gcd(gcd(n,x),y) != 1:
            continue
        total += 1
        L = layers([0,x,y],n,20)
        if len(L[19]) == n:
            continue
        slow += 1
        for b in range(n):
            tested += 1
            U = {(v+j*b)%n for j in range(1,7) for v in L[j-1]}
            require(len(U)<n, (n,x,y,b))
print('Generating triples containing 0:', total)
print('Of these, triples with incomplete layer 20:', slow)
print('All shifts of such triples checked:', tested)
