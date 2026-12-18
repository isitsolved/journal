"""Exact checks for the note on Conjectures 5.1 and 5.3 of Li and Wang (arXiv:2612.20892).

Usage: python3 verify.py

Sections (all arithmetic exact: integers, fractions, or residues modulo a prime power):
  [1] Conjectures 5.1 and 5.3 directly, for small (p, r).
  [2] Identity (2.1): T(N) as a binomial-harmonic sum; the WZ relation and G(n,0) on a grid.
  [3] Congruence (2.3): p^(2r-2) T_r = T_1 = -4 eps E_(p-3) (mod p).
  [4] Identity (3.1): S(n) = 32 n c_n B_(2n)(n - 1/2).
  [5] The interpolation series V built as in the proof of Lemma 3.3, modulo p^M, and every step of the proof of Theorem 2:
      V = 1 (mod p^3), V(a) = U(pa)/((p-1)!)^a, V(X)V(-X) = 1, R(a) = C(2y,y)/C(2a,a), R(m-1/2) = eps c_m/c_(pm),
      double roots of D_L, Q_L = p^2 kappa (mod p^3), kappa/4 = -E_(p-3) (mod p), and the final formula (3.6).
"""
import time
from fractions import Fraction as Fr
from math import comb, factorial, prod


def euler_numbers(n):
    E = [0] * (n + 1)
    E[0] = 1
    for m in range(2, n + 1, 2):
        E[m] = -sum(comb(m, k) * E[k] for k in range(0, m, 2))
    return E


def vp(x, p):
    x = Fr(x)
    if x == 0:
        return 10 ** 9
    v, a, b = 0, x.numerator, x.denominator
    while a % p == 0:
        a //= p; v += 1
    while b % p == 0:
        b //= p; v -= 1
    return v


def res(x, mod):
    """Residue of a p-integral rational modulo mod."""
    x = Fr(x)
    return x.numerator * pow(x.denominator, -1, mod) % mod


def A(k):
    return Fr((42 * k + 5) * comb(2 * k, k) ** 3, 4096 ** k)


def S_mod(n, mod):
    inv = pow(4096, -1, mod)
    s, t = 0, 1
    for k in range(n):
        s = (s + (42 * k + 5) * comb(2 * k, k) ** 3 * t) % mod
        t = t * inv % mod
    return s


def check_conjectures(cases, E):
    bad = 0
    for p, rmax in cases:
        e = (-1) ** ((p - 1) // 2)
        for r in range(1, rmax + 1):
            m51 = p ** (r + 3)
            lhs = S_mod(p ** r, m51)
            rhs = ((-1) ** ((p ** r - 1) // 2) * 5 * p ** r - (-1) ** ((p ** (r - 1) - 1) // 2) * p ** (r + 2) * E[p - 3]) % m51
            m53 = p ** (3 * r + 1)
            lhs3 = S_mod(p ** r, m53)
            rhs3 = (e * p * S_mod(p ** (r - 1), m53) - p ** (3 * r) * E[p - 3]) % m53
            bad += (lhs != rhs) + (lhs3 != rhs3)
    return bad


def H(n, s=1):
    return sum(Fr(1, i ** s) for i in range(1, n + 1))


def T(N):
    return sum(Fr(21 * a - 8, a ** 3 * comb(2 * a, a) ** 3) for a in range(1, N + 1))


def T_closed(N):
    return sum(comb(N, j) ** 2 * (H(N + j, 2) + 2 * (H(j) - H(N - j)) * H(N + j)) for j in range(N + 1)) / comb(2 * N, N)


def wz_ok(n, k):
    F = lambda n, k: Fr(factorial(n) ** 4 * factorial(n + k) ** 2, factorial(2 * n) * factorial(2 * n + k + 1) ** 2)
    a = n + 1

    def G(n, k):
        x = k + 2 * (n + 1)
        return F(n, k) * (2 * x + a - 2 + Fr(a ** 3, x ** 2)) / (2 * (2 * a - 1))
    return G(n, k) - G(n, k + 1) == F(n, k) - F(n + 1, k) and G(n, 0) == Fr(21 * a - 8, a ** 3 * comb(2 * a, a) ** 3)


def binom_poly_value(x, j):
    out = Fr(1)
    for i in range(j):
        out *= (x - i)
    return out / factorial(j)


def B(L, x):
    return sum(binom_poly_value(x, j) ** 2 for j in range(L))


def c(n):
    return Fr(comb(2 * n, n), 16 ** n)


# ---- polynomials over Z/p^M, as coefficient lists (lowest degree first) ----
def padd(f, g, mod):
    n = max(len(f), len(g))
    return [((f[i] if i < len(f) else 0) + (g[i] if i < len(g) else 0)) % mod for i in range(n)]


def pmul(f, g, mod):
    out = [0] * (len(f) + len(g) - 1)
    for i, a in enumerate(f):
        if a:
            for j, b in enumerate(g):
                out[i + j] = (out[i + j] + a * b) % mod
    return out


def pscale(f, s, mod):
    return [a * s % mod for a in f]


def peval(f, x, mod):
    out = 0
    for a in reversed(f):
        out = (out * x + a) % mod
    return out


def pderiv(f, mod):
    return [i * f[i] % mod for i in range(1, len(f))] or [0]


def pcompose_linear(f, alpha, beta, mod):
    """f(alpha X + beta)."""
    out, power = [0], [1]
    for a in f:
        out = padd(out, pscale(power, a, mod), mod)
        power = pmul(power, [beta % mod, alpha % mod], mod)
    return out


def interpolate_binomial(values, mod):
    """Polynomial (monomial coefficients mod p^M) through values at 0..D, via the binomial basis."""
    diffs, row = [], [Fr(v) for v in values]
    while row:
        diffs.append(row[0])
        row = [row[i + 1] - row[i] for i in range(len(row) - 1)]
    out, falling = [0], [Fr(1)]
    for j, dj in enumerate(diffs):
        term = [res(x * dj / factorial(j), mod) for x in falling]
        out = padd(out, term, mod)
        new = [Fr(0)] * (len(falling) + 1)
        for i, a in enumerate(falling):
            new[i + 1] += a
            new[i] -= j * a
        falling = new
    return out


def divide_linear(f, a, mod):
    """Quotient and remainder of f by (X - a)."""
    q = [0] * (len(f) - 1)
    carry = 0
    for i in range(len(f) - 1, 0, -1):
        carry = (f[i] + carry * a) % mod
        q[i - 1] = carry
    return q, (f[0] + carry * a) % mod


def pinverse_near_one(f, p, mod, M):
    """Inverse of f = 1 + p g in (Z/p^M)[X]."""
    g = padd(f, [-1], mod)
    out, power = [1], [1]
    for _ in range(M):
        power = pmul(power, pscale(g, -1, mod), mod)
        out = padd(out, power, mod)
    return out


def check_interpolation(p, M, rs, E):
    mod = p ** M
    h, eps = (p - 1) // 2, (-1) ** ((p - 1) // 2)
    Wpoly = [Fr(1)]
    for i in range(1, p):
        Wpoly = [a + b for a, b in zip(Wpoly + [Fr(0)], [Fr(0)] + [Fr(p, i) * x for x in Wpoly])]
    Wv = lambda t: sum(a * Fr(t) ** k for k, a in enumerate(Wpoly))
    assert all(vp(a, p) >= 3 for a in [Wpoly[0] - 1] + Wpoly[1:]), "W = 1 mod p^3 fails"
    # V = sum_k V_k, V_(k+1)(a) = sum_(t<a) (W(t) - 1) V_k(t); stop once valuations exceed M (7k/4 > M).
    K = 4 * M // 7 + 2
    D = K * p + 1
    Wm1 = [Wv(t) - 1 for t in range(D + 1)]
    vals = [Fr(1)] * (D + 1)
    V = interpolate_binomial(vals[:1], mod)
    for k in range(1, K + 1):
        new = [Fr(0)] * (D + 1)
        for a in range(1, D + 1):
            new[a] = new[a - 1] + Wm1[a - 1] * vals[a - 1]
        vals = new
        Vk = interpolate_binomial(vals[:k * p + 1], mod)
        assert all(a % p ** 3 == 0 for a in Vk), f"V_{k} not 0 mod p^3"
        V = padd(V, Vk, mod)
    U = lambda n: prod(i for i in range(1, n + 1) if i % p)
    fact = factorial(p - 1)
    assert all(peval(V, a, mod) == res(Fr(U(p * a), fact ** a), mod) for a in range(8)), "V(a) fails"
    Vneg = pcompose_linear(V, -1, 0, mod)
    prodVV = pmul(V, Vneg, mod)
    assert prodVV[0] == 1 and all(a == 0 for a in prodVV[1:]), "V(X)V(-X) = 1 fails"
    J = [1]
    for i in range(1, h + 1):
        J = pmul(J, [1, res(Fr(p, i), mod)], mod)
    Vinv = pinverse_near_one(V, p, mod, M)
    Jinv = pinverse_near_one(J, p, mod, M)
    R = pscale(pmul(pcompose_linear(V, 2, 1, mod), pmul(pmul(Vinv, Vinv, mod), pmul(Jinv, Jinv, mod), mod), mod), comb(2 * h, h), mod)
    for a in range(6):
        y = p * a + h
        assert peval(R, a, mod) == res(Fr(comb(2 * y, y), comb(2 * a, a)), mod), "R(a) fails"
        Rp = peval(pderiv(R, mod), a, mod)
        Hs = lambda n: sum(Fr(1, i) for i in range(1, n + 1) if i % p)
        assert Rp == res(Fr(comb(2 * y, y), comb(2 * a, a)) * 2 * p * (Hs(2 * y) - Hs(y)), mod), "(4) fails"
    half = res(Fr(1, 2), mod)
    for m in range(0, 2 * p + 1):
        assert peval(R, (m - half) % mod, mod) == res(eps * c(m) / c(p * m), mod), "(5) fails"
    kappas = set()
    for r in rs:
        m = p ** (r - 1)
        L, d = 2 * m, 2 * m - 1
        df2 = factorial(d) ** 2
        BpL = [0]
        BL = [0]
        for j in range(p * L):
            # C(pX + h, j) as a polynomial in X, coefficients p-integral after multiplying by d!
            cj = [Fr(1)]
            for i in range(j):
                cj = [a + b for a, b in zip([Fr(0)] + [Fr(p) * x for x in cj], [(h - i) * x for x in cj] + [Fr(0)])]
            cj = [x * factorial(d) / factorial(j) for x in cj]
            assert all(vp(x, p) >= 0 for x in cj), "d! C(pX+h, j) not p-integral"
            cjm = [res(x, mod) for x in cj]
            BpL = padd(BpL, pmul(cjm, cjm, mod), mod)
        for j in range(L):
            cj = [Fr(1)]
            for i in range(j):
                cj = [a + b for a, b in zip([Fr(0)] + cj, [-i * x for x in cj] + [Fr(0)])]
            cjm = [res(x * factorial(d) / factorial(j), mod) for x in cj]
            BL = padd(BL, pmul(cjm, cjm, mod), mod)
        DL = padd(BpL, pscale(pmul(R, BL, mod), -1, mod), mod)
        Q = DL
        for a in range(L):
            for _ in range(2):
                Q, rem = divide_linear(Q, a, mod)
                assert rem == 0, "double root fails"
        assert all(x % p ** 2 == 0 for x in Q) and all(x % p ** 3 == 0 for x in Q[1:]), "Q_L = p^2 kappa mod p^3 fails"
        kappa = Q[0] // p ** 2 % p
        kappas.add(kappa)
        x = (m - half) % mod
        n = p * m
        lhs = (S_mod(n, mod) - eps * p * S_mod(m, mod)) % mod
        rhs = res(128 * n * m * m * c(n) * c(m) ** 2, mod) * peval(Q, x, mod) % mod
        assert lhs == rhs, "(3.6) fails"
    assert len(kappas) == 1, "kappa depends on L"
    kappa = kappas.pop()
    assert kappa * pow(4, -1, p) % p == (-E[p - 3]) % p, "kappa/4 = -E fails"
    return kappa


def main():
    t0 = time.time()
    E = euler_numbers(60)
    cases = [(5, 5), (7, 4), (11, 3), (13, 3), (17, 2), (19, 2), (23, 2), (29, 2), (31, 2), (37, 2), (41, 2), (43, 2), (47, 2)]
    npairs = sum(r for _, r in cases)
    bad = check_conjectures(cases, E)
    print(f"[1] Conjectures 5.1 and 5.3 checked directly for {npairs} pairs (p, r), p = 5..47: {bad} failures")

    ok1 = all(T(N) == T_closed(N) for N in range(1, 31))
    ok2 = all(wz_ok(n, k) for n in range(10) for k in range(10))
    print(f"[2] identity (2.1) for N = 1..30: {ok1}; WZ relation and G(n,0) on a 10 x 10 grid: {ok2}")

    ok3 = True
    for p, rmax in [(5, 3), (7, 3), (11, 2), (13, 2), (17, 2)]:
        h = (p - 1) // 2
        eps = (-1) ** h
        for r in range(1, rmax + 1):
            N = (p ** r - 1) // 2
            val = Fr(p ** (2 * r - 2)) * T(N)
            ok3 &= vp(val, p) >= 0 and res(val, p) == res(T(h), p) == (-4 * eps * E[p - 3]) % p
    print(f"[3] p^(2r-2) T_r = T_1 = -4 eps E_(p-3) mod p for p = 5,7 (r <= 3) and 11,13,17 (r <= 2): {ok3}")

    ok4 = all(sum(A(k) for k in range(n)) == 32 * n * c(n) * B(2 * n, Fr(2 * n - 1, 2)) for n in range(0, 31))
    print(f"[4] identity (3.1) S(n) = 32 n c_n B_2n(n - 1/2) for n = 0..30: {ok4}")

    for p, M, rs in [(5, 10, (1, 2)), (7, 9, (1, 2)), (11, 8, (1,))]:
        kappa = check_interpolation(p, M, rs, E)
        print(f"[5] p = {p}: V, R, (3.3)-(3.6), double roots, Q_L = p^2 kappa mod p^3 for r in {rs} (modulo p^{M}): "
              f"all hold; kappa = {kappa} mod p, kappa/4 = -E_(p-3) mod p")
    print(f"total time {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
