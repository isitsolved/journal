"""Exact verification for the note "Four congruences of Sun's Conjecture 22 for every n".

Standard library only. Every check raises AssertionError on failure. Run: python3 verify.py
Lemma and equation numbers refer to the note.
"""
import time
from fractions import Fraction as Fr
from math import comb

# ---------------------------------------------------------------- basic helpers


def vp(x, p):
    x = Fr(x)
    if x == 0:
        return 10**9
    v, a, b = 0, x.numerator, x.denominator
    while a % p == 0:
        a //= p
        v += 1
    while b % p == 0:
        b //= p
        v -= 1
    return v


def eps_of(p):
    return 1 if p % 4 == 1 else -1


def gbinom(z, j):
    r = Fr(1)
    for i in range(j):
        r = r * (z - i) / (i + 1)
    return r


def B(L, z):
    """B_L(z) = sum_{0 <= j < L} binom(z, j)^2."""
    s, t = Fr(0), Fr(1)
    for j in range(L):
        if j:
            t = t * (z - j + 1) / j
        s += t * t
    return s


def bernoulli(N):
    Bn = [Fr(0)] * (N + 1)
    Bn[0] = Fr(1)
    for m in range(1, N + 1):
        Bn[m] = -sum(comb(m + 1, k) * Bn[k] for k in range(m)) / Fr(m + 1)
    return Bn


def euler(N):
    E = [Fr(0)] * (N + 1)
    E[0] = Fr(1)
    for m in range(2, N + 1, 2):
        E[m] = -sum(comb(m, k) * E[k] for k in range(0, m, 2))
    return E


def H(r, m, p=None):
    """H_r(m) = sum_{1 <= i <= m} i^-r; with p given, only i prime to p (H_r^*)."""
    return sum(Fr(1, i**r) for i in range(1, m + 1) if p is None or i % p)


def primes(lo, hi):
    return [q for q in range(lo, hi + 1) if all(q % d for d in range(2, int(q**0.5) + 1))]


def b(l):
    return Fr(comb(2 * l, l), 16**l)


def C(n):
    return Fr(comb(n - 1, (n - 1) // 2), 4 ** (n - 1))


def units(K, p, odd_only=False):
    r = 1
    for m in range(1, K + 1):
        if m % p and (m % 2 or not odd_only):
            r *= m
    return r


# ---------------------------------------------------------------- Sun's left sides, from the definitions


def sun_lhs(item, p, n):
    eps = eps_of(p)
    if item in ("2.15", "2.17"):
        (u, v), base = ((6, 1), 256) if item == "2.15" else ((42, 5), 4096)
        S = lambda m: sum(Fr((u * k + v) * comb(2 * k, k) ** 3, base**k) for k in range(m))
        return Fr(base ** (n - 1), (p * n) ** 3 * comb(2 * n - 1, n - 1) ** 3) * (S(p * n) - eps * p * S(n))
    (u, v), base, pre = ((6, 1), 256, 16) if item == "2.21" else ((42, 5), 4096, 64)
    F = lambda m: sum(Fr((u * k + v) * comb(2 * k, k) ** 3, base**k) for k in range((m - 1) // 2 + 1))
    return Fr(pre ** (n - 1), (p * n) ** 4 * comb(n - 1, (n - 1) // 2) ** 3) * (F(p * n) - eps * p * F(n))


def sun_target_ok(item, p, n):
    eps = eps_of(p)
    lhs = sun_lhs(item, p, n)
    if item in ("2.15", "2.17"):
        return vp(lhs + euler(p)[p - 3], p) >= 1
    if item == "2.21":
        return vp(lhs - eps * Fr(7, 24) * bernoulli(p)[p - 3], p) >= 1
    return vp(lhs + Fr(3, 4) * eps * H(1, p - 1) / p**2, p) >= 2


# ---------------------------------------------------------------- [1] Section 2


def check_section2():
    # Lemma 2.1 at rational points
    for m in range(1, 12):
        for z in (Fr(7, 3), Fr(-5, 2), Fr(11, 2), Fr(13)):
            assert z * B(m, z) == (4 * z - 2) * B(m - 1, z - 1) + (z + 2 * m - 2) * gbinom(z - 1, m - 1) ** 2
    SJ = SK = Fr(0)
    for m in range(0, 41):
        assert SJ == 8 * m * b(m) * B(m, Fr(2 * m - 1, 2))
        assert SK == 32 * m * b(m) * B(2 * m, Fr(2 * m - 1, 2))
        assert gbinom(Fr(2 * m - 1, 2), m) == Fr(comb(2 * m, m), 4**m)
        assert gbinom(Fr(2 * m - 1, 2), 2 * m) == (-1) ** m * b(m)
        assert gbinom(Fr(2 * m + 1, 2), 2 * m + 1) == (-1) ** m * b(m) / 2
        SJ += Fr((6 * m + 1) * comb(2 * m, m) ** 3, 256**m)
        SK += Fr((42 * m + 5) * comb(2 * m, m) ** 3, 4096**m)
    for n in range(1, 62, 2):
        t, x = (n - 1) // 2, Fr(n, 2)
        FJ = sum(Fr((6 * k + 1) * comb(2 * k, k) ** 3, 256**k) for k in range(t + 1))
        FK = sum(Fr((42 * k + 5) * comb(2 * k, k) ** 3, 4096**k) for k in range(t + 1))
        assert C(n) == b(t)
        assert FJ == n * C(n) * B(t + 1, x)
        assert FK == n * C(n) * (4 * B(n, x) + C(n) ** 2)
        assert (t + 1) * gbinom(x, t + 1) == x * 4**t * C(n)
        assert 4 * gbinom(x, n) ** 2 == C(n) ** 2
    return True


# ---------------------------------------------------------------- [2] Section 3


def check_section3():
    for p in primes(5, 97):
        eps, h = eps_of(p), (p - 1) // 2
        P = {k: H(k, p - 1) for k in range(1, 6)}
        Bn, En = bernoulli(p), euler(p)
        U = P[2] / p
        assert vp(P[1], p) >= 2
        assert vp(U - Fr(2, 3) * Bn[p - 3], p) >= 1  # Glaisher
        if p >= 7:
            assert vp(2 * P[1] + p * P[2], p) >= 4
            assert vp(P[3], p) >= 2
        sig = sum(Fr(1, i * i * comb(2 * i, i)) for i in range(1, h + 1))
        A = sum(Fr((-1) ** j, j * j) for j in range(1, h + 1))
        Cs = sum((Fr((-1) ** j, j * j) for j in range(1, h // 3 + 1)), Fr(0))
        assert vp(sig - (Cs / 3 - A), p) >= 1 and vp(Cs - 5 * A, p) >= 1
        assert vp(A - 2 * eps * En[p - 3], p) >= 1
        assert vp(sig - Fr(4, 3) * eps * En[p - 3], p) >= 1  # Lemma 3.3
    # Lemma 3.2 for odd N divisible by p
    for p in (5, 7, 11, 13):
        for N in range(p, 40 * p, 2 * p):
            u2, u3 = H(2, (N - 1) // 2, p), H(3, (N - 1) // 2, p)
            D = H(2, N - 1, p)
            assert vp(D - 2 * u2 - 2 * N * u3, p) >= 2 * vp(N, p)
            assert vp(D - u2 / 2 - N * u3 / 4, p) >= 2 * vp(N, p)
            assert vp(u2 - Fr(7, 2) * D, p) >= 2 * vp(N, p)
    return True


# ---------------------------------------------------------------- truncated series (Sections 4 and 5)

DEG = 16


def smul(a, c):
    out = [Fr(0)] * DEG
    for i, x in enumerate(a):
        if x:
            for j in range(DEG - i):
                out[i + j] += x * c[j]
    return out


def sinv(a):
    r = [Fr(0)] * DEG
    r[0] = 1 / a[0]
    for k in range(1, DEG):
        r[k] = -sum(a[j] * r[k - j] for j in range(1, k + 1)) / a[0]
    return r


def sadd(a, c, s=1):
    return [x + s * y for x, y in zip(a, c)]


def sconst(c):
    return [Fr(c)] + [Fr(0)] * (DEG - 1)


def sbinom(scale, shift, j):
    """binom(scale*X + shift, j) as a truncated series."""
    r = sconst(1)
    for i in range(j):
        r = smul(r, [Fr(shift - i, i + 1), Fr(scale, i + 1)] + [Fr(0)] * (DEG - 2))
    return r


def sB(L, scale, shift, start=0):
    s = sconst(0)
    for j in range(start, L):
        t = sbinom(scale, shift, j)
        s = sadd(s, smul(t, t))
    return s


def T_series(p, K=40):
    """T = sum_k (-1)^(k-1) p^k P_k sigma_k(X)/k, truncated at k <= K (error of valuation > 30)."""
    Bn = bernoulli(K + 2)
    T = [Fr(0)] * DEG
    for k in range(1, K + 1):
        Pk = H(k, p - 1)
        for j in range(k + 1):
            e = k + 1 - j
            if e < DEG:
                T[e] += (-1) ** (k - 1) * Fr(p) ** k * Pk / k * comb(k + 1, j) * Bn[j] / (k + 1)
    return T


def sexp(Y):
    r, term = sconst(1), sconst(1)
    for m in range(1, DEG):
        term = [c / m for c in smul(term, Y)]
        r = sadd(r, term)
    return r


def seval(s, x):
    return sum(c * x**k for k, c in enumerate(s))


PREC = 25  # valuations above this are treated as exact zeros of the truncated series


def check_section4():
    for p in (5, 7, 11, 13):
        d = 4 if p == 5 else 5
        T = T_series(p)
        assert all(vp(c, p) >= PREC for c in T[0::2]), "T odd"
        assert all(vp(c, p) >= 3 for c in T), "T in p^3 Z_p<X>"
        assert all(vp(c, p) >= d for k, c in enumerate(T) if k >= 5 and not (p == 5 and k == 5))
        if p == 5:
            assert vp(5 * T[5], p) >= 4
        R = sexp([T[k] * (2**k - 2) for k in range(DEG)])
        g = 6 * T[3]
        assert R[3] == g and all(vp(R[k], p) >= PREC for k in (1, 2, 4))
        assert all(vp(R[k], p) >= d for k in range(5, DEG))
        assert vp(g + p**2 * H(2, p - 1), p) >= d
        # T'' = gX + p^d X^3 u
        T2 = [(k + 2) * (k + 1) * T[k + 2] for k in range(DEG - 2)]
        assert T2[1] == g and all(vp(c, p) >= d for k, c in enumerate(T2) if k >= 3)
        # Lemmas 4.3 and 4.4: values at integers and half-integers agree with the series
        for a in range(0, 4):
            assert vp(seval(R, Fr(a)) - Fr(comb(2 * p * a, p * a), comb(2 * a, a)), p) >= 14
        for N in range(1, 5):
            y = Fr(2 * N - 1, 2)
            assert vp(seval(R, y) - R_half(p, N), p) >= 14
    # exact half-integer identities (Lemma 4.4 and its corollaries) on a grid
    for p in (5, 7, 11, 13, 17):
        eps, h = eps_of(p), (p - 1) // 2
        for N in range(1, 16):
            K = p * (2 * N - 1)
            assert R_half(p, N) == eps * Fr(2 ** ((p - 1) * (2 * N - 1)) * units(K, p), units(K, p, True) ** 2)
            n = 2 * N - 1
            assert C(p * n) / C(n) == eps / R_half(p, N)
            y = Fr(2 * N - 1, 2)
            Rh = R_half(p, N)
            for i in range(1, h + 1):
                Rh *= 4 - Fr(2) / (p * y + i)
            assert Rh == eps * b(N) / b(p * N)
    return True


def W(p, X):
    r = Fr(1)
    for i in range(1, p):
        r *= 1 + Fr(p) * X / i
    return r


def R_half(p, N):
    """R(N - 1/2) from R(-1/2) = W(-1/2) and R(X+1) = R(X) W(2X) W(2X+1) / W(X)^2 (Lemma 4.4)."""
    r = W(p, Fr(-1, 2))
    for k in range(N):
        X = Fr(2 * k - 1, 2)
        r = r * W(p, 2 * X) * W(p, 2 * X + 1) / W(p, X) ** 2
    return r


def check_section5(cases):
    out = []
    for p, Ls in cases:
        d, h = (4 if p == 5 else 5), (p - 1) // 2
        T = T_series(p)
        R = sexp([T[k] * (2**k - 2) for k in range(DEG)])
        g = R[3]
        for L in Ls:
            den_inv = sinv(smul(sbinom(1, -1, L - 1), sbinom(1, -1, L - 1)))  # L^2 binom(X,L)^2 = X^2 binom(X-1,L-1)^2

            def quotient(num):
                assert all(vp(c, p) >= PREC for c in num[:2])
                return smul(num[2:] + [Fr(0), Fr(0)], den_inv)[: DEG - 4]

            BL = sB(L, 1, 0)
            Q = quotient(sadd(sB(p * L, p, 0), smul(R, BL), -1))
            # Proposition 5.2: degree <= 1 mod p^4, <= 2 mod p^5 (p >= 7); Q(0) = p^2 H_2^*(pL - 1)
            assert all(vp(c, p) >= 4 for c in Q[2:])
            assert d == 4 or all(vp(c, p) >= 5 for c in Q[3:])
            assert vp(Q[0] - p * p * H(2, p * L - 1, p), p) >= PREC
            # Lemma 5.3: Q == g(2X - L) mod p^4
            assert vp(Q[0] + g * L, p) >= 4 and vp(Q[1] - 2 * g, p) >= 4
            # Lemma 5.4: every cutoff M with p(L-1) < M <= pL
            for M in range(p * (L - 1) + 1, p * L + 1):
                QM = quotient(sadd(sB(M, p, 0), smul(R, BL), -1))
                assert all(vp(c, p) >= 4 for c in QM[2:])
                assert vp(QM[0] - p * p * H(2, M - 1, p), p) >= PREC
                if M == p * L - h:  # Remark 6.2: slope of the shortened quotient
                    assert vp(QM[1] + Fr(7, 2) * p**3 * H(2, p - 1) / p, p) >= 4
            # Lemma 5.6: shifted quotients, Q[h] == -3 p^2 eps sigma mod p^3, a constant
            Ra = R[:]
            for a in range(1, h + 1):
                Ra = smul(Ra, sadd(sconst(4), sinv([Fr(a), Fr(p)] + [Fr(0)] * (DEG - 2)), -2))
                Qa = quotient(sadd(sB(p * L, p, a), smul(Ra, BL), -1))
                assert all(vp(c, p) >= 3 for c in Qa[1:])
            sig = sum(Fr(1, i * i * comb(2 * i, i)) for i in range(1, h + 1))
            assert vp(Qa[0] + 3 * p * p * eps_of(p) * sig, p) >= 3
            out.append((p, L))
    return out


# ---------------------------------------------------------------- [5] Section 6: evaluation points and theorems


def check_points(p, n):
    eps, h = eps_of(p), (p - 1) // 2
    s, d = vp(n, p), (4 if p == 5 else 5)
    U = H(2, p - 1) / p
    En = euler(p)
    y = Fr(2 * n - 1, 2)
    Rh = R_half(p, n)
    for i in range(1, h + 1):
        Rh *= 4 - Fr(2) / (p * y + i)
    sig = sum(Fr(1, i * i * comb(2 * i, i)) for i in range(1, h + 1))
    for L, item in ((2 * n, "2.17"), (n, "2.15")):
        Qh = (B(p * L, p * y + h) - Rh * B(L, y)) / (L * L * gbinom(y, L) ** 2)
        assert vp(Qh + 3 * p * p * eps * sig, p) >= 3
        lhs = sun_lhs(item, p, n)
        assert lhs == b(p * n) / b(n) * Qh / (4 * p * p)  # (6.3)
        assert vp(lhs + En[p - 3], p) >= 1
    if n % 2 == 0:
        return
    x = Fr(n, 2)
    Rx = R_half(p, (n + 1) // 2)
    Q = (B(p * n, p * x) - Rx * B(n, x)) / (n * n * gbinom(x, n) ** 2)
    assert vp(Q, p) >= d + 3 * s  # Lemma 5.3 (midpoint); for p = 5 the bound d + 3s still holds here
    if p > 5:
        lhs = sun_lhs("2.23", p, n)
        assert lhs == eps * (Rx**-3 - 1 + n * n * Q / Rx) / (p * n) ** 3  # (6.1)
        assert vp(lhs + Fr(3, 4) * eps * H(1, p - 1) / p**2, p) >= 2
    L, M = (n + 1) // 2, (p * n + 1) // 2
    assert B(M, p * n) == Fr(comb(2 * p * n, p * n), comb(2 * n, n)) * B(L, n)  # Lemma 5.5
    q = (B(M, p * x) - Rx * B(L, x)) / (L * L * gbinom(x, L) ** 2)
    u2, D = H(2, (p * n - 1) // 2, p), H(2, p * n - 1, p)
    assert vp(q - p * p * u2 / 2, p) >= 4 + 2 * s
    assert vp(D - p * n * U, p) >= s + d - 2
    lhs = sun_lhs("2.21", p, n)
    assert lhs == eps * q / (4 * p**3 * n * Rx)  # (6.2)
    assert vp(lhs - eps * Fr(7, 24) * bernoulli(p)[p - 3], p) >= 1


GRID = {5: list(range(1, 31)) + [45, 50, 75], 7: list(range(1, 22)) + [35, 49, 63],
        11: list(range(1, 16)) + [33, 55], 13: list(range(1, 12)) + [39]}


def main():
    t0 = time.time()
    print("[1] Section 2 (Lemmas 2.1, 2.2; m <= 40, odd n <= 61):", check_section2())
    print("[2] Section 3 (Lemmas 3.1, 3.3 for primes 5..97; Lemma 3.2 for p <= 13, N < 40p):", check_section3())
    print("[3] Section 4 (Lemmas 4.1-4.4; series for p = 5, 7, 11, 13; half-integer identities p <= 17, N <= 15):",
          check_section4())
    cases = check_section5([(5, [1, 2, 3, 5, 6, 10]), (7, [1, 2, 6, 7]), (11, [2, 3])])
    print("[4] Section 5 (Proposition 5.2, Lemmas 5.3, 5.4, 5.6, Remark 6.2, coefficientwise) for (p, L) in", cases, ": True")
    pts = [(p, n) for p, ns in GRID.items() for n in ns]
    for p, n in pts:
        check_points(p, n)
    hard = [(p, n) for p, n in pts if n % 2 and vp(comb(n - 1, (n - 1) // 2), p) > 0]
    print(f"[5] Section 6 (evaluation-point lemmas, exact formulas (6.1), (6.2), (6.3), Theorem 1.1) at {len(pts)} pairs (p, n);"
          f" p | n in {sum(1 for p, n in pts if n % p == 0)} of them; p | binom(n-1,(n-1)/2) in {hard}: True")
    count = {"2.15": 0, "2.17": 0, "2.21": 0, "2.23": 0}
    for p in primes(5, 23):
        for n in range(1, 300 // p + 1):
            for item in count:
                if (item in ("2.21", "2.23") and n % 2 == 0) or (item == "2.23" and p == 5):
                    continue
                assert sun_target_ok(item, p, n), (item, p, n)
                count[item] += 1
    print("[6] Sun's (2.15), (2.17), (2.21), (2.23) from the definitions, 5 <= p <= 23, pn <= 300:", count, ": True")
    print(f"all checks passed in {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
