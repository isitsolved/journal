"""Independent check that 2^k (2^phi(n-k) - 1) + sign is composite for every 0 < k < n.
usage: verify_independent.py [n sign]     default: 9144 -1 ;  part (i) is 5962 1.
Own totient, no sieve tables shared with the search; compositeness by an explicit small factor
or by a failed Fermat test to base 3 (a proof of compositeness)."""
import sys
from multiprocessing import Pool
def phi(m):
    r, x, p = m, m, 2
    while p * p <= x:
        if x % p == 0:
            while x % p == 0: x //= p
            r -= r // p
        p += 1
    if x > 1: r -= r // x
    return r
N0 = int(sys.argv[1]) if len(sys.argv) > 1 else 9144
SIGN = int(sys.argv[2]) if len(sys.argv) > 2 else -1
def chk(k):
    N = (1 << k) * ((1 << phi(N0 - k)) - 1) + SIGN
    if N < 2: return "trivial"
    for q in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47):
        if N % q == 0 and N != q: return "factor"
    if N < 2500: return "PRIME" if all(N % d for d in range(2, int(N**0.5) + 1)) else "factor"
    return "fermat3" if pow(3, N - 1, N) != 1 else "PRIME?"
if __name__ == "__main__":
    with Pool(14) as p: res = p.map(chk, range(1, N0), chunksize=32)
    from collections import Counter
    c = Counter(res); print(N0, SIGN, dict(c))
    print("COUNTEREXAMPLE CONFIRMED" if not (c.get("PRIME") or c.get("PRIME?")) else "NOT a counterexample: " + str([k + 1 for k, r in enumerate(res) if r.startswith("PRIME")][:5]))
