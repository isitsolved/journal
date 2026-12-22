"""Numerical check of the numbered statements of Sections 2-6 of the paper, except Theorem 2.

Identities and congruences between full series are checked up to q^N. Statements about
ev or od of a series are checked up to about q^(N/2), and about od od up to about q^(N/4).
Theorem 2 (the generating function) is the definition of G here; code/verify.py tests it
against a count from the definition. The finite identities of Section 6 are checked as
polynomial identities in q for small N. The polynomial identity of Lemma 10 is checked
coefficient by coefficient in x and s, and the residues of Lemma 8 over full periods of k.

Exact integer arithmetic on truncated power series. Run: python check_identities.py [N]
"""
import sys

N = int(sys.argv[1]) if len(sys.argv) > 1 else 600


def mul(a, b):
    c = [0] * (N + 1)
    for i, x in enumerate(a):
        if x:
            for j in range(N + 1 - i):
                if b[j]:
                    c[i + j] += x * b[j]
    return c


def inv(a):
    assert a[0] == 1
    r = [0] * (N + 1)
    r[0] = 1
    for n in range(1, N + 1):
        r[n] = -sum(a[k] * r[n - k] for k in range(1, n + 1) if a[k])
    return r


def e(a, k):  # a(q^k)
    c = [0] * (N + 1)
    for i, x in enumerate(a):
        if i * k <= N:
            c[i * k] += x
    return c


def add(*xs):
    return [sum(t) for t in zip(*xs)]


def sc(s, a):
    return [s * x for x in a]


def ev(a):
    return [a[2 * i] if 2 * i <= N else 0 for i in range(N + 1)]


def od(a):
    return [a[2 * i + 1] if 2 * i + 1 <= N else 0 for i in range(N + 1)]


def Xm(a):  # q * a
    return [0] + a[:-1]


def one():
    return [1] + [0] * N


def divisible(a, m, upto):
    return all(x % m == 0 for x in a[: upto + 1])


# (q;q)_infinity
f1 = one()
for n in range(1, N + 1):
    f1 = [f1[i] - (f1[i - n] if i >= n else 0) for i in range(N + 1)]
f2 = e(f1, 2)
T = [j * (j + 1) // 2 for j in range(N + 2)]
psi = [0] * (N + 1)
jac = [0] * (N + 1)
A = [0] * (N + 1)
H = [0] * (N + 1)
for j in range(N + 2):
    if T[j] <= N:
        psi[T[j]] += 1
        jac[T[j]] += (-1) ** j * (2 * j + 1)
        A[T[j]] += (j + 1) if j % 2 == 0 else -j
        H[T[j]] += (j // 2 + 1) if j % 2 == 0 else -(j // 2)
V = [0] * (N + 1)
VM = [0] * (N + 1)
k = 1
while k * k <= N:
    V[k * k] = 1
    VM[k * k] = (-1) ** k
    k += 1
phi = add(one(), sc(2, V))
phiM = add(one(), sc(2, VM))

checks = {}
checks["G1  phi(-q) f2 = f1^2"] = mul(phiM, f2) == mul(f1, f1)
checks["G2  psi f1 = f2^2"] = mul(psi, f1) == mul(f2, f2)
checks["G3  f1^3 = J"] = mul(mul(f1, f1), f1) == jac
checks["2A = psi + J"] = sc(2, A) == add(psi, jac)
checks["4H = J + 3 psi"] = sc(4, H) == add(jac, sc(3, psi))
checks["od H even"] = divisible(od(H), 2, N // 2 - 1)
b8 = Xm(e(psi, 8))
checks["V = V(q^4) + q psi(q^8)"] = V == add(e(V, 4), b8)
checks["VM = V(q^4) - q psi(q^8)"] = VM == add(e(V, 4), sc(-1, b8))
# Gser from the generating function G f1^2 = A(q^2)
G = mul(e(A, 2), inv(mul(f1, f1)))
Zq = add(mul(e(phi, 2), e(phi, 2)), sc(-4, Xm(mul(e(psi, 4), e(psi, 4)))))
checks["Zq(q^2) = phi(q) phi(-q)"] = e(Zq, 2) == mul(phi, phiM)
D = mul(A, inv(mul(Zq, f1)))
u = add(one(), sc(2, VM), sc(2, mul(VM, VM)))
checks["G = phi(q) D(q^2)"] = G == mul(phi, e(D, 2))
checks["D Zq phi(-q) = f2 u"] = mul(mul(D, Zq), phiM) == mul(f2, u)
checks["D = f2 phi(q^2) mod 4"] = divisible(add(D, sc(-1, mul(f2, e(phi, 2)))), 4, N)
checks["ev G = f2 mod 4"] = divisible(add(ev(G), sc(-1, f2)), 4, N // 2)
checks["Zq = phi(-q)^2 mod 8"] = divisible(add(mul(phiM, phiM), sc(-1, Zq)), 8, N)
checks["od D = 0 mod 4"] = divisible(od(D), 4, N // 2 - 1)
checks["od od D = 0 mod 8"] = divisible(od(od(D)), 8, N // 4 - 1)
R = add(one(), V, e(V, 2))
checks["od(f1 (1 + V + V(q^2))) = 0 mod 2"] = divisible(od(mul(f1, R)), 2, N // 2 - 1)


# W_o and Q of Lemma 10 as polynomials: {(power of x, power of s): coefficient}
WO = {(0, 0): 4, (0, 1): -4, (0, 2): 16, (1, 0): 20, (1, 1): -32, (2, 0): 36, (2, 1): -32,
      (3, 0): 32, (4, 0): 16}
QO = {(0, 1): -1, (0, 2): 2, (1, 0): 2, (1, 1): -4, (2, 0): 4, (2, 1): -4, (3, 0): 4, (4, 0): 2}


def Wo(x, s):  # W_o at two series
    total = [0] * (N + 1)
    for (a, b), c in WO.items():
        t = one()
        for factor in [x] * a + [s] * b:
            t = mul(t, factor)
        total = add(total, sc(c, t))
    return total


uphi3 = mul(u, mul(phi, mul(phi, phi)))
s = Xm(mul(e(psi, 4), e(psi, 4)))
checks["od(u phi^3) = psi(q^4) Wo(V(q^2), q psi(q^4)^2)"] = (
    od(uphi3)[: N // 2] == mul(e(psi, 4), Wo(e(V, 2), s))[: N // 2])


def cong(a, b, m, upto):
    return divisible(add(a, sc(-1, b)), m, upto)


HALF = (N - 1) // 2      # last coefficient of od S that is known
QUART = (HALF - 1) // 2  # last coefficient of od od S that is known
R0 = add(one(), VM, mul(VM, VM))
f1cube = mul(f1, mul(f1, f1))
checks["Lemma 4: f1^3 = psi phi(-q)^2"] = f1cube == mul(psi, mul(phiM, phiM))
checks["Lemma 4: (1 + phi(-q)^2)/2 = 1 + 2 VM + 2 VM^2"] = (
    add(one(), mul(phiM, phiM)) == sc(2, u))
checks["Lemma 4: A = psi u"] = A == mul(psi, u)
checks["Lemma 4: psi (1 + VM + VM^2) = H"] = mul(psi, R0) == H
checks["Zq = 1 mod 4"] = cong(Zq, one(), 4, N)
checks["Lemma 5: ev G = phi(q^2) D"] = ev(G)[: N // 2 + 1] == mul(e(phi, 2), D)[: N // 2 + 1]
checks["Lemma 5: od G = 2 psi(q^4) D"] = (
    od(G)[: HALF + 1] == sc(2, mul(e(psi, 4), D))[: HALF + 1])
checks["Corollary 7: sigma(4k+2) = 0 mod 4"] = all(x % 4 == 0 for x in G[2::4])
checks["Corollary 7: sigma(4k) = [q^k] f1 mod 4"] = all(
    (G[4 * n] - f1[n]) % 4 == 0 for n in range(N // 4 + 1))
checks["Corollary 7: 4 | sigma(4k) when [q^k] f1 = 0"] = all(
    G[4 * n] % 4 == 0 for n in range(N // 4 + 1) if f1[n] == 0)
checks["Lemma 8: [q^m] f1 = 0 for m = 3,4 mod 5 and m = 3,4,6 mod 7"] = all(
    f1[m] == 0 for m in range(N + 1) if m % 5 in (3, 4) or m % 7 in (3, 4, 6))
checks["Lemma 8: k(3k-1)/2 is never 3,4 mod 5 and never 3,4,6 mod 7"] = all(
    k * (3 * k - 1) // 2 % 5 not in (3, 4) and k * (3 * k - 1) // 2 % 7 not in (3, 4, 6)
    for k in range(-35, 36))
wq = {key: 8 * c for key, c in QO.items()}  # 4(1 + x + x^2 + s) + 8 Q
for key in [(0, 0), (1, 0), (2, 0), (0, 1)]:
    wq[key] = wq.get(key, 0) + 4
checks["Lemma 10: Wo = 4(1 + x + x^2 + s) + 8 Q"] = WO == wq
K = add(one(), e(V, 2), mul(e(V, 2), e(V, 2)), s)
rhs = mul(mul(f1, e(psi, 4)), K)
checks["Lemma 11: Zq^3 od D = 4 f1 psi(q^4) K mod 8"] = cong(
    mul(mul(Zq, mul(Zq, Zq)), od(D)), sc(4, rhs), 8, HALF)
checks["Theorem 13: od(f1 psi(q^4) K) = 0 mod 2"] = divisible(od(rhs), 2, HALF)
checks["Theorem 14: od od ev G = 0 mod 8"] = all(x % 8 == 0 for x in G[6::8])
checks["Theorem 15: od od od G = 0 mod 16"] = all(x % 16 == 0 for x in G[7::8])


# Section 6: finite identities. Polynomials in q are dicts {exponent: coefficient}.
def pm(a, b):
    c = {}
    for i, x in a.items():
        for j, y in b.items():
            c[i + j] = c.get(i + j, 0) + x * y
    return {i: x for i, x in c.items() if x}


def pa(*ps):
    c = {}
    for p in ps:
        for i, x in p.items():
            c[i] = c.get(i, 0) + x
    return {i: x for i, x in c.items() if x}


def prod(ps):
    r = {0: 1}
    for p in ps:
        r = pm(r, p)
    return r


def gauss(n, k):
    if k == 0:
        return {0: 1}
    if n == 0:
        return {}
    return pa(gauss(n - 1, k), pm({n - 1 - (k - 1): 1}, gauss(n - 1, k - 1)) if k <= n else {})


def poch(n, step=1):  # (q^step; q^step)_n
    return prod([{0: 1, step * (i + 1): -1} for i in range(n)])


def eN(M, i):
    m = i - M - 1 if i > M else M - i
    return 0 if i == M else m * (m + 1) // 2


SMALL = 5
checks["[n,k] (q)_k (q)_(n-k) = (q)_n, n <= 8"] = all(
    pm(gauss(n, k), pm(poch(k), poch(n - k))) == poch(n) for n in range(9) for k in range(n + 1))
fin = phi_ok = cube_ok = sum_ok = True
for M in range(SMALL + 1):
    g = [gauss(2 * M, i) for i in range(2 * M + 1)]
    for z in range(-M - 2, M + 3):  # 2M+5 values of zeta: enough for degree 2M
        left = prod([pm(pa({0: 1}, {k: z}), pa({0: z}, {k + 1: 1})) for k in range(M)])
        right = pa(*[pm(g[i], {eN(M, i): z ** i}) for i in range(2 * M + 1)])
        fin &= pa(left) == right
    odd = prod([{0: 1, 2 * k + 1: -1} for k in range(M)])
    phi_ok &= pm({0: (-1) ** M}, pm(odd, odd)) == pa(
        *[pm({2 * a: c for a, c in g[i].items()}, {(i - M) ** 2: (-1) ** i})
          for i in range(2 * M + 1)])
    sum_ok &= pa(*[{eN(M, i): i * (-1) ** i} for i in range(2 * M + 1)]) == pa(
        *[{m * (m + 1) // 2: -(-1) ** (M + m) * (2 * m + 1)} for m in range(M)])
    if M:
        cube_ok &= pm({0: -(-1) ** M}, pm(poch(M - 1), poch(M))) == pa(
            *[pm(g[i], {eN(M, i): i * (-1) ** i}) for i in range(2 * M + 1)])
checks["finite triple product, N <= 5"] = fin
checks["finite identity for (G1), N <= 5"] = phi_ok
checks["finite identity for (G3), 1 <= N <= 5"] = cube_ok
checks["sum of i (-1)^i q^(e_N(i)), N <= 5"] = sum_ok

ok = True
for name, val in checks.items():
    print(("ok   " if val else "FAIL ") + name)
    ok &= val
sigma = G
cong7 = (
      all(sigma[10 * n + 2] % 4 == 0 for n in range((N - 2) // 10 + 1)),
      all(sigma[10 * n + 6] % 4 == 0 for n in range((N - 6) // 10 + 1)),
      all(sigma[14 * n + 2] % 4 == 0 for n in range((N - 2) // 14 + 1)),
      all(sigma[14 * n + 10] % 4 == 0 for n in range((N - 10) // 14 + 1)),
      all(sigma[14 * n + 12] % 4 == 0 for n in range((N - 12) // 14 + 1)),
      all(sigma[8 * n + 6] % 8 == 0 for n in range((N - 6) // 8 + 1)),
      all(sigma[8 * n + 7] % 16 == 0 for n in range((N - 7) // 8 + 1)))
print(("ok   " if all(cong7) else "FAIL ") + "the seven congruences of Theorem 1")
ok &= all(cong7)
print("N =", N, "ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")
