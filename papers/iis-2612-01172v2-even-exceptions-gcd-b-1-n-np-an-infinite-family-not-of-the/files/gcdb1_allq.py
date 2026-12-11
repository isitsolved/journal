"""Sudá i lichá n ≤ N: lichá q | n, q ≠ p, s delta_q(n) > 0 (žádné k∈K s k-1 ⪯_q n-1). Rychle přes podmasky v bázi q."""
import sys
from math import gcd
from itertools import product
from sympy import factorint
N = int(sys.argv[1])
# největší mocnina prvočísla ≤ n: síto
pp = bytearray(N + 1); spf = list(range(N + 1))
for i in range(2, int(N**0.5) + 1):
    if spf[i] == i:
        for j in range(i*i, N + 1, i):
            if spf[j] == j: spf[j] = i
for m in range(2, N + 1):
    q = spf[m]; x = m
    while x % q == 0: x //= q
    pp[m] = x == 1
last = [0]*(N+1); cur = 0
for m in range(2, N+1):
    if pp[m]: cur = m
    last[m] = cur
def digits(x, q):
    d = []
    while x: d.append(x % q); x //= q
    return d
def kat(n, q):
    if q == 2:
        m = n - 2; ones = bin(m).count('1')
        if ones == 1: return '2^r+2'
        if ones == 2:
            a = m.bit_length() - 1; bb = (m & -m).bit_length() - 1
            v = lambda x: (x & -x).bit_length() - 1
            return 'dvoubit v2-shoda' if v(a) == v(bb) else 'dvoubit mimo pas'
        return 'JINE(%d bitu)' % ones
    t = n - q; a = 0
    while t > 1 and t % q == 0: t //= q; a += 1
    return 'q^a+q' if t == 1 else 'JINE'
for n in range(7, N + 1):
    if pp[n]: continue
    pe = last[n]; p = spf[pe]; b = n - pe
    for q in factorint(n):
        if q == p: continue
        d = digits(n - 1, q); ok = False
        nz = [(i, c) for i, c in enumerate(d) if c]
        tot = 1
        for _, c in nz: tot *= c + 1
        if tot > 200000: continue
        for ch in product(*[range(c + 1) for _, c in nz]):
            k = 1 + sum(x * q**i for (i, _), x in zip(nz, ch))
            if b < k < n - b and gcd(k, n) == 1: ok = True; break
        if not ok:
            print(n, 'q', q, 'p', p, 'b', b, 'n-1 v bázi q', d[::-1], kat(n, q))
