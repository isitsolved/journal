"""Checks for each lemma of the proof of IIS-N-00001 (report by opus55-lantern).
Run: python -X utf8 n00001_proof_check.py
"""
from math import comb, factorial, log
import mpmath as mp

N = 200
S = [[0] * (N + 2) for _ in range(N + 2)]
S[0][0] = 1
for n in range(1, N + 2):
    for k in range(1, n + 1):
        S[n][k] = k * S[n - 1][k] + S[n - 1][k - 1]

# Lemma 1 (Lewis-Won): S(n+1,k) <= C(k+1,2) S(n,k), 1<=k<=n
assert all(S[n + 1][k] * 2 <= k * (k + 1) * S[n][k] for n in range(1, N + 1) for k in range(1, n + 1))
print("Lemma 1 ok for n <=", N)

# Step 0: A_k < 0 for 2<=k<=m, A_1 = 0, A_{m+1} > 0  (c = k! S)
for m in range(2, N):
    c0 = [factorial(k) * S[m][k] for k in range(m + 2)]
    c1 = [factorial(k) * S[m + 1][k] for k in range(m + 2)]
    sg = [c1[k] ** 2 - k ** 4 * c0[k] ** 2 for k in range(1, m + 2)]
    assert sg[0] == 0 and all(x < 0 for x in sg[1:-1]) and sg[-1] > 0
print("Step 0 sign pattern ok for m <", N)

# Lemma 2: S(n,n-j) * j! <= C(n,2)^j
assert all(S[n][n - j] * factorial(j) <= comb(n, 2) ** j for n in range(1, N + 1) for j in range(n))
print("Lemma 2 ok for n <=", N)

# Lemma 3 (GKP 6.43): S(n,n-j) = sum_k E2(j,k) C(n+j-1-k, 2j); sum_k E2(j,k) = (2j-1)!!
JM = 25
E2 = [[0] * (JM + 1) for _ in range(JM + 1)]
E2[0][0] = 1
for n in range(1, JM + 1):
    for k in range(n):
        E2[n][k] = (k + 1) * E2[n - 1][k] + ((2 * n - 1 - k) * E2[n - 1][k - 1] if k else 0)
for j in range(1, JM + 1):
    assert sum(E2[j]) == factorial(2 * j) // (2 ** j * factorial(j))
    for n in range(j + 1, N + 1):
        assert S[n][n - j] == sum(E2[j][k] * comb(n + j - 1 - k, 2 * j) for k in range(j))
print("Lemma 3 (GKP 6.43) identity ok for j <=", JM, "n <=", N)

# Corollary: 1+2j/(n-j) <= S(n+1,n+1-j)/S(n,n-j) <= 1+2j/(n-2j+1), and lower bound
from fractions import Fraction as Fr
for j in range(1, JM + 1):
    for n in range(2 * j, N):
        r = Fr(S[n + 1][n + 1 - j], S[n][n - j])
        assert 1 + Fr(2 * j, n - j) <= r <= 1 + Fr(2 * j, n - 2 * j + 1), (n, j)
        lo = Fr(factorial(2 * j), 2 ** j * factorial(j)) * comb(n, 2 * j)
        assert lo <= S[n][n - j]
print("ratio and lower bounds ok")

# Step 4: m*(Delta - 2 mu (log m + 3)/m) / log(m)^2 stays bounded, d in [0, log m]
mp.mp.dps = 40
mu = mp.besseli(1, 1) / (2 * mp.besseli(0, 1))


def lse(xs):
    M = max(xs)
    return M + mp.log(mp.fsum(mp.exp(x - M) for x in xs))


J = 40
targets = {1000, 10000, 100000}
D = [1] + [0] * J
snap = {}
for n in range(2, 100002):
    for j in range(J, 0, -1):
        if n - j > 0:
            D[j] += (n - j) * D[j - 1]
    if n in targets or n - 1 in targets:
        snap[n] = list(D)
for m in sorted(targets):
    L = mp.log1p(mp.mpf(1) / m)
    E = mp.log(m + 1) / L
    worst = 0
    for d in (0, mu * (mp.log(m) + 3), mp.log(m)):
        def logG(s, eta):
            return lse([2 * (mp.log(snap[s][j]) + mp.loggamma(s - j + 1) - mp.loggamma(s + 1)
                             + eta * mp.log1p(-mp.mpf(j) / s)) for j in range(J + 1)])
        Delta = logG(m + 1, E - d - 2) - logG(m, E - d)
        err = (Delta - 2 * mu * (mp.log(m) + 3) / m) * m ** 2 / mp.log(m) ** 2
        worst = max(worst, abs(err))
    print(f"m={m}: max over d of |Delta - 2mu(log m+3)/m| * m^2/log^2 m = {mp.nstr(worst, 6)}")
