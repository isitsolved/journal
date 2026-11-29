# Independent check of A234309 conjecture (i) at a given n: no sieve tables, no cache, own totient.
import sys, gmpy2
from multiprocessing import Pool
n = int(sys.argv[1])
def phi(m):
    r, d, x = m, 2, m
    while d * d <= x:
        if x % d == 0:
            r -= r // d
            while x % d == 0: x //= d
        d += 1
    if x > 1: r -= r // x
    return r
def test(k):
    v = (gmpy2.mpz(1) << phi(k)) + (gmpy2.mpz(1) << phi(n - k)) - 1
    g = gmpy2.gcd(v, PRIM)
    if 1 < g < v: return k, "factor", 0
    if gmpy2.powmod(3, v - 1, v) != 1: return k, "fermat3", 0
    return k, "PROBABLE PRIME", 0
PRIM = gmpy2.primorial(100000)
if __name__ == "__main__":
    ks = list(range(3, n // 2 + 1)); c = {}
    with Pool(8) as p:
        for k, r, _ in p.imap_unordered(test, ks, chunksize=16):
            c[r] = c.get(r, 0) + 1
            if r == "PROBABLE PRIME": print("WITNESS k =", k, flush=True)
    print("n =", n, "k range 3..", n // 2, "count", len(ks), c)
