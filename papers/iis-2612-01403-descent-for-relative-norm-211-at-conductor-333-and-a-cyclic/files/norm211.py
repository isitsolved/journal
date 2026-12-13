"""Certificate for conductor 333 and relative norm 211. Python 3.10+."""
from math import gcd, isqrt, prod

if not __debug__:
    raise RuntimeError("Run without -O to enable assertions.")
m, q = 333, 211
Q = q**3
packed = [
    -406, -66, 70, -227, -29, -42, -79, -243, 27, 19, 326, -15, 145, 173,
    -109, 119, 27, -70, 205, 114, 10, 48, -187, -171, -169, 124, 42, -6,
    64, 160, -7, 231, -215, 50, -400, 257, 148, 199, -214, -169, 75, -100,
    59, -15, -118, 70, -11, 54, 81, -68, -101, 78, -260, 49, -64, -146, 74,
    94, -328, 17, -49, 234, 280, -299, -27, -45, 103, 61, 111, -166, 16,
    -8, 61, 211, -351, -216, 128, -134, -84, -129, -35, 38, 89, 399, 159,
    112, -203, -59, -59, 255, 211, -104, -85, -67, 339, 17, 164, -346, 277,
    5, 64, 31, -347, -66, -180, 265, -25, -438, 57, 78, 208, 153, -97]
rows = [
    (561529, 1121934943, 653424838, [
        237491, 362230, 464991, 51770, 202020, 148326, 539789, 970, 307721,
        537999, 201833, 348391, 105482, 398519, 129012, 99676, 205158,
        404277, 149864, 107656, 299143, 132009, 457017, 485258, 105481,
        379776, 127222, 517147, 367868, 460138, 307315, 467712, 4091,
        504001, 1, 0]),
    (523, 4876453, 4357623, [
        234, 26, 318, 219, 318, 113, 163, 179, 113, 240, 266, 270, 0, 436,
        240, 189, 334, 219, 193, 270, 496, 289, 344, 244, 1, 279, 163, 193,
        496, 260, 257, 497, 263, 87, 1, 0]),
    (19, 25309, 10909, [
        9, 0, 3, 2, 3, 17, 10, 3, 17, 15, 4, 13, 0, 17, 15, 9, 10, 2, 17,
        13, 1, 10, 16, 6, 1, 13, 10, 17, 1, 10, 15, 0, 9, 2, 1, 0]),
    (9, 4663, 3394, [
        2, 0, 4, 2, 4, 4, 8, 4, 4, 3, 6, 3, 0, 4, 3, 1, 8, 2, 7, 3, 1, 7,
        5, 6, 1, 3, 8, 7, 1, 7, 3, 0, 2, 5, 1, 0]),
]

def rep(i):
    return min(i * q**k % m for k in range(3))

U = [i for i in range(m) if gcd(i, m) == 1]
S = [i for i in U if i == rep(i) and i < rep(-i)]
R = [i for i in range(m) if i == rep(i)]
assert len(S) == 36 and len(R) == len(packed) == 113
coeff = dict(zip(R, packed))
J = [coeff[rep(i)] for i in range(m)]
h = [sum(x * J[i-j] for i, x in enumerate(J)) for j in range(m)]
h[0] -= Q
assert all(h[i]-h[i-9]-h[i-111]+h[i-120] == 0 for i in range(m))

# X^3 = 1920027 X^2 - 5592367 X + 2698886, coefficients modulo Q.
assert all((t**3-1920027*t*t+5592367*t-2698886) % q for t in range(q))
P = [(1, 0, 0)]
for _ in range(m):
    a, b, c = P[-1]
    P.append((2698886*c % Q, (a-5592367*c) % Q, (b+1920027*c) % Q))
assert P[m] == P[0]
assert len({tuple(x % q for x in r) for r in P}) == m
C = {}
for b in U:
    y = [sum(x * P[i*b % m][j] for i, x in enumerate(J)) for j in range(3)]
    C[b] = [1, q, q*q, Q].index(gcd(Q, *y))
assert all(C[b] == C[b*q % m] and C[b]+C[-b % m] == 3 for b in U)

def project(d, ell, w, v):
    assert ell > 2 and all(ell % i for i in range(2, isqrt(ell)+1))
    assert ell != q and d % 2 and (ell-1) % d == 0 and len(v) == len(S)
    assert pow(w, m, ell) == 1 and len({pow(w, i, ell) for i in range(m)}) == m
    H = (ell-1)//d
    assert pow(w, 222*H*sum(b*a for b, a in zip(S, v)), ell) == 1
    F = {}
    for b in U:
        F[b] = sum(x * pow(w, i*b, ell) for i, x in enumerate(J)) % ell
    assert all(F[b] and F[b] == F[b*q % m] for b in U)
    D = {b: F[b]*pow(F[-b % m], -1, ell) % ell for b in U}
    W = {}
    for t in S:
        I = [b*pow(t, -1, m) % m for b in S]
        assert sum(a*(2*C[i]-3) for a, i in zip(v, I)) % d == 0
        y = prod(pow(D[i], a, ell) for a, i in zip(v, I))
        W[t] = pow(y, H, ell)
        assert pow(W[t], d, ell) == 1
    return W

tables = [project(*r) for r in rows]
primes = [r[1] for r in rows]
one = (1,)*len(rows)
def mul(x, y):
    return tuple(a*b % p for a, b, p in zip(x, y, primes))

def inv(x):
    return tuple(pow(a, -1, p) for a, p in zip(x, primes))

weights = {}
for t in S:
    y = tuple(W[t] for W in tables)
    for k in range(3):
        weights[t*q**k % m] = y
        weights[-t*q**k % m] = inv(y)
assert sorted(weights) == U
seen, triples = set(), []
for b in U:
    if b in seen:
        continue
    orbit = [b*112**j % m for j in range(3)]
    seen.update(s*t*q**k % m for t in orbit
                for s in (1, -1) for k in range(3))
    a, c, e = (weights[t] for t in orbit)
    assert mul(mul(a, c), e) == one
    choices = {one, a, c, e, inv(a), inv(c), inv(e)}
    assert len(choices) == 7
    triples.append(choices)
assert len(triples) == 12 and sorted(seen) == U

def products(parts):
    A = {one}
    for part in parts:
        A = {mul(x, y) for x in A for y in part}
    assert len(A) == 7**6
    return A

L, R = products(triples[:6]), products(triples[6:])
assert L & R == {one}
assert sum(gcd(i, 111) == 1 for i in range(111))*q == 15192 > 111**2
print("Half-products:", len(L), len(R), "intersection:", L & R)
print("Sign assignments:", 2**len(triples), "energy:", 15192, ">", 111**2)
