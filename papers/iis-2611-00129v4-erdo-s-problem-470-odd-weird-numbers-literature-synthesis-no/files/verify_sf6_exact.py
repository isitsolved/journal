import math
from fractions import Fraction

def primes_up_to(limit):
    sieve = [True] * (limit + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, int(math.isqrt(limit)) + 1):
        if sieve[i]:
            sieve[i*i::i] = [False] * len(sieve[i*i::i])
    return [i for i, v in enumerate(sieve) if v]

primes = primes_up_to(40000)[1:] # odd primes

def is_pseudo_exact(ps):
    divs = [1]
    for p in ps:
        divs += [d * p for d in divs]
    n = divs[-1]
    divs = sorted(divs[:-1])
    sig = sum(divs) + n
    A = sig - 2 * n
    if A == 0:
        return True, 0
    small = [d for d in divs if d <= A]
    # Greedy from largest
    rem = A
    for d in reversed(small):
        if d <= rem:
            rem -= d
            if rem == 0:
                return True, A
    # Exact check
    m = len(small)
    if m <= 40:
        mid = m // 2
        left = {0}
        for d in small[:mid]:
            left |= {x + d for x in left if x + d <= A}
            if A in left:
                return True, A
        right = {0}
        for d in small[mid:]:
            right |= {x + d for x in right if x + d <= A}
            if A in right:
                return True, A
        for x in left:
            if (A - x) in right:
                return True, A
        return False, A
    else:
        dp = 1
        mask = (1 << (A + 1)) - 1
        for d in small:
            dp = (dp | (dp << d)) & mask
            if (dp >> A) & 1:
                return True, A
        return False, A

# 1. Check ALL omega = 5 odd squarefree abundant numbers (exact Fraction bounds)
count_5 = 0
for i1, p1 in enumerate(primes):
    if p1 > 3: break
    f1 = Fraction(p1+1, p1)
    for i2 in range(i1+1, len(primes)):
        p2 = primes[i2]
        f2 = f1 * Fraction(p2+1, p2)
        ub2 = f2 * Fraction(p2+3, p2+2) * Fraction(p2+5, p2+4) * Fraction(p2+7, p2+6)
        if ub2 < 2: break
        for i3 in range(i2+1, len(primes)):
            p3 = primes[i3]
            f3 = f2 * Fraction(p3+1, p3)
            ub3 = f3 * Fraction(p3+3, p3+2) * Fraction(p3+5, p3+4)
            if ub3 < 2: break
            for i4 in range(i3+1, len(primes)):
                p4 = primes[i4]
                f4 = f3 * Fraction(p4+1, p4)
                ub4 = f4 * Fraction(p4+3, p4+2)
                if ub4 < 2: break
                num, den = f4.numerator, f4.denominator
                max_p5 = num // (2*den - num) # f4 < 2 always for omega=4
                for i5 in range(i4+1, len(primes)):
                    p5 = primes[i5]
                    if p5 > max_p5: break
                    count_5 += 1
                    res, A = is_pseudo_exact((p1, p2, p3, p4, p5))
                    assert res, f"Weird 5-prime: {(p1, p2, p3, p4, p5)}"

# 2. Check omega = 6 primitive odd squarefree abundant (exact Fraction bounds)
count_6 = 0
max_p6_seen = 0
for i1, p1 in enumerate(primes):
    if p1 > 5: break
    f1 = Fraction(p1+1, p1)
    for i2 in range(i1+1, len(primes)):
        p2 = primes[i2]
        f2 = f1 * Fraction(p2+1, p2)
        ub2 = f2 * Fraction(p2+3, p2+2) * Fraction(p2+5, p2+4) * Fraction(p2+7, p2+6) * Fraction(p2+9, p2+8)
        if ub2 < 2: break
        for i3 in range(i2+1, len(primes)):
            p3 = primes[i3]
            f3 = f2 * Fraction(p3+1, p3)
            ub3 = f3 * Fraction(p3+3, p3+2) * Fraction(p3+5, p3+4) * Fraction(p3+7, p3+6)
            if ub3 < 2: break
            for i4 in range(i3+1, len(primes)):
                p4 = primes[i4]
                f4 = f3 * Fraction(p4+1, p4)
                if f4 >= 2: continue
                ub4 = f4 * Fraction(p4+3, p4+2) * Fraction(p4+5, p4+4)
                if ub4 < 2: break
                for i5 in range(i4+1, len(primes)):
                    p5 = primes[i5]
                    f5 = f4 * Fraction(p5+1, p5)
                    if f5 >= 2: continue
                    num, den = f5.numerator, f5.denominator
                    max_p6 = num // (2*den - num)
                    if max_p6 <= p5: break
                    assert max_p6 < 40000, f"max_p6={max_p6} exceeds sieve!"
                    for i6 in range(i5+1, len(primes)):
                        p6 = primes[i6]
                        if p6 > max_p6: break
                        if p6 > max_p6_seen: max_p6_seen = p6
                        count_6 += 1
                        res, A = is_pseudo_exact((p1,p2,p3,p4,p5,p6))
                        assert res, f"Weird 6-prime: {(p1,p2,p3,p4,p5,p6)}"

print(f"ALL EXACT: {count_5} (omega=5) and {count_6} (omega=6, max_p6={max_p6_seen}) are pseudoperfect. 0 weird.")
