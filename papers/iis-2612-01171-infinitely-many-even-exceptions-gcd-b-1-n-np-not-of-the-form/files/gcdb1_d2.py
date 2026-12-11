"""Hledání sudých n s delta_2(n) >= 3 (p liché). delta_2 = min_k nu2(C(n-1,k-1)) přes liché k v pásu, gcd(k,n)=1."""
import sys
from math import gcd
from sympy import isprime, factorint
def pc(x): return bin(x).count('1')
def largest_pp(n):
    m = n
    while True:
        f = factorint(m)
        if len(f) == 1: return m, next(iter(f))
        m -= 1
N = int(sys.argv[1]); T = int(sys.argv[2])
cnt = 0
for n in range(8, N, 2):
    if n & (n - 1) == 0: continue
    pe, p = largest_pp(n)
    if p == 2: continue
    b = n - pe; m = n - 1; best = 99
    for k in range(b + 1 + ((b + 1) % 2 == 0), n - b, 2):
        c = pc(k - 1) + pc(m - (k - 1)) - pc(m)
        if c < best and gcd(k, n) == 1:
            best = c
            if best < T: break
    if best >= T:
        cnt += 1; print(n, 'p', p, 'b', b, 'delta2', best, bin(n - 2), flush=True)
print('hotovo', cnt)
