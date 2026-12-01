"""Enumerate labelled three-row cycles with four coordinates and test primitivity."""
from itertools import permutations
from math import gcd, isqrt, prod


def main():
    rows = (7,11,13)
    cols = (17,19,23)
    tags = (29,31,37)
    markers = rows+cols+tags
    limit = 400
    bound = max(rows)*max(cols)*max(tags)*limit
    prime = bytearray(b"\x01")*(bound+1)
    prime[:2] = bytes(2)
    for p in range(2,isqrt(bound)+1):
        if prime[p]:
            prime[p*p::p] = bytes((bound-p*p)//p+1)
    residuals = [n for n in range(2,limit+1) if all(n%p for p in markers)]
    pairs = set()
    example = None
    n = len(rows)
    for perm_tag in permutations(range(n)):
        for perm_end in permutations(range(n)):
            left = [rows[i]*cols[i]*tags[i] for i in range(n)]
            right = [rows[(i+1)%n]*cols[i] for i in range(n)]
            for i,j in enumerate(perm_tag):
                right[j] *= tags[i]
            used = set()
            A, B = [], [0]*n
            for i,j in enumerate(perm_end):
                u = next((u for u in residuals if u not in used
                          and prime[left[i]*u-1] and prime[right[j]*u-1]), None)
                if u is None:
                    break
                used.add(u)
                A.append(left[i]*u-1)
                B[j] = right[j]*u-1
            if len(A)<n:
                continue
            assert len(set(A+B))==2*n and gcd(prod(A),prod(B))==1
            sigma = prod(p+1 for p in A)
            assert sigma==prod(p+1 for p in B)
            def subset_sums(factors):
                return {prod(p+1 for i,p in enumerate(factors) if mask>>i & 1)
                        for mask in range(1,2**len(factors)-1)}
            assert subset_sums(A).isdisjoint(subset_sums(B))
            for p in A+B:
                m=p+1
                for pool in (rows,cols,tags):
                    unique = [q for q in pool if m%q==0]
                    assert len(unique)==1 and m%(unique[0]**2)
                    m//=unique[0]
                assert m in used
            key=tuple(sorted((prod(A),prod(B))))
            assert key not in pairs
            pairs.add(key)
            if example is None:
                example=A,B,sigma
    assert pairs and example
    print(f"Distinct unordered primitive pairs: {len(pairs)} of 36 choices of the two permutations.")
    print(f"First left primes {example[0]}, right primes {example[1]}, shared divisor sum {example[2]}.")


if __name__ == "__main__":
    main()
