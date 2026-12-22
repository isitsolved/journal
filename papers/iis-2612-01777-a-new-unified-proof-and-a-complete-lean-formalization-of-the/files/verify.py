"""Exact checks for Conjecture 1.1 of Anakha V and C. Ray, arXiv:2612.27984
(posed by Lin and Liu): sigma mex_2^o(a n + b) = 0 (mod 2^k) for
(a,b,k) in {(10,2,2),(10,6,2),(14,2,2),(14,10,2),(14,12,2),(8,6,3),(8,7,4)}.

Integer arithmetic only.

Part 1. Brute force from the definition for n <= BRUTE: enumerate every
bipartition (pi1, pi2) of n, take mex_2 = min(mex pi1, mex pi2), and sum the
odd values. Compare with the generating function
    sum sigma mex_2^o(n) q^n = (1/(q;q)^2) * sum_{m>=0} (2m+1)(q^{2m(2m+1)} - q^{(2m+1)(2m+2)})
(Lin-Liu; eq. (2.8) of arXiv:2612.27984 with l = 2), with exact integers.

Part 2. Exact integers up to N_EXACT: all seven congruences, from the
generating function.

Part 3. Residues modulo 2^20 up to N_MOD (numpy, int64, no floating point):
all seven congruences, plus the intermediate congruences used in the proof of
Theorem 1.2: sigma(4n+2) = 0 (mod 4) and sigma(4n) = [q^n](q;q)_inf (mod 4).

Usage: python code/verify.py [BRUTE] [N_EXACT] [N_MOD]
"""
import sys

CASES = [(10, 2, 2), (10, 6, 2), (14, 2, 2), (14, 10, 2), (14, 12, 2), (8, 6, 3), (8, 7, 4)]
# The list proved in lean/Solution/FiniteChecks.lean (sigmaMexTwoOdd_values), n = 0..16.
LEAN_VALUES = [1, 2, 4, 8, 15, 26, 48, 80, 135, 220, 356, 560, 876, 1342, 2040, 3056, 4540]


def partitions(n, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield ()
        return
    for k in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest


def mex(parts):
    s = set(parts)
    m = 1
    while m in s:
        m += 1
    return m


def brute_sigma_odd(n):
    total = 0
    for a in range(n + 1):
        mexes_b = [mex(p) for p in partitions(n - a)]
        for p1 in partitions(a):
            m1 = mex(p1)
            for m2 in mexes_b:
                m = min(m1, m2)
                if m % 2 == 1:
                    total += m
    return total


def inv_euler_sq(N):
    """Exact coefficients of 1/(q;q)_inf^2 up to q^N."""
    a = [0] * (N + 1)
    a[0] = 1
    for _ in range(2):
        for k in range(1, N + 1):
            for n in range(k, N + 1):
                a[n] += a[n - k]
    return a


def theta_part(N):
    """Coefficients of sum_{m>=0} (2m+1)(q^{2m(2m+1)} - q^{(2m+1)(2m+2)}) up to q^N."""
    t = [0] * (N + 1)
    m = 0
    while 2 * m * (2 * m + 1) <= N:
        t[2 * m * (2 * m + 1)] += 2 * m + 1
        e = (2 * m + 1) * (2 * m + 2)
        if e <= N:
            t[e] -= 2 * m + 1
        m += 1
    return t


def sigma_exact(N):
    a = inv_euler_sq(N)
    t = theta_part(N)
    nz = [(e, c) for e, c in enumerate(t) if c]
    s = [0] * (N + 1)
    for n in range(N + 1):
        s[n] = sum(c * a[n - e] for e, c in nz if e <= n)
    return s


def check_cases(s, N, label):
    ok = True
    for (a, b, k) in CASES:
        cnt = 0
        for n in range((N - b) // a + 1):
            v = s[a * n + b]
            if v % (2 ** k) != 0:
                print(f"  FAIL {label}: ({a},{b},{k}) at n={n}: value mod 2^k = {v % 2**k}")
                ok = False
            cnt += 1
        print(f"  ({a},{b},{k}): checked {cnt} values (a n + b <= {N}) [{label}]")
    return ok


def sigma_mod(N, M):
    import numpy as np
    # p(n) mod M by Euler's pentagonal recurrence
    p = [0] * (N + 1)
    p[0] = 1
    pent = []
    j = 1
    while True:
        g1 = j * (3 * j - 1) // 2
        if g1 > N:
            break
        sign = 1 if j % 2 == 1 else -1
        pent.append((g1, sign))
        g2 = j * (3 * j + 1) // 2
        if g2 <= N:
            pent.append((g2, sign))
        j += 1
    for n in range(1, N + 1):
        acc = 0
        for g, sg in pent:
            if g > n:
                break
            acc += sg * p[n - g]
        p[n] = acc % M
    P = np.array(p, dtype=np.int64)
    # 1/(q;q)^2 = p * p, convolution mod M in blocks to stay inside int64
    # (each product < M^2 = 2^40, at most N+1 terms: fine for N < 2^22)
    assert M <= 2 ** 20 and N < 2 ** 22
    A = np.convolve(P, P)[: N + 1] % M
    t = theta_part(N)
    S = np.zeros(N + 1, dtype=np.int64)
    for e, c in enumerate(t):
        if c:
            S[e:] = (S[e:] + (c % M) * A[: N + 1 - e]) % M
    return [int(x) for x in S], p


def main():
    BRUTE = int(sys.argv[1]) if len(sys.argv) > 1 else 22
    N_EXACT = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
    N_MOD = int(sys.argv[3]) if len(sys.argv) > 3 else 100000
    allok = True

    print(f"Part 1: brute force from the definition, n <= {BRUTE}")
    s = sigma_exact(max(BRUTE, N_EXACT))
    for n in range(BRUTE + 1):
        b = brute_sigma_odd(n)
        if b != s[n]:
            print(f"  MISMATCH at n={n}: brute {b}, generating function {s[n]}")
            allok = False
    print("  brute force agrees with the generating function" if allok else "  DISAGREEMENT")
    print("  first values:", s[:17])
    same = s[:17] == LEAN_VALUES
    print("  equal to the list in Solution.sigmaMexTwoOdd_values:", same)
    allok &= same

    print(f"Part 2: exact integers, n <= {N_EXACT}")
    allok &= check_cases(s, N_EXACT, "exact")

    print(f"Part 3: residues mod 2^20, n <= {N_MOD}")
    M = 2 ** 20
    sm, p = sigma_mod(N_MOD, M)
    for n in range(N_EXACT + 1):
        if sm[n] != s[n] % M:
            print(f"  MISMATCH between exact and modular computation at n={n}")
            allok = False
    allok &= check_cases(sm, N_MOD, "mod 2^20")
    # intermediate congruences of the proof of Theorem 1.2
    bad = [n for n in range((N_MOD - 2) // 4 + 1) if sm[4 * n + 2] % 4]
    print(f"  sigma(4n+2) = 0 mod 4 for 4n+2 <= {N_MOD}: {'yes' if not bad else 'NO ' + str(bad[:5])}")
    allok &= not bad
    # (q;q)_inf coefficients
    f1 = [0] * (N_MOD // 4 + 1)
    j = 0
    while True:
        done = True
        for kk in ([j, -j] if j else [0]):
            e = kk * (3 * kk + 1) // 2
            if e < len(f1):
                f1[e] += (-1) ** (kk % 2)
                done = False
        if done:
            break
        j += 1
    bad = [n for n in range(len(f1)) if 4 * n <= N_MOD and (sm[4 * n] - f1[n]) % 4]
    print(f"  sigma(4n) = [q^n](q;q)_inf mod 4 for 4n <= {N_MOD}: {'yes' if not bad else 'NO ' + str(bad[:5])}")
    allok &= not bad
    # 2-adic valuation profile: are the moduli sharp?
    for (a, b, k) in CASES:
        hit = [n for n in range((N_MOD - b) // a + 1) if sm[a * n + b] % (2 ** (k + 1))]
        print(f"  ({a},{b},{k}): sigma(a n + b) not divisible by 2^{k+1} first at n = {hit[0] if hit else None}")
    print("ALL CHECKS PASSED" if allok else "SOME CHECK FAILED")


if __name__ == "__main__":
    main()
