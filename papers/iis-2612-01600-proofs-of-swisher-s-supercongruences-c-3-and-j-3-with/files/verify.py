"""Exact checks for the note on Swisher's (C.3) and (J.3).

Standard library only. Every check is in exact rational arithmetic or in
residues modulo prime powers, and raises AssertionError on failure.
Numbering follows the note.
"""
from fractions import Fraction as Fr
from math import comb

PRIMES = [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]


# ---------- basic helpers ----------

def vp(x, p):
    x = Fr(x)
    if x == 0:
        return 10 ** 9
    v, a, b = 0, x.numerator, x.denominator
    while a % p == 0:
        a //= p
        v += 1
    while b % p == 0:
        b //= p
        v -= 1
    return v


def cong(a, b, p, e):
    return vp(Fr(a) - Fr(b), p) >= e


def residue(x, p):
    x = Fr(x)
    assert x.denominator % p != 0
    return x.numerator * pow(x.denominator, -1, p) % p


def bernoulli(n):
    B = [Fr(1)]
    for m in range(1, n + 1):
        B.append(-sum(comb(m + 1, j) * B[j] for j in range(m)) / (m + 1))
    return B[n]


def poch(a, k):
    out = Fr(1)
    for i in range(k):
        out *= a + i
    return out


def gbinom(x, j):
    out = Fr(1)
    for i in range(j):
        out = out * (x - i) / (i + 1)
    return out


def c(k):
    return Fr(comb(2 * k, k), 4 ** k)


def Cn(n):
    t = (n - 1) // 2
    return Fr(comb(2 * t, t), 16 ** t)


def FC(n):
    return sum((4 * k + 1) * c(k) ** 4 for k in range((n - 1) // 2 + 1))


def SC(N):
    return sum((4 * k + 1) * c(k) ** 4 for k in range(N))


def FJ(n):
    return sum((6 * k + 1) * c(k) ** 3 / 4 ** k for k in range((n - 1) // 2 + 1))


def SJ(N):
    return sum((6 * k + 1) * c(k) ** 3 / 4 ** k for k in range(N))


def H(d, j, p):
    """H_d(j): sum of k^-d over 1 <= k < j, p not dividing k."""
    return sum((Fr(1, k ** d) for k in range(1, j) if k % p), Fr(0))


# ---------- the product sums Z of Section 4 ----------
# A parameter set is (f, g, w, kappa) with kappa = 7/2 - 3 gamma + 9 alpha/4 + 21 beta/8.

def make(fa, fb, ga, gb, wa, wb, alpha, beta, gamma):
    """f, g, w are products of (1 + a x)^e over the listed (a, e) pairs."""
    def prod(pairs):
        def F(x):
            out = Fr(1)
            for a, e in pairs:
                out *= (1 + a * x) ** e
            return out
        return F
    kappa = Fr(7, 2) - 3 * gamma + Fr(9, 4) * alpha + Fr(21, 8) * beta
    return prod(fa + fb), prod(ga + gb), prod(wa + wb), kappa


half = Fr(1, 2)
PARAMS = {
    # name: (f, g, w, kappa)
    "J": make([(-half, 2)], [], [], [], [], [], -1, 0, 0),
    "C": make([(-1, 1)], [], [(-2, -1)], [], [(-half, -1)], [], -1, 2, half),
    "S1": make([(Fr(3, 2), 1)], [(-half, -1)], [(-1, 1)], [(3, -1)], [(-half, -1)], [(half, -1)], 2, -4, 0),
    "S2": make([(half, 1)], [(-Fr(3, 2), -1)], [(-3, 1)], [(1, -1)], [(-Fr(3, 2), -1)], [(-half, -1)], 2, -4, 2),
}
KAPPA_EXPECTED = {"J": Fr(5, 4), "C": Fr(5), "S1": Fr(-5, 2), "S2": Fr(-17, 2)}


def Z(n, prm):
    f, g, w, _ = prm
    t = (n - 1) // 2
    total, b = Fr(0), Fr(1)
    for j in range(1, t + 1):
        b *= g(Fr(n, 2 * j - 1))
        total += Fr(n, j) ** 2 * w(Fr(n, j)) * b
        b *= f(Fr(n, j))
    return total


# ---------- [1] exact identities (Section 2) ----------

def check_identities():
    # Lemma 2.1 (J): F_J(n) = n C_n W_n, W_n = sum_{j<=t} binom(n/2,j)^2 = 1 + Z_J(n)/4.
    for n in range(1, 62, 2):
        t = (n - 1) // 2
        W = sum(gbinom(Fr(n, 2), j) ** 2 for j in range(t + 1))
        assert FJ(n) == n * Cn(n) * W
        assert W == 1 + Z(n, PARAMS["J"]) / 4
    # the one-step relation behind Lemma 2.1
    for zz in [Fr(2 * L + 1, 2) for L in range(8)] + [Fr(7, 3), Fr(-5, 11)]:
        for j in range(0, 9):
            aj, aj1 = gbinom(zz - 1, j), (gbinom(zz - 1, j - 1) if j else Fr(0))
            assert zz * gbinom(zz, j) ** 2 == (zz + 2 * j) * aj ** 2 + (3 * zz - 2 * j) * aj1 ** 2
    # Lemma 2.2: sum_k (4k+1) u_M(k) = 1, and its certificate (polynomial form).
    for M in range(0, 26):
        u = lambda k: poch(half, k) ** 2 * poch(-M, k) * poch(M + 1, k) / (
            (2 * M + 1) * poch(1, k) ** 2 * poch(half - M, k) * poch(Fr(3, 2) + M, k))
        assert sum((4 * k + 1) * u(k) for k in range(M + 1)) == 1
    for k in range(-6, 7):
        for M in range(-6, 7):
            assert (2 * k + 1) ** 2 * (M * M - k * k) + k * k * ((2 * k + 1) ** 2 - 4 * M * M) == (4 * k + 1) * M * M
    # Lemma 2.3: F_C(2N+1) = 2(2N+1)^2 c_N^2 sum_j c_{N-j} c_{N+j+1}/(2j+1), and the two closed forms.
    for N in range(0, 31):
        q = 2 * N + 1
        assert FC(q) == 2 * q * q * c(N) ** 2 * sum(c(N - j) * c(N + j + 1) / (2 * j + 1) for j in range(N + 1))
        for j in range(N + 1):
            u = 2 * j + 1
            D = Fr(1)
            for l in range(1, N + 1):
                D *= 1 - Fr(u * u, 4 * l * l)
            assert D == 2 * (-1) ** j * poch(half, N - j) * poch(half, N + j + 1) / (u * poch(1, N) ** 2)
            Lw = Fr(1)
            for i in range(N + 1):
                if i != j:
                    Lw *= Fr((2 * i + 1) ** 2, (2 * i + 1) ** 2 - u * u)
            assert u * D * Lw == 2 * q * q * c(N) ** 2 * c(N - j) * c(N + j + 1) / u
    # Lemma 2.4: centred forms.
    for n in range(1, 62, 2):
        P = comb(2 * n, n) * Cn(n) ** 2 / 2
        assert FC(n) == n * P * (1 + Z(n, PARAMS["C"]) / 2)
    for n in range(1, 42, 2):
        R = 2 * comb(2 * n, n) ** 2 * Cn(n) * Cn(3 * n)
        assert SC(n) == n * R * (1 + (3 * Z(n, PARAMS["S1"]) - Z(n, PARAMS["S2"])) / 4)
    for name, prm in PARAMS.items():
        assert prm[3] == KAPPA_EXPECTED[name], name
    return True


# ---------- [2] harmonic congruences (Section 3) ----------

def check_harmonic():
    for p in PRIMES:
        h = (p - 1) // 2
        U = H(2, p, p) / p
        B = bernoulli(p - 3)
        E = lambda j: H(2, j + 1, p)
        Y = sum(E(j) / j for j in range(1, p))
        X = sum(H(1, k + 1, p) / k ** 2 for k in range(1, p))
        Jh = H(3, h + 1, p)
        Yh = sum(E(j) / j for j in range(1, h + 1))
        V = sum(E(j) / (2 * j + 1) for j in range(p) if j != h)
        Vh = sum(E(j) / (2 * j + 1) for j in range(h))
        assert cong(U, Fr(2, 3) * B, p, 1) and cong(X, B, p, 1) and cong(Y, -Fr(3, 2) * U, p, 1)
        assert cong(Jh, -3 * U, p, 1) and cong(Yh, -Fr(9, 4) * U, p, 1)
        assert cong(V, -Fr(21, 4) * U, p, 1) and cong(Vh, -Fr(21, 8) * U, p, 1)
        assert cong(E(h), 0, p, 1)
        # Lemma 3.1 for j <= 3p^2 (p <= 13) or j <= 3p
        top = 3 * p * p if p <= 13 else 3 * p
        for j in range(p, top + 1, p):
            s = vp(j, p)
            assert vp(H(3, j, p), p) >= 1
            assert cong(H(2, j, p), j * U, p, s + 1)
            assert cong(H(1, j, p), -Fr(j, 2) * H(2, j, p), p, 2 * s + 1)
            assert cong(H(1, j, p), -Fr(j * j, 2) * U, p, 2 * s + 1)
        # Lemma 3.3 for odd q divisible by p
        qs = [q for q in range(p, top + 1, 2 * p)]
        for q in qs:
            s = vp(q, p)
            assert cong(H(2, (q + 1) // 2, p), Fr(7 * q, 2) * U, p, s + 1)
            assert cong(H(3, (q + 1) // 2, p), -3 * U, p, 1)
    return True


# ---------- [3] Lemma 4.1 and Lemma 5.1 ----------

LEVELS = [(5, 1), (5, 2), (5, 3), (7, 1), (7, 2), (7, 3), (11, 1), (11, 2), (13, 1), (13, 2)]


def check_lemmas():
    for p, r in LEVELS:
        n, m = p ** r, p ** (r - 1)
        U = H(2, p, p) / p
        eps = (-1) ** ((p - 1) // 2)
        for name, prm in PARAMS.items():
            Zn, Zm = Z(n, prm), Z(m, prm)
            assert vp(Zn, p) >= 1, (name, p, r)
            assert cong(Zn - Zm, n ** 3 * U * prm[3], p, 3 * r + 1), (name, p, r)
        for q in (n, 3 * n):
            assert cong(Cn(q) / (eps * Cn(q // p)), 1 + Fr(q ** 3, 8) * U, p, 3 * r + 1)
            assert cong(Fr(comb(2 * q, q), comb(2 * q // p, q // p)), 1 - q ** 3 * U, p, 3 * r + 1)
    return True


# ---------- [4] the theorems from the definitions, modulo p^(4r+2) ----------

def half_sum_mod(n, power, lin, mod):
    """sum_{k<=(n-1)/2} (lin k + 1) binom(2k,k)^power / 256^k  mod mod."""
    inv256, total, b, w = pow(256, -1, mod), 0, 1, 1
    for k in range((n - 1) // 2 + 1):
        total = (total + (lin * k + 1) * pow(b, power, mod) * w) % mod
        b = b * (2 * k + 1) * (2 * k + 2) // ((k + 1) ** 2)
        w = w * inv256 % mod
    return total


def full_sum_mod(N, power, lin, mod):
    return half_sum_mod(2 * N - 1, power, lin, mod)


def vmod(x, p, e):
    x %= p ** e
    if x == 0:
        return e
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


CASES = [(5, r) for r in range(1, 5)] + [(q, r) for q in (7, 11, 13) for r in range(1, 4)] + \
        [(q, r) for q in PRIMES[4:] for r in (1, 2)]


def check_theorems():
    rows = []
    for p, r in CASES:
        e = 4 * r + 2
        mod = p ** e
        eps = (-1) ** ((p - 1) // 2)
        Bres = residue(bernoulli(p - 3), p)
        n, m = p ** r, p ** (r - 1)
        DC = (half_sum_mod(n, 4, 4, mod) - p * half_sum_mod(m, 4, 4, mod)) % mod
        DS = (full_sum_mod(n, 4, 4, mod) - p * full_sum_mod(m, 4, 4, mod)) % mod
        DJ = (half_sum_mod(n, 3, 6, mod) - eps * p * half_sum_mod(m, 3, 6, mod)) % mod
        out = [p, r]
        for D, const, sign in ((DC, Fr(7, 6), 1), (DS, Fr(7, 6), 1), (DJ, Fr(7, 24), eps ** r)):
            v = vmod(D, p, e)
            assert v >= 4 * r
            lead = (D // p ** (4 * r)) % p
            assert lead == sign * residue(const, p) * Bres % p, (p, r)
            out.append(v)
        rows.append(tuple(out))
    return rows


def check_J_full_sum():
    """v_p of S_J(p^r) - eps p S_J(p^(r-1)) (Remark 6.3)."""
    rows = []
    for p, r in [(5, 1), (5, 2), (7, 1), (7, 2), (11, 1), (11, 2), (13, 1), (13, 2), (17, 1), (19, 1)]:
        e = 4 * r + 2
        mod = p ** e
        eps = (-1) ** ((p - 1) // 2)
        D = (full_sum_mod(p ** r, 3, 6, mod) - eps * p * full_sum_mod(p ** (r - 1), 3, 6, mod)) % mod
        rows.append((p, r, vmod(D, p, e)))
    return rows


if __name__ == "__main__":
    print("[1] Lemmas 2.1-2.4 (exact identities; Lemma 2.2 for M <= 25, Lemma 2.3 for N <= 30,"
          " the C and J forms for odd n <= 61, the full-sum form for odd n <= 41):", check_identities())
    print("[2] Lemmas 3.1-3.4 and (3.1) for p = 5..43:", check_harmonic())
    print("[3] Lemma 4.1 (four parameter sets) and Lemma 5.1 for (p, r) in", LEVELS, ":", check_lemmas())
    rows = check_theorems()
    print("[4] Theorems 1 and 2 from the definitions in all", len(rows), "cases; columns p, r,"
          " v_p(D^C_r), v_p(D^S_r), v_p(D^J_r) (capped at 4r+2):")
    for row in rows:
        print("    ", row)
    print("[5] J full sums: p, r, v_p(S_J(p^r) - eps p S_J(p^(r-1))) (capped at 4r+2):")
    for row in check_J_full_sum():
        print("    ", row)
