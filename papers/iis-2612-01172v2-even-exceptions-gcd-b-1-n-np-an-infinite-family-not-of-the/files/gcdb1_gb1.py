"""gcd B1(n) přes Kummera: nu_q(C(n,k)) = (s_q(k)+s_q(n-k)-s_q(n))/(q-1)."""
import sys
from math import gcd
from sympy import factorint, isprime

def sq(x, q):
    s = 0
    while x: s += x % q; x //= q
    return s

def nu_binom(n, k, q):
    return (sq(k, q) + sq(n - k, q) - sq(n, q)) // (q - 1)

def pe_of(n):
    m = n
    while True:
        f = factorint(m)
        if len(f) == 1: return m, next(iter(f))
        m -= 1

def gb1(n):
    pe, p = pe_of(n); b = n - pe
    ks = [k for k in range(b + 1, n - b) if gcd(k, n) == 1]
    primes = set(factorint(n)) | {p}
    res = {}
    for q in primes:
        res[q] = min(nu_binom(n, k, q) for k in ks)
    return p, b, res

def delta(n):
    p, b, res = gb1(n)
    fn = factorint(n)
    d = {q: res[q] - fn.get(q, 0) - (1 if q == p else 0) for q in res}
    return p, b, d

if __name__ == '__main__':
    for a in range(3, 16):
        for bb in range(1, a):
            n = 2**a + 2**bb + 2
            if n - 2 == 2**a: continue
            p, b, d = delta(n)
            if any(v for v in d.values()):
                print(a, bb, n, 'p', p, 'b', b, {q: v for q, v in d.items() if v})
