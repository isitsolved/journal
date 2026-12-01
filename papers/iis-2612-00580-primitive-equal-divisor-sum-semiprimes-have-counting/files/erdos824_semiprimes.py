"""Enumerate equal-sigma pairs of squarefree semiprimes and check the construction."""
from collections import defaultdict
from itertools import combinations
from math import gcd, isqrt
import sys


def prime_table(limit):
    prime = bytearray(b"\x01") * (limit + 1)
    prime[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if prime[p]:
            prime[p*p::p] = bytes((limit - p*p) // p + 1)
    return prime


def verify(limit):
    prime = prime_table(limit)
    primes = [p for p in range(2, limit) if prime[p]]
    sigma = [0] * limit
    for d in range(1, limit):
        for m in range(d, limit, d):
            sigma[m] += d

    factors = {}
    groups = defaultdict(list)
    for i, p in enumerate(primes):
        if p*p >= limit:
            break
        for j in range(i + 1, len(primes)):
            q = primes[j]
            n = p*q
            if n >= limit:
                break
            assert sigma[n] == (p+1)*(q+1)
            factors[n] = (p, q)
            groups[sigma[n]].append(n)

    all_pairs = set()
    for group in groups.values():
        for a, b in combinations(sorted(group), 2):
            assert gcd(a, b) == 1
            assert {sigma[u] for u in factors[a]}.isdisjoint(sigma[v] for v in factors[b])
            all_pairs.add((a, b))

    found = set()
    block = 4
    while limit // (16*block*block) >= 3:
        first = limit // (16*block*block)
        small = [q for q in range(block, 2*block) if prime[q]]
        blocks = 0
        for n in range(first, 2*first):
            eligible = [q for q in small if prime[(q+1)*n-1]]
            for q, r in combinations(eligible, 2):
                p = (q+1)*n-1
                t = (r+1)*n-1
                a, b = q*t, r*p
                assert q < r < p < t and a < b < limit
                assert (a, b) in all_pairs and (a, b) not in found
                assert factors[a] == (q, t) and factors[b] == (r, p)
                assert (factors[a][1]+1) // (factors[b][0]+1) == n
                found.add((a, b))
                blocks += 1
        print(f"Q={block}, N={first}, distinct constructed pairs={blocks}")
        block *= 2
    print(f"strict cutoff={limit}, squarefree semiprimes={len(factors)}, "
          f"all equal-sum pairs={len(all_pairs)}, constructed={len(found)}")
    if found:
        a, b = min(found, key=lambda p: (p[1], p[0]))
        print(f"first constructed by larger member: {a}={factors[a]}, {b}={factors[b]}, sigma={sigma[a]}")


if __name__ == "__main__":
    verify(int(sys.argv[1]) if len(sys.argv) > 1 else 200_000)
