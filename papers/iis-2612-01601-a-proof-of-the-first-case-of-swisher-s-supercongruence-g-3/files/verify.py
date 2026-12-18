"""Exact checks for the note on Swisher's (G.3).

All arithmetic is in exact rationals (fractions.Fraction). Gamma_p is computed from
its definition Gamma_p(n) = (-1)^n prod_{0<j<n, p∤j} j, extended to p-adic integers
by continuity: Gamma_p(x) == Gamma_p(n) (mod p^K) for any positive integer n == x (mod p^K).
For large n the product over complete blocks of p consecutive integers is evaluated
through its p-adic logarithm (power sums by Faulhaber's formula); `--selftest-gamma`
compares this with the plain product.

Checks (each prints PASS or FAIL):
  1. the telescoping identity (1) as a polynomial identity in a, k;
  2. the Taylor expansion (3) through degree 4, n = 0..12;
  3. Lemma 3.1: V(x) == 1 - 2 p^2 C x^3 (mod p^4) at sample points x;
  4. Lemma 3.2: R(x) = J_h(p x) V(x) at sample points (to the working precision);
  5. Proposition 4.1: Q_M(x) == p^4 J_h(0) (5 A_h + 2 C/p) (mod p^5) for M = 0, 1, 2;
  6. the theorem: v_p(D_r) >= 4r and D_r / p^{4r} == lambda_p (mod p), with the
     valuation printed, for (p, r) in the list below;
  7. Remark 5.1: v_p(D_r - p^4 D_{r-1}) >= 5r - 1 (checked only, not proved in the note);
  8. Remark 5.2 (numerical only): Gamma_p(1/2) Gamma_p(1/4)^2 == a + b i (mod p^12), a^2 + b^2 = p;
  9. a negative control: the constant with the opposite sign fails at r = 1.
Usage: python3 verify.py [--selftest-gamma]
"""
import sys
from fractions import Fraction as F
from math import comb, factorial

K = 15  # working p-adic precision (enough for r <= 3: the theorem needs mod p^{4r+1})


def vp(x, p):
    x = F(x)
    if x == 0:
        return 10 ** 9
    v, n, d = 0, x.numerator, x.denominator
    while n % p == 0:
        n //= p
        v += 1
    while d % p == 0:
        d //= p
        v -= 1
    return v


def reduce_mod(x, p, k):
    x = F(x)
    assert vp(x, p) >= 0
    m = p ** k
    return x.numerator * pow(x.denominator, -1, m) % m


_BERN = [F(1)]


def bernoulli(n):
    while len(_BERN) <= n:
        m = len(_BERN)
        _BERN.append(-sum(comb(m + 1, j) * _BERN[j] for j in range(m)) / F(m + 1))
    return _BERN[n]


def power_sum(k, n):
    """sum_{t=0}^{n-1} t^k for an integer n >= 0 (exact)."""
    return sum(comb(k + 1, j) * bernoulli(j) * F(n) ** (k + 1 - j) for j in range(k + 1)) / (k + 1)


_HCACHE = {}


def harmonic_power(p, k):
    if (p, k) not in _HCACHE:
        _HCACHE[(p, k)] = sum(F(1, i ** k) for i in range(1, p))
    return _HCACHE[(p, k)]


def p_adic_exp(y, p, k):
    """exp(y) mod p^k for an integer y divisible by p (p odd)."""
    total, term, m = F(0), F(1), 0
    while True:
        total += term
        m += 1
        term = term * y / m
        if m > 2 and vp(term, p) > k + 2 and m * (p - 2) > (k + 2) * (p - 1):
            return reduce_mod(total, p, k)


def gamma_p_integer(n, p, k):
    """Gamma_p(n) mod p^k for a positive integer n, by blocks of p."""
    mod = p ** k
    blocks, rest = divmod(n - 1, p)
    work = k + 6
    log_w = F(0)
    for e in range(1, 3 * work):
        log_w += F((-1) ** (e - 1)) * F(p) ** e * harmonic_power(p, e) / e * power_sum(e, blocks)
    w = p_adic_exp(reduce_mod(log_w, p, work + 4), p, k)
    r = pow(factorial(p - 1), blocks, mod) * w % mod
    for j in range(p * blocks + 1, p * blocks + rest + 1):
        r = r * j % mod
    return (-1) ** n * r % mod


def gamma_p_direct(n, p, k):
    mod, r = p ** k, 1
    for j in range(1, n):
        if j % p:
            r = r * j % mod
    return (-1) ** n * r % mod


def gamma_p(x, p, k=K):
    n = reduce_mod(x, p, k) or p ** k
    return gamma_p_integer(n, p, k)


def c_const(p):
    s = -(-1) ** ((p * p - 1) // 8)
    return s * p * gamma_p(F(1, 2), p) * gamma_p(F(1, 4), p) ** 2


def H(n, a):
    """H_n(a) = sum_{k=0}^n (a + 2k) (a)_k^4 / k!^4."""
    s, g = F(0), F(1)
    for k in range(n + 1):
        if k:
            g *= (a + k - 1) / F(k)
        s += (a + 2 * k) * g ** 4
    return s


def J(n, z):
    num, den = F(1), F(1)
    for s in range(2 * n):
        num *= 1 - 2 * z + s
    for s in range(n):
        den *= 1 - z + s
    return (-1) ** n * num / den ** 2


def A(n):
    return sum(F((-1) ** (k - 1), k ** 3 * comb(2 * k, k)) for k in range(1, n + 1))


def C_sum(p):
    return sum(F(1, i * (p - i)) for i in range(1, (p - 1) // 2 + 1))


def lam(p):
    h = (p - 1) // 4
    return reduce_mod(F((-1) ** h * comb(2 * h, h), 64) * (5 * A(h) + 2 * C_sum(p) / p), p, 1)


# ---------- truncated power series in z with rational coefficients ----------
DEG = 5


def ps_mul(u, v):
    w = [F(0)] * DEG
    for i, ui in enumerate(u):
        if ui:
            for j in range(DEG - i):
                w[i + j] += ui * v[j]
    return w


def ps_inv(u):
    w = [F(0)] * DEG
    w[0] = 1 / u[0]
    for n in range(1, DEG):
        w[n] = -sum(u[i] * w[n - i] for i in range(1, n + 1)) / u[0]
    return w


def lin(c0, c1):
    return [F(c0), F(c1)] + [F(0)] * (DEG - 2)


def check_identity():
    """(a+k)^4 P_a(k) - k^4 P_a(k-1) = a^5 (a+2k) + 2(2a+1)(a+2k-1) k^4, P_a(k) = a^2-2ak+2k^2.
    Both sides have degree <= 6 in a and in k, so equality on a 9x9 integer grid is a proof."""
    P = lambda a, k: a * a - 2 * a * k + 2 * k * k
    return all((a + k) ** 4 * P(a, k) - k ** 4 * P(a, k - 1) == a ** 5 * (a + 2 * k) + 2 * (2 * a + 1) * (a + 2 * k - 1) * k ** 4
               for a in range(-4, 5) for k in range(-4, 5))


def check_taylor(nmax=12):
    """H_n(z - n) / J_n(z) = z + 5 A_n z^4 + O(z^5)."""
    for n in range(nmax + 1):
        hs, g = [F(0)] * DEG, [F(1)] + [F(0)] * (DEG - 1)
        for k in range(n + 1):
            if k:
                g = ps_mul(g, ps_mul(lin(k - 1 - n, 1), lin(F(1, k), 0)))
            g4 = ps_mul(ps_mul(g, g), ps_mul(g, g))
            hs = [x + y for x, y in zip(hs, ps_mul(lin(2 * k - n, 1), g4))]
        jn = [F(1)] + [F(0)] * (DEG - 1)
        for s in range(2 * n):
            jn = ps_mul(jn, lin(1 + s, -2))
        for s in range(n):
            jn = ps_mul(jn, ps_inv(ps_mul(lin(1 + s, -1), lin(1 + s, -1))))
        jn = [(-1) ** n * c for c in jn]
        ratio = ps_mul(hs, ps_inv(jn))
        if ratio != [0, 1, 0, 0, 5 * A(n)]:
            return False
    return True


SAMPLES = [F(1), F(2), F(7), F(1, 4), F(1, 3), F(3, 7), F(-5, 2)]


def V(x, p):
    return F(gamma_p(p * x, p) ** 2) / gamma_p(2 * p * x, p)


def R(x, p):
    h = (p - 1) // 4
    a = p * x - h
    return F(-(-1) ** h * gamma_p(1 - 2 * a, p)) / gamma_p(1 - a, p) ** 2


def check_lemmas(p):
    C = C_sum(p)
    lemma31 = all(vp(V(x, p) - (1 - 2 * p * p * C * x ** 3), p) >= 4 for x in SAMPLES)
    h = (p - 1) // 4
    lemma32 = all(vp(R(x, p) - J(h, p * x) * V(x, p), p) >= K - 1 for x in SAMPLES)
    return lemma31, lemma32


def check_quotient(p, Ms=(0, 1, 2)):
    h = (p - 1) // 4
    const = F(p ** 4 * (-1) ** h * comb(2 * h, h)) * (5 * A(h) + 2 * C_sum(p) / p)
    for M in Ms:
        N = p * M + h
        for x in [F(1), F(2), F(1, 3), F(2, 7), F(1, 4)]:
            E = factorial(M) ** 4 * (H(N, p * x - h) - p * R(x, p) * H(M, x))
            poch = F(1)
            for s in range(M + 1):
                poch *= x + s
            if vp(E / poch ** 4 - const, p) < 5:
                return False
    return True


def check_theorem(p, rmax):
    c = c_const(p)
    ns = [(p ** r - 1) // 4 for r in range(rmax + 1)]
    sums, acc, g = {}, F(0), F(1)
    for k in range(ns[-1] + 1):
        if k:
            g *= (F(1, 4) + k - 1) ** 4 / F(k) ** 4
        acc += (8 * k + 1) * g
        if k in ns:
            sums[k] = acc
    out = []
    for r in range(1, rmax + 1):
        D = sums[ns[r]] - c * sums[ns[r - 1]]
        v = vp(D, p)
        lead = reduce_mod(D / F(p) ** (4 * r), p, 1) if v >= 4 * r else None
        out.append((r, v, lead, D))
    return out


def check_control(p):
    """Negative control: with the sign of the constant flipped, D_1 is not 0 mod p^4."""
    s, g = F(0), F(1)
    for k in range((p - 1) // 4 + 1):
        if k:
            g *= (F(1, 4) + k - 1) ** 4 / F(k) ** 4
        s += (8 * k + 1) * g
    return vp(s + c_const(p), p) < 4


def gaussian_form(p, k=12):
    """Remark 5.2: find integers a, b with a^2 + b^2 = p and Gamma_p(1/2) Gamma_p(1/4)^2 == a + b i (mod p^k), i = Gamma_p(1/2)."""
    mod = p ** k
    i = gamma_p(F(1, 2), p, k)
    u = i * gamma_p(F(1, 4), p, k) ** 2 % mod
    for a in range(-p, p + 1):
        for b in range(-p, p + 1):
            if a * a + b * b == p and (a + b * i - u) % mod == 0:
                return a, b
    return None


FAILURES = []


def report(ok, text):
    print("PASS" if ok else "FAIL", text)
    if not ok:
        FAILURES.append(text)


def main():
    if "--selftest-gamma" in sys.argv:
        for p in (5, 13):
            for n in (3, 17, 40, 123, p ** 3 - 7, p ** 4 + 2):
                assert gamma_p_integer(n, p, 4) == gamma_p_direct(n, p, 4), (p, n)
        report(True, " block evaluation of Gamma_p agrees with the plain product")
    report(check_identity(), " identity (1)")
    report(check_taylor(), " Taylor expansion (3), n = 0..12")
    for p in (5, 13, 17):
        l31, l32 = check_lemmas(p)
        report(l31, f" Lemma 3.1 at p = {p}, {len(SAMPLES)} points")
        report(l32, f" Lemma 3.2 at p = {p}, {len(SAMPLES)} points")
        report(check_quotient(p), f" Proposition 4.1 at p = {p}, M = 0, 1, 2, 5 points each")
    primes = [p for p in range(5, 400) if p % 4 == 1 and all(p % q for q in range(2, int(p ** 0.5) + 1))]
    bern_form = all(lam(p) == reduce_mod(F((-1) ** ((p - 1) // 4) * comb((p - 1) // 2, (p - 1) // 4), 64)
                                         * (5 * A((p - 1) // 4) - F(2, 3) * bernoulli(p - 3)), p, 1) for p in primes)
    report(bern_form, f" Remark 1.1 (Bernoulli form of lambda_p), {len(primes)} primes p = 1 mod 4 below 400")
    gauss = {p: gaussian_form(p) for p in primes if p < 120}
    report(all(gauss.values()), f" Remark 5.2 (Gaussian integer of norm p, mod p^12), {len(gauss)} primes below 120: {gauss}")
    zeros = [p for p in primes if lam(p) == 0]
    print(f"INFO  primes p = 1 mod 4 below 400 with lambda_p == 0 (mod p): {zeros or 'none'}")
    for p, rmax in [(5, 3), (13, 3), (17, 2), (29, 2), (37, 2), (41, 2)]:
        lp = lam(p)
        rows = check_theorem(p, rmax)
        for r, v, lead, _ in rows:
            ok = v >= 4 * r and lead == lp
            report(ok, f" theorem p = {p}, r = {r}: v_p(D_r) = {v}, D_r/p^(4r) mod p = {lead}, lambda_p = {lp}")
        for (r0, _, _, D0), (r, _, _, D) in zip(rows, rows[1:]):
            w = vp(D - p ** 4 * D0, p)
            report(w >= 5 * r - 1, f" remark p = {p}, r = {r}: v_p(D_r - p^4 D_(r-1)) = {w} (remark asks >= {5 * r - 1})")
        report(check_control(p), f" control p = {p}: flipped constant fails at r = 1")


if __name__ == "__main__":
    main()
    sys.exit(1 if FAILURES else 0)
