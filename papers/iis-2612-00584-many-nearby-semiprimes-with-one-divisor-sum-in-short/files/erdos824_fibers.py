"""Finite cross-check of the congruence and complementary-slope constructions."""
from collections import Counter, defaultdict
from itertools import combinations
from math import gcd, isqrt, lcm, prod


def prime_table(limit):
    sieve = bytearray(b"\x01")*(limit+1)
    sieve[:2] = bytes(2)
    for p in range(2,isqrt(limit)+1):
        if sieve[p]:
            sieve[p*p::p] = bytes((limit-p*p)//p+1)
    return sieve


def balanced(y, factors):
    M = prod(factors)
    primes = prime_table(3*y)
    residue = [a for a in range(M) if gcd(a,M)==1]
    expected = prod(2*p-3 for p in factors)
    crt_count = sum((a+1)*(b+1)%M == 0 for a in residue for b in residue)
    assert crt_count == expected
    small = [p for p in range(y+1, 2*y+1) if primes[p]]
    large = [q for q in range(2*y+1, 3*y+1) if primes[q]]
    fibers = defaultdict(list)
    for p in small:
        for q in large:
            v = (p+1)*(q+1)
            if v%M == 0:
                fibers[v].append(p*q)
    left, right = Counter(p%M for p in small), Counter(q%M for q in large)
    incidence = sum(a_count*b_count for a,a_count in left.items()
                    for b,b_count in right.items() if (a+1)*(b+1)%M == 0)
    assert incidence == sum(map(len,fibers.values()))
    for v,rows in fibers.items():
        assert all(0<v-a<=5*y+1 for a in rows)
        assert all(gcd(a,b)==1 for a,b in combinations(rows,2))
    peak = max(fibers, key=lambda v: (len(fibers[v]), -v))
    print(f"y={y}, M={M}, residue pairs={expected}, retained semiprimes={incidence}, "
          f"distinct divisor sums={len(fibers)}, maximum multiplicity={len(fibers[peak])}, value={peak}")


def complementary(small_primes, nmax):
    M = lcm(*(q+1 for q in small_primes))
    prime = prime_table(M*(nmax+1)//min(q+1 for q in small_primes))
    fibers = {}
    for n in range(1,nmax+1):
        v = M*n
        members = []
        for q in small_primes:
            p = (M//(q+1))*n-1
            if p>max(small_primes) and prime[p]:
                assert (p+1)*(q+1)==v
                members.append(q*p)
        if members:
            assert len(set(members))==len(members)
            assert all(gcd(a,b)==1 for a,b in combinations(members,2))
            fibers[v]=sorted(members)
    best = max(fibers, key=lambda v: (len(fibers[v]),-v))
    print(f"small primes={small_primes}, M={M}, n_max={nmax}, "
          f"values with >=3 members={sum(len(f)>=3 for f in fibers.values())}, "
          f"peak value={best}, members={fibers[best]}")


if __name__ == "__main__":
    balanced(5000, [2,3,5,7,11])
    complementary([3,5,7,11,17,23], 5000)
