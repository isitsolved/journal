from math import gcd
from sympy import factorint, isprime, prevprime
def pc(x): return bin(x).count('1')
def v2(x): return (x & -x).bit_length() - 1
def largest_pp(n):
    m = n
    while True:
        f = factorint(m)
        if len(f) == 1: return m, next(iter(f))
        m -= 1
def delta2(n, b):
    m = n - 1; best = 99
    for k in range(b + 1 + (b % 2 == 1), n - b, 2):   # liché k > b
        if k % 2 == 0: continue
        c = pc(k - 1) + pc(m - (k - 1)) - pc(m)
        if c < best and gcd(k, n) == 1:
            best = c
            if best == 0: break
    return best
spatne = 0; testu = 0; kladnych = 0
for a in range(2, 25):
    for b in range(1, a):
        n = 2**a + 2**b + 2
        pe, p = largest_pp(n)
        if p == 2: continue
        bb = n - pe
        d = delta2(n, bb)
        pred = (v2(a) == v2(b)) or (2**b + 1 <= bb)
        testu += 1; kladnych += d > 0
        if (d > 0) != pred: spatne += 1; print('NESEDI', a, b, n, d, pred)
print('testu', testu, 'delta2>0', kladnych, 'nesedi', spatne)
