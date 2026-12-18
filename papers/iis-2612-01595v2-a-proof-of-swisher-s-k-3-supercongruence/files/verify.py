"""Exact checks for the note on Swisher's (K.3) supercongruence.

Usage: python3 verify.py      (Python 3.8+, standard library only)

Notation as in the note: A(k) = (42k+5) C(2k,k)^3 / 4096^k, F(n) = sum_{k <= (n-1)/2} A(k) for odd n,
eps = (-1)^((p-1)/2), D_r = F(p^r) - eps p F(p^(r-1)), C_n = C(2t,t)/16^t with t = (n-1)/2,
f(x) = (1-x)(1+x/2)/(1-x/2)^2, b_j(n) = prod_{k<j} f(n/k), T_n = sum_{j=1}^n b_j(n) n^2/(j-n/2)^2,
H_d(j) = sum_{1<=k<j, p not | k} k^(-d), U = H_2(p)/p.

Sections:
  [1] The WZ relation (Lemma 2.1) as a polynomial identity, checked on a grid larger than its degree
      (this is a proof), plus the relation itself on a grid that includes the boundary cases.
  [2] Lemma 2.2: F(n) = sum_k G(M,k) and F(n) = n C_n^3 (2T_n - 3), exactly, for odd n <= 61.
  [3] Every numbered congruence of Sections 3-4 ((3.1)-(3.3), Lemmas 3.3-3.4, (4.1)) for (p, r) with p = 5, 7 (r <= 3), 11, 13 (r <= 2).
  [4] Theorem 1 directly from the definition of F, for p = 5 (r <= 4), 7 (r <= 3), 11, 13 (r <= 3),
      17..43 (r <= 2); the exact valuation of D_r; and the residue of D_r / p^(4r) against eps^r B_(p-3)/4.
  [5] v_p(D_r - eps^(r-1) p^(4r-4) D_1), the quantity of Remark 4.2 and Theorem 3.
  [6] Lemma 7.1: (7.1) with its telescoping certificate for N <= 30, a_n = sigma_n C_n and (7.2) for odd n <= 61.
  [7] Section 7 for p = 5, 7 (r <= 3), 11, 13 (r <= 2), with the series L truncated beyond the moduli used:
      Lemma 7.2 (valuations and parity of the u_j), -6 gamma = p^2 H_2(p) mod p^kappa, (7.4), the double roots
      of Lemma 7.4 for L <= 4, (7.5), a_m = 1 mod p^3, (7.7), the exact formula for D_r, Theorem 3, and
      lambda_p = B_(p-3)/4 mod p; for p >= 7 also Corollary 4: Sun's (2.23) at n = p^(r-1)
      modulo p^2, the left side = eps lambda_p modulo p^(2r), lambda_p = 3H_2(p)/(8p) = -3H_(p-1)/(4p^2) modulo p^2.
Every check raises AssertionError on failure.
"""
import time
from fractions import Fraction as Fr
from math import comb

HALF = Fr(1, 2)


def poch(a, j):
    """Rising factorial (a)_j for every integer j, with (a)_{-j} = 1/((a-1)(a-2)...(a-j))."""
    out = Fr(1)
    if j >= 0:
        for i in range(j):
            out *= a + i
    else:
        for i in range(1, -j + 1):
            out /= a - i
    return out


def inv_fact(n):
    """1/n!, with 1/n! = 0 for negative n."""
    if n < 0:
        return Fr(0)
    out = Fr(1)
    for i in range(2, n + 1):
        out /= i
    return out


def sign(k):
    return -1 if k % 2 else 1


def bracket(m, k):
    return (4*m+2)**2 * (4*m+2-2*k) * (6*m+1) - (2*m+2*k+1) * (2*m+1)**2 * (6*m-2*k+3)


def F0(m, k):
    return (sign(k) * poch(HALF, m)**3 * poch(HALF, m+k) * poch(HALF, m-k)**2
            * inv_fact(2*m+1)**2 * inv_fact(2*m-k+1) * bracket(m, k))


def G0(m, k):
    return (64 * m**2 * sign(k) * poch(HALF, m)**3 * poch(HALF, m+k-1) * poch(HALF, m-k)**2
            * inv_fact(2*m)**2 * inv_fact(2*m-k))


def A(k):
    return Fr((42*k+5) * comb(2*k, k)**3, 4096**k)


def wz_polynomial(m, k):
    """P(m,k) of the note; the WZ relation divided by Phi(m,k)."""
    m, k = Fr(m), Fr(k)
    lhs = -(m-k+HALF)**2 * bracket(m, k-1) - (m+k-HALF) * (2*m-k+2) * bracket(m, k)
    rhs = 16 * (m+HALF)**3 * (m+k-HALF) * (m-k+HALF)**2 - 64 * m**2 * (2*m+1)**2 * (2*m-k+1) * (2*m-k+2)
    return lhs - rhs


def check_wz():
    assert all(wz_polynomial(m, k) == 0 for m in range(8) for k in range(8)), "P(m,k) != 0"
    for m in range(0, 11):
        assert F0(m, 0) == A(m)
        assert G0(0, m + 1) == 0
        for k in range(-3, 2*m+8):
            assert F0(m, k-1) - F0(m, k) == G0(m+1, k) - G0(m, k), (m, k)
        for k in range(2*m+2, 2*m+8):
            assert F0(m, k) == 0
    print("[1] P(m,k) = 0 on the 8 x 8 grid (degree <= 6 in m and <= 4 in k, so P = 0); "
          "WZ relation, F0(m,0) = A(m), G0(0,k) = 0, F0(m,k) = 0 for k >= 2m+2, m <= 10: True")


def Fsum(n):
    return sum(A(k) for k in range((n-1)//2 + 1))


def C(n):
    t = (n-1)//2
    return Fr(comb(2*t, t), 16**t)


def f(x):
    return (1-x) * (1+x/2) / (1-x/2)**2


def T(n):
    total, b = Fr(0), Fr(1)
    for j in range(1, n+1):
        total += b * Fr(n)**2 / (j - Fr(n, 2))**2
        b *= f(Fr(n, j))
    return total


def check_identity():
    for n in range(1, 62, 2):
        M = (n+1)//2
        assert Fsum(n) == sum(G0(M, k) for k in range(1, n+2))
        assert G0(M, 1) == -n * C(n)**3
        assert Fsum(n) == n * C(n)**3 * (2*T(n) - 3), n
    print("[2] F(n) = sum_{k=1}^{n+1} G0((n+1)/2, k), G0((n+1)/2,1) = -n C_n^3 and F(n) = n C_n^3 (2T_n - 3) "
          "for odd n <= 61: True")


def vp(x, p):
    x = Fr(x)
    if x == 0:
        return 10**9
    v, a, b = 0, x.numerator, x.denominator
    while a % p == 0:
        a //= p; v += 1
    while b % p == 0:
        b //= p; v -= 1
    return v


def cong(x, y, p, e):
    return vp(Fr(x) - Fr(y), p) >= e


def bernoulli(N):
    B = [Fr(0)] * (N+1)
    B[0] = Fr(1)
    for m in range(1, N+1):
        B[m] = -sum(comb(m+1, j) * B[j] for j in range(m)) / (m+1)
    return B


def H(d, j, p):
    return sum(Fr(1, k**d) for k in range(1, j) if k % p)


def check_section3(p, r):
    n, m = p**r, p**(r-1)
    eps = (-1)**((p-1)//2)
    U = H(2, p, p) / p
    for j in range(p, n+1, p):
        s = vp(j, p)
        h1, h2, h3 = H(1, j, p), H(2, j, p), H(3, j, p)
        assert cong(h3, 0, p, 1) and cong(h2, j*U, p, s+1) and cong(h1, -j*h2/2, p, 2*s+1), ("(3.1)", j)
    X = sum(H(1, k+1, p) / k**2 for k in range(1, p))
    Y = sum(H(2, k+1, p) / k for k in range(1, p))
    assert cong(X, 3*U/2, p, 1) and cong(Y, -3*U/2, p, 1), "(3.2)"
    R = C(n) / (eps * C(m))
    Rprod = Fr(1)
    for k in range(1, (n-1)//2 + 1):
        if k % p:
            Rprod *= 1 + Fr(n*n, 4*k*(k-n))
    assert R == Rprod, "R product"
    assert cong(R, 1 + Fr(n*n) * H(2, n, p) / 8, p, 4*r) and cong(R, 1 + Fr(n**3) * U / 8, p, 3*r+1), "(3.3)"
    Tn, Tm = T(n), T(m)
    assert cong(Tn, 4, p, 1), "T_n = 4"
    mult, units, b = Fr(0), Fr(0), Fr(1)
    bm = [Fr(1)]
    for j in range(1, m+1):
        bm.append(bm[-1] * f(Fr(m, j)))
    for j in range(1, n+1):
        term = b * Fr(n)**2 / (j - Fr(n, 2))**2
        if j % p == 0:
            s = vp(j, p)
            Pj = b / bm[j//p - 1]
            h1, h2, h3 = H(1, j, p), H(2, j, p), H(3, j, p)
            cubic = 1 + n*h1/2 + n*n*(h1**2 - 3*h2)/8 + n**3*(h1**3 - 9*h1*h2 - 10*h3)/48
            assert cong(Pj, cubic, p, 4*r), ("P_j cubic", j)
            assert cong(Pj, 1 - U*(Fr(n*j*j, 4) + Fr(3*n*n*j, 8)), p, r+2*s+1), ("(3.5)", j)
            mult += term
        else:
            units += term
        b *= f(Fr(n, j))
    assert cong((mult - Tm) / n**3, -(m-1)*U/4 - 5*U/2, p, 1), "(3.6)"
    assert cong(units / n**3, U - (m-1)*U/2 + 3*m*U/4, p, 1), "(3.7)"
    assert cong(Tn - Tm, -3*Fr(n**3)*U/4, p, 3*r+1), "(3.4)"
    B = bernoulli(p-3)
    assert cong(X, B[p-3], p, 1) and cong(3*U/8, B[p-3]/4, p, 1), "Bernoulli"
    D = Fsum(n) - eps*p*Fsum(m)
    assert cong(D, eps**r * Fr(n**4) * 3*U/8, p, 4*r+1), "(4.1)"


def F_mod(n, mod):
    inv4096 = pow(4096, -1, mod)
    total, w = 0, 1
    for k in range((n-1)//2 + 1):
        total = (total + (42*k+5) * comb(2*k, k)**3 % mod * w) % mod
        w = w * inv4096 % mod
    return total


def val_mod(x, p, cap):
    x %= p**cap
    if x == 0:
        return cap
    v = 0
    while x % p == 0:
        x //= p; v += 1
    return v


def check_theorem(cases):
    rows = []
    for p, rmax in cases:
        eps = (-1)**((p-1)//2)
        Bp3 = bernoulli(p-3)[p-3]
        target = Bp3 / 4
        tres = target.numerator * pow(target.denominator, -1, p) % p
        cap = 4*rmax + 4
        mod = p**cap
        Fs = {r: F_mod(p**r, mod) for r in range(rmax+1)}
        D1 = (Fs[1] - eps*p*Fs[0]) % mod
        for r in range(1, rmax+1):
            D = (Fs[r] - eps*p*Fs[r-1]) % mod
            v = val_mod(D, p, cap)
            assert v == 4*r, (p, r, v)
            assert (D // p**(4*r) - eps**r * tres) % p == 0, (p, r)
            sharp = val_mod(D - eps**(r-1) * p**(4*r-4) * D1, p, cap) if r >= 2 else None
            assert sharp is None or sharp >= 4*r+1
            rows.append((p, r, v, D // p**(4*r) % p, sharp))
    return rows


def gbinom(x, j):
    """Generalized binomial coefficient C(x, j) for rational x and integer j >= 0."""
    out = Fr(1)
    for i in range(j):
        out = out * (x - i) / (i + 1)
    return out


def Sigma(L, x):
    """Sigma_L(x) = sum_{0 <= j < L} C(x, j)^2."""
    return sum(gbinom(x, j)**2 for j in range(L))


def a_coef(n):
    """a_n = prod_{1 <= i < n} (1 - n/(2i)) = sigma_n C_n."""
    out = Fr(1)
    for i in range(1, n):
        out *= 1 - Fr(n, 2*i)
    return out


def check_halfsum_identity():
    for N in range(31):
        z = N + HALF
        K = Fr(4*N) / z
        t = lambda j: gbinom(z, j)**2
        g = lambda j: Fr(j)**2 * (2*j - 3*z) / z**3
        for j in range(2*N + 1):
            assert t(j) - K * gbinom(z - 1, j)**2 == g(j+1) * t(j+1) - g(j) * t(j)
        assert sum(A(k) for k in range(N)) == 32 * N * Fr(comb(2*N, N), 16**N) * Sigma(2*N, N - HALF)
    for n in range(1, 62, 2):
        assert a_coef(n) == sign((n-1)//2) * C(n)
        assert Fsum(n) == n * C(n) * (4 * Sigma(n, Fr(n, 2)) + C(n)**2)
    print("[6] Lemma 7.1: (7.1) with its certificate for N <= 30; a_n = sigma_n C_n and (7.2) for odd n <= 61: True")


def residue(x, p, prec):
    x = Fr(x)
    assert vp(x, p) >= 0
    return x.numerator * pow(x.denominator, -1, p**prec) % p**prec


def series_L(p, kmax):
    """Coefficients u_j of L(X) = sum_{k <= kmax} (-1)^(k-1) p^k H_k(p) S_k(X) / k (a truncation of the note's L)."""
    B = bernoulli(kmax + 1)
    u = [Fr(0)] * (kmax + 2)
    for k in range(1, kmax + 1):
        w = Fr((-1)**(k-1) * p**k, k) * H(k, p, p)
        for i in range(k + 1):
            u[k + 1 - i] += w * comb(k + 1, i) * B[i] / (k + 1)
    return u


def ev(u, x, deriv=0):
    total = Fr(0)
    for j in range(deriv, len(u)):
        c = u[j]
        for d in range(deriv):
            c *= j - d
        total += c * Fr(x)**(j - deriv)
    return total


def exp_mod(y, p, prec):
    """exp(y) modulo p^prec for y in p^3 Z_p."""
    assert vp(y, p) >= 3
    work = prec + 12
    yr = residue(y, p, work)
    total, k, term = Fr(0), 0, Fr(1)
    while 3*k - k / (p - 1) < prec + 1:
        total += term
        k += 1
        term = term * yr / k
    return residue(total, p, prec)


def check_section7(p, rmax):
    s = 4 if p == 5 else 5
    eps = (-1)**((p-1)//2)
    prec = 6*rmax + 4
    u = series_L(p, prec + 8)
    assert all(vp(c, p) >= 3 for c in u)
    assert all(vp(u[j], p) >= prec for j in range(0, len(u), 2))
    assert all(vp(j * u[j], p) >= s for j in range(5, len(u), 2))
    b = u[3]
    assert cong(-6*b, p**2 * H(2, p, p), p, s)
    rho = lambda x: exp_mod(ev(u, 2*x) - 2*ev(u, x), p, prec)
    for a in range(1, 4):
        assert (rho(a) - residue(Fr(comb(2*p*a, p*a), comb(2*a, a)), p, prec)) % p**prec == 0
    for L in range(1, 5):
        for a in range(L):
            dlog_rho = 2*ev(u, 2*a, 1) - 2*ev(u, a, 1)
            dSig_n = 2 * comb(2*p*a, p*a) * sum(Fr(1, i) for i in range(p*a + 1, 2*p*a + 1))
            dSig = 2 * comb(2*a, a) * sum(Fr(1, i) for i in range(a + 1, 2*a + 1))
            r_a = Fr(comb(2*p*a, p*a), comb(2*a, a))
            assert Sigma(p*L, p*a) == comb(2*p*a, p*a) and Sigma(L, a) == comb(2*a, a)
            assert cong(p * dSig_n - r_a * dlog_rho * comb(2*a, a) - r_a * dSig, 0, p, prec - 2)
    lam = -9*b / (4 * p**3)
    D1 = None
    for r in range(1, rmax + 1):
        m, n = p**(r-1), p**r
        am, an = a_coef(m), a_coef(n)
        x = Fr(m, 2)
        assert cong(am, 1, p, 3)
        assert (rho(x) - residue(am / an, p, prec)) % p**prec == 0
        Q = (Sigma(n, Fr(n, 2)) - (am / an) * Sigma(m, x)) / (Fr(m*m) * am**2 / 4)
        assert vp(Q, p) >= s + 3*(r-1), (p, r, vp(Q, p))
        D = Fsum(n) - eps * p * Fsum(m)
        assert D == sign((n-1)//2) * n * (an**3 - am**3 + an * am**2 * m*m * Q)
        assert cong(D, eps**r * p**(4*r) * am**3 * lam, p, 6*r - (s == 4))
        if p >= 7:
            Hp1 = H(1, p, p)
            assert cong(lam, Fr(-3, 4) * Hp1 / p**2, p, 2)
            assert cong(D / (p**(4*r) * C(m)**3), Fr(-3, 4) * eps * Hp1 / p**2, p, 2)
            assert cong(D / (p**(4*r) * C(m)**3), eps * lam, p, 2*r)
            assert cong(lam, 3 * H(2, p, p) / (8 * p), p, 2)
        if r == 1:
            D1 = D
        assert cong(D, eps**(r-1) * p**(4*r-4) * D1, p, 4*r + 2 - (s == 4))
    return vp(b, p), residue(lam, p, 1)


def main():
    t0 = time.time()
    check_wz()
    check_identity()
    sec3 = [(5, 1), (5, 2), (5, 3), (7, 1), (7, 2), (7, 3), (11, 1), (11, 2), (13, 1), (13, 2)]
    for p, r in sec3:
        check_section3(p, r)
    print("[3] (3.1), (3.2), Lemma 3.3, the expansion of P_j, both parts of (3.3), Lemma 3.4 and (4.1) for (p, r) in",
          sec3, ": True")
    cases = [(5, 4), (7, 3), (11, 3), (13, 3)] + [(q, 2) for q in (17, 19, 23, 29, 31, 37, 41, 43)]
    rows = check_theorem(cases)
    print("[4] Theorem 1 from the definition of F: v_p(D_r) = 4r and D_r/p^(4r) = eps^r B_(p-3)/4 (mod p) "
          "in all %d cases (p = 5..43): True" % len(rows))
    print("[5] p, r, v_p(D_r), D_r/p^(4r) mod p, v_p(D_r - eps^(r-1) p^(4r-4) D_1):")
    for row in rows:
        print("    ", row)
    check_halfsum_identity()
    sec7 = [(5, 3), (7, 3), (11, 2), (13, 2)]
    for p, rmax in sec7:
        vb, lam = check_section7(p, rmax)
        Bp3 = bernoulli(p-3)[p-3] / 4
        assert lam == residue(Bp3, p, 1)
        print("    p = %d, r <= %d: v_p(gamma) = %d, lambda_p mod p = %d = B_(p-3)/4 mod p" % (p, rmax, vb, lam))
    print("[7] Section 7: L in p^3 Z_p<X>, odd, j u_j = 0 mod p^kappa (j >= 5), -6 gamma = p^2 H_2(p) mod p^kappa, (7.4), "
          "the double roots of Lemma 7.4, (7.5), a_m = 1 mod p^3, (7.7), the exact formula for D_r, Theorem 3 "
          "modulo p^(6r-delta), the comparison with D_1, and Corollary 4 (Sun's (2.23) at n = p^(r-1), p >= 7): True")
    print("total time %.1f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
