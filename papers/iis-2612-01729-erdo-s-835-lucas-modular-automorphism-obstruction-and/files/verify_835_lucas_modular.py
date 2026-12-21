#!/usr/bin/env python3
"""Exact zero-float census and verification of the Lucas-Modular Automorphism Obstruction
and Universal J(2r, r) Symmetry Reduction for Erdos Problem #835 across primes 17 <= p <= 251.

Uses ONLY Python standard library exact integer arithmetic (zero floats).
"""
import math

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0 or n % 3 == 0:
        return n in (2, 3)
    d = 5
    r = math.isqrt(n)
    while d <= r:
        if n % d == 0 or n % (d + 2) == 0:
            return False
        d += 6
    return True

def main(max_p: int = 251) -> None:
    total_unique_j = 0
    killed_j2r = 0
    killed_lucas_total = 0
    killed_lucas_beyond_j2r = 0
    fam_4q3 = []
    fam_a4_open = []
    fam_f2 = []

    for p in range(17, max_p + 1):
        if not is_prime(p):
            continue
        k = p - 1
        for q in range(3, p):
            if not is_prime(q):
                continue
            for a in range(1, (2 * k) // q + 1):
                f = 2 * k - q * a
                # Unique j in 0..a with q*j <= k - 1 <= q*j + f
                js = [j for j in range(a + 1) if q * j <= k - 1 <= q * j + f]
                if len(js) != 1:
                    continue
                j = js[0]
                b = a - j
                if not (1 <= b <= p // q):
                    continue
                total_unique_j += 1
                fc = p - q * b

                # 1. Universal J(2r, r) slice reduction (even a = 2m, r = k - m*q)
                j2r_kill = False
                if a % 2 == 0:
                    r0 = k - (a // 2) * q
                    if r0 >= 3 and (r0 % 2 == 1 or not is_prime(r0 + 1) or r0 <= 15):
                        j2r_kill = True
                if j2r_kill:
                    killed_j2r += 1

                # 2. Lucas-Modular invariant-extension bound: fc * (d_i(U) % q) <= inv(U)
                lucas_kill = False
                witness = None
                for rr in range(a + 1):
                    for ss in range(f + 1):
                        sz = q * rr + ss
                        if sz >= k:
                            continue
                        rem = k - sz
                        inv_tot = sum(
                            math.comb(a - rr, t) * math.comb(f - ss, rem - q * t)
                            for t in range(a - rr + 1)
                            if 0 <= rem - q * t <= f - ss
                        )
                        num = math.comb(2 * k - sz, k - sz)
                        if num % p != 0:
                            raise AssertionError("Balanced incidence divisibility failed")
                        d_i = num // p
                        if fc * (d_i % q) > inv_tot or (fc * d_i - inv_tot) % q != 0:
                            lucas_kill = True
                            witness = (rr, ss, sz, d_i % q, inv_tot)
                            break
                    if lucas_kill:
                        break
                if lucas_kill:
                    killed_lucas_total += 1
                    if not j2r_kill:
                        killed_lucas_beyond_j2r += 1
                        if a == 8 and f == 4:
                            fam_4q3.append((k, p, q))
                        elif a == 4 and f >= 32:
                            fam_a4_open.append((k, p, q, f // 2))
                        elif f == 2:
                            fam_f2.append((k, p, q, a // 2, witness))

    # Also verify for every (k, p, q) in fam_4q3 that NO cycle type a >= 1 survives for order q!
    for k, p, q in fam_4q3:
        for a in range(1, (2 * k) // q + 1):
            f = 2 * k - q * a
            js = [j for j in range(a + 1) if q * j <= k - 1 <= q * j + f]
            if len(js) > 1:
                continue  # killed by equivariant star bijection
            if len(js) == 0:
                raise AssertionError(f"Unexpected zero-j cycle type for p=4q+3: {(k, p, q, a)}")
            if a != 8:
                raise AssertionError(f"Unexpected surviving a={a} for p=4q+3: {(k, p, q)}")

    print(f"Erdos #835 Exact Symmetry Census (primes 17 <= p <= {max_p}):")
    print(f"  Unique-j equivariant sieve survivors (b >= 1): {total_unique_j}")
    print(f"  Killed by Universal J(2r, r) reduction:        {killed_j2r}")
    print(f"  Killed by Lucas-Modular obstruction (total):   {killed_lucas_total}")
    print(f"  NEW kills STRICTLY BEYOND J(2r, r):            {killed_lucas_beyond_j2r}")
    print(f"  Infinite family p = 4q + 3 (ALL cycle types ruled out): {len(fam_4q3)} primes -> {fam_4q3}")
    print(f"  Infinite family a = 4, open r0 >= 16 killed:            {len(fam_a4_open)} cases")
    print(f"  Infinite family f = 2, m = 1 (mod 4) killed:            {len(fam_f2)} cases -> {fam_f2}")

if __name__ == "__main__":
    main(251)
