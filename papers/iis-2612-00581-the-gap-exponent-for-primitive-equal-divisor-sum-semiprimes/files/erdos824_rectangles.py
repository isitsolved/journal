"""Audit the rectangle parametrization against divisor-sum fibers of semiprimes."""
from collections import Counter, defaultdict
from itertools import combinations
from math import gcd, isqrt
import sys


def prime_table(limit):
    prime = bytearray(b"\x01") * (limit + 1)
    prime[:2] = bytes(2)
    for p in range(2, isqrt(limit) + 1):
        if prime[p]:
            prime[p*p::p] = bytes((limit - p*p) // p + 1)
    return prime


def verify(limit):
    prime = prime_table(limit)
    primes = [p for p in range(2, limit) if prime[p]]
    fibers = defaultdict(list)
    for index, p in enumerate(primes):
        if p*p >= limit:
            break
        for j in range(index + 1, len(primes)):
            q = primes[j]
            if p*q >= limit:
                break
            fibers[(p+1)*(q+1)].append((p*q, p, q))
    gaps = Counter()
    odd_pairs = set()
    witnesses = []
    for value, products in fibers.items():
        for (a, pa, qa), (b, pb, qb) in combinations(sorted(products), 2):
            A, B, C, D = pa+1, pb+1, qb+1, qa+1
            assert A < B < C < D and A*D == B*C == value
            s = gcd(A, B)
            u, v = A//s, B//s
            t, rem = divmod(C, u)
            assert rem == 0 and D == t*v and t > s and v > u
            assert gcd(u,v) == gcd(a,b) == 1
            assert b-a == (t-s)*(v-u) and (s*u-1)**2 <= a
            gaps[b-a] += 1
            if (b-a) % 2:
                assert A == 3 and b <= 9*(b-a)+6
                odd_pairs.add((a,b))
            if len(witnesses) < 3 and b-a == 2:
                witnesses.append((a,b,value,s,t,u,v))

    # Independently enumerate small-gap rectangles from positive side lengths.
    cap = min(25, limit)
    rects = set()
    for gap in range(1, cap + 1):
        for d in range(1, gap + 1):
            if gap % d:
                continue
            e = gap//d
            for s in range(1, isqrt(limit-1) + 2):
                t = s+d
                for u in range(1, (isqrt(limit-1)+1)//s+1):
                    v = u+e
                    if gcd(u,v) != 1:
                        continue
                    A, B, C, D = s*u, s*v, t*u, t*v
                    if B >= C or D-1 > limit:
                        continue
                    a, b = (A-1)*(D-1), (B-1)*(C-1)
                    if b >= limit or min(A,B,C,D) < 3:
                        continue
                    if all(prime[z-1] for z in (A,B,C,D)):
                        assert b-a == gap and (a,b) not in rects
                        rects.add((a,b))
    # For odd gaps the shifted even prime is 3. Orient the rectangle with
    # (s,u)=(1,3) and exhaust the two odd side differences d and e.
    generated_odd = set()
    for d in range(1, limit//9+1, 2):
        r = 3*d+2
        if not prime[r]:
            continue
        for e in range(1, (limit-1)//r-1, 2):
            q = e+2
            large = (d+1)*(e+3)-1
            if q != r and prime[q] and prime[large]:
                a, b = 2*large, q*r
                assert b-a == d*e and b < limit
                generated_odd.add((a,b))
    assert generated_odd == odd_pairs
    print(f"Odd-gap formula reproduced all {len(odd_pairs)} odd-gap pairs.")
    assert Counter(b-a for a,b in rects) == Counter({k:v for k,v in gaps.items() if k<=cap})
    print(f"Strict cutoff {limit}. Verified {sum(gaps.values())} pairs and {len(rects)} at gaps through {cap}.")
    for h in [2, 4, 10, 25, isqrt(limit)]:
        print(f"gap <= {h}: {sum(v for k,v in gaps.items() if k<=h)}")
    for a,b,v,s,t,u,w in sorted(witnesses):
        print(f"gap 2: {a}, {b}, sigma={v}; s,t,u,v={s},{t},{u},{w}")


def fixed_gap(limit, gap):
    """Enumerate canonical rectangle parameters without sieving up to limit."""
    if limit < 3 or gap < 1:
        raise ValueError("the cutoff must be at least three and the gap positive")
    corner = isqrt(limit-1)+1
    # (s+d)(u+e) <= su*(1+d)*(1+e), where de=gap.
    prime = prime_table(corner*2*(gap+1))
    count = 0
    largest = None
    for d in range(1, isqrt(gap)+1):
        if gap % d:
            continue
        for row_step in {d,gap//d}:
            col_step = gap//row_step
            for s in range(1, corner+1):
                t = s+row_step
                for u in range(1, corner//s+1):
                    v = u+col_step
                    # The canonical normalization has coprime columns and
                    # places the smaller off-diagonal entry in the first row.
                    if s*col_step >= row_step*u or gcd(u,col_step) != 1:
                        continue
                    A, B, C, D = s*u, s*v, t*u, t*v
                    b = (B-1)*(C-1)
                    if b >= limit or A<3:
                        continue
                    if prime[A-1] and prime[B-1] and prime[C-1] and prime[D-1]:
                        a = (A-1)*(D-1)
                        assert b-a == gap
                        count += 1
                        if largest is None or b>largest[1]:
                            largest = (a,b,(A-1,D-1),(B-1,C-1))
    print(f"Strict cutoff {limit}, exact gap {gap}: {count} pairs; largest by upper member: {largest}")


if __name__ == "__main__":
    if len(sys.argv)>2:
        fixed_gap(int(sys.argv[1]), int(sys.argv[2]))
    else:
        verify(int(sys.argv[1]) if len(sys.argv)>1 else 1_000_000)
