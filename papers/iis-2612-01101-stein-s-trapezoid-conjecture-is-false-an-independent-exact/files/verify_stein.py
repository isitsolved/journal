#!/usr/bin/env python3
"""Independent verifier for the claimed counterexample to Stein's trapezoid conjecture
(Zenodo 10.5281/zenodo.24885614).  Written from scratch; uses only the witness data
(patch polynomial, root intervals, vertex coordinates, faces, weights).
It does NOT use the degree-435 polynomials: the negative real conjugate is obtained
by a Galois argument (P irreducible + 2-transitive Galois group via Dedekind).

usage: python3 -I verify_stein.py <extracted_zip_dir>
"""
import json, sys, itertools
from fractions import Fraction as Fr
import mpmath
from mpmath import iv

D = sys.argv[1]
W = json.load(open(D + '/certificate/witness.json'))
PJ = json.load(open(D + '/certificate/polynomials.json'))
assert PJ['order'] == 'descending'
P = [int(c) for c in PJ['patch']][::-1]          # ascending, monic degree 30
n = len(P) - 1
assert n == 30 and P[-1] == 1
N = int(W['N_patch'])                             # 2308
names = W['vertex_names']
faces = W['face_names']
wts = [int(x) for x in W['weights']]

def coordpoly(e):
    den = int(e['den']); assert den > 0
    return [Fr(int(c), den) for c in e['num']]
V = {names[i]: (coordpoly(W['local_coordinates'][i][0]), coordpoly(W['local_coordinates'][i][1]))
     for i in range(len(names))}

# ---------- exact polynomial arithmetic in Q[u]/(P) ----------
def trim(a):
    a = list(a)
    while a and a[-1] == 0: a.pop()
    return a
def add(a, b):
    m = max(len(a), len(b)); return trim([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(m)])
def neg(a): return [-x for x in a]
def sub(a, b): return add(a, neg(b))
def mul(a, b):
    if not a or not b: return []
    r = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x == 0: continue
        for j, y in enumerate(b): r[i + j] += x * y
    return trim(r)
def red(a):
    a = trim(a)
    while len(a) > n:
        c = a[-1]; k = len(a) - 1 - n
        for i in range(n + 1): a[k + i] -= c * P[i]
        a = trim(a)
    return a
def const(c): return trim([Fr(c)])

def det(A, B, C):
    """doubled signed area of triangle ABC, as polynomial in u (unreduced)"""
    return sub(mul(sub(B[0], A[0]), sub(C[1], A[1])), mul(sub(C[0], A[0]), sub(B[1], A[1])))

# ---------- A. face areas exactly ----------
assert sum(wts) == 2 * N, sum(wts)
for f, w in zip(faces, wts):
    a, b, c = (V[ch] for ch in f)
    assert red(det(a, b, c)) == const(Fr(w, 2)), f
print("A. all 14 face doubled areas equal weight/2 exactly in Q[u]/(P)   (sum of weights = %d = 2N)" % sum(wts))

# ---------- root isolation (exact rational bisection) ----------
def Pval(x):  # exact at Fraction
    r = Fr(0)
    for c in reversed(P): r = r * x + c
    return r
roots = []
for lo, hi in W['patch_root_intervals']:
    lo, hi = Fr(lo), Fr(hi)
    slo, shi = Pval(lo), Pval(hi)
    assert slo * shi < 0
    for _ in range(1700):
        m = (lo + hi) / 2; sm = Pval(m)
        if sm == 0: lo = hi = m; break
        if (sm < 0) == (slo < 0): lo = m
        else: hi = m
    roots.append((lo, hi))
assert roots[0][1] < roots[1][0]
print("   two distinct real roots of P isolated to width < 2^-1690:", [float(r[0]) for r in roots])

iv.prec = 5000
def ivpoly(a, U):
    r = iv.mpf(0)
    for c in reversed(a): r = r * U + iv.mpf(c.numerator) / c.denominator
    return r
def sign(a, U):
    """certified sign of polynomial a at the root enclosed by U; 0 only if a == 0 mod P"""
    v = ivpoly(a, U)
    if v.a > 0: return 1
    if v.b < 0: return -1
    assert red(a) == [], "undetermined sign but not identically zero mod P"
    return 0

# ---------- B. each patch tiles its local trapezoid ----------
def halfwidth(y):   # (u + (N-2u) y)/2
    return mul(const(Fr(1, 2)), add([Fr(0), Fr(1)], mul(add(const(N), [Fr(0), Fr(-2)]), y)))

for k, (lo, hi) in enumerate(roots):
    Ulo = iv.mpf(lo.numerator) / iv.mpf(lo.denominator); Uhi = iv.mpf(hi.numerator) / iv.mpf(hi.denominator)
    U = iv.mpf([Ulo.a, Uhi.b]); assert U.delta < iv.mpf(2) ** -1600
    # containment of every vertex in Q(u) (Q convex => every face inside Q)
    for v, (x, y) in V.items():
        h = halfwidth(y)
        assert sign(y, U) >= 0 and sign(sub(const(1), y), U) >= 0, v
        assert sign(sub(h, x), U) >= 0 and sign(add(h, x), U) >= 0, v
    # Q(u) is a genuine trapezoid with positive parallel sides u and N-u
    assert sign([Fr(0), Fr(1)], U) > 0 and sign(add(const(N), [Fr(0), Fr(-1)]), U) > 0
    # pairwise interior-disjointness by an exact-sign separating edge
    tri = [tuple(V[ch] for ch in f) for f in faces]
    for i, j in itertools.combinations(range(len(tri)), 2):
        ok = False
        for S, T in ((tri[i], tri[j]), (tri[j], tri[i])):
            for e in range(3):
                A, B = S[e], S[(e + 1) % 3]
                if all(sign(det(A, B, Cc), U) <= 0 for Cc in T):
                    ok = True; break
            if ok: break
        assert ok, (faces[i], faces[j])
    print("B. patch %d: all 10 vertices in Q(u_%d); 91 face pairs separated by an edge line (exact signs);" % (k + 1, k + 1))
    print("   total face area = %s = area of Q(u) = (u + (N-u))/2 = %d  => faces tile Q(u)" % (Fr(sum(wts), 4), N // 2))

# ---------- C. gluing ----------
# patch k sheared by x -> x + shift_k(y), shift_1 = L1/2, shift_2 = L1 + L2/2, L_i = u_i + (N-2u_i) y.
# Shears preserve area and straight lines.  Patch 1 maps onto {0 <= x <= L1(y)}, patch 2 onto
# {L1(y) <= x <= L1(y)+L2(y)}; they share the straight seam x = L1(y) and their union is the
# trapezoid 0 <= x <= U + (2N-2U) y, 0<=y<=1 with bottom U=u1+u2 and top 2N-U.
assert W['gluing']['width_shift_rows'] == [["1/2", "0"], ["1", "1/2"]]
print("C. shears glue the two tiled patches along the straight seam x=L1(y) into the trapezoid with")
print("   parallel sides U=u1+u2 (bottom) and 2N-U (top), height 1; each face of weight w is fanned into w")
print("   equal triangles of doubled area 1/2 -> %d equal-area triangles in total (two patches)." % (2 * sum(wts)))
mpmath.mp.prec = 200
u1 = mpmath.mpf(roots[0][0].numerator) / roots[0][0].denominator
u2 = mpmath.mpf(roots[1][0].numerator) / roots[1][0].denominator
r = (2 * N - u1 - u2) / (u1 + u2)
print("   base ratio r = top/bottom = (2N-U)/U ~", mpmath.nstr(r, 20))

# ---------- D. Galois: P irreducible and 2-transitive ----------
def pmod(a, p): return [x % p for x in a]
def ptrim(a):
    while a and a[-1] == 0: a.pop()
    return a
def pdivmod(a, b, p):
    a = ptrim(list(a)); b = ptrim(list(b)); inv = pow(b[-1], p - 2, p); q = [0] * max(0, len(a) - len(b) + 1)
    while len(a) >= len(b):
        c = a[-1] * inv % p; k = len(a) - len(b); q[k] = c
        for i in range(len(b)): a[k + i] = (a[k + i] - c * b[i]) % p
        ptrim(a)
    return ptrim(q), a
def pmulmod(a, b, m, p):
    r = [0] * (len(a) + len(b) - 1) if a and b else []
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): r[i + j] = (r[i + j] + x * y) % p
    return pdivmod(r, m, p)[1]
def ppowx(e, m, p):   # x^e mod m
    res = [1]; base = pdivmod([0, 1], m, p)[1]
    while e:
        if e & 1: res = pmulmod(res, base, m, p)
        base = pmulmod(base, base, m, p); e >>= 1
    return res
def pgcd(a, b, p):
    a = ptrim(list(a)); b = ptrim(list(b))
    while b: a, b = b, pdivmod(a, b, p)[1]
    inv = pow(a[-1], p - 2, p); return [x * inv % p for x in a]
def deriv(a, p): return ptrim([(i * a[i]) % p for i in range(1, len(a))])
def primes_div(d): return [q for q in range(2, d + 1) if d % q == 0 and all(q % s for s in range(2, q))]
def rabin_irreducible(f, p):
    d = len(f) - 1
    if ptrim(sub_p(ppowx(p ** d, f, p), [0, 1], p)): return False
    for q in primes_div(d):
        g = pgcd(f, sub_p(ppowx(p ** (d // q), f, p), [0, 1], p), p)
        if len(g) > 1: return False
    return True
def sub_p(a, b, p):
    m = max(len(a), len(b)); return ptrim([((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % p for i in range(m)])

p1, p2 = 223, 1259
f1 = pmod(P, p1); f2 = pmod(P, p2)
assert len(pgcd(f1, deriv(f1, p1), p1)) == 1 and len(pgcd(f2, deriv(f2, p2), p2)) == 1   # squarefree => p does not divide disc
assert rabin_irreducible(f1, p1)
lin = pgcd(f2, sub_p(ppowx(p2, f2, p2), [0, 1], p2), p2)     # product of linear factors
assert len(lin) == 2, "expected exactly one root mod 1259"
rest, rem = pdivmod(f2, lin, p2); assert not rem
assert len(rest) - 1 == 29 and rabin_irreducible(rest, p2)
root1259 = (-lin[0]) % p2
print("D. P squarefree mod 223 and mod 1259; irreducible mod 223 (Rabin test) => P irreducible over Q;")
print("   mod 1259: P = (x-%d) * (irreducible of degree 29) => Gal(P) contains a 29-cycle fixing a root (Dedekind)," % root1259)
print("   so the stabiliser of every root is transitive on the other 29 roots: Gal(P) is 2-transitive.")

# ---------- E. a certified non-real root with negative real part ----------
mpmath.mp.dps = 120
zs = mpmath.polyroots([mpmath.mpf(c) for c in reversed(P)], maxsteps=400, extraprec=2000)
cands = [z for z in zs if mpmath.im(z) > 1e-6 and mpmath.re(z) < 0]
assert cands
z = cands[0]
a = Fr(mpmath.nstr(mpmath.re(z), 100)); b = Fr(mpmath.nstr(mpmath.im(z), 100))
def gval(coeffs, a, b):   # exact evaluation at a+bi, returns (re, im)
    re, im = Fr(0), Fr(0)
    for c in reversed(coeffs): re, im = re * a - im * b + c, re * b + im * a
    return re, im
pr, pi_ = gval(P, a, b)
dP = [i * P[i] for i in range(1, n + 1)]
dr, di = gval(dP, a, b)
# some root w of P satisfies |w - z| <= n |P(z)| / |P'(z)|   (since P'/P = sum 1/(z - w_i))
rho2 = Fr(n * n) * (pr * pr + pi_ * pi_) / (dr * dr + di * di)
assert rho2 < Fr(1, 10 ** 40)
rho = Fr(1, 10 ** 20)
assert a + rho < 0 and b - rho > 0
print("E. certified root w of P with |w - (%.12f + %.12f i)| < 1e-20: non-real, Re w < 0." % (float(a), float(b)))
# 2-transitivity gives sigma in Gal with sigma(u1)=w, sigma(u2)=conj(w); r=(2N-U)/U is a rational
# function of U=u1+u2, hence sigma(r) = (2N - 2Re w)/(2Re w), a real number, and negative since Re w<0.
Re = Fr(a)
lo_s = (2 * N - 2 * (Re + rho)) / (2 * (Re + rho)); hi_s = (2 * N - 2 * (Re - rho)) / (2 * (Re - rho))
print("   => r has the REAL conjugate sigma(r) = (2N-2Re w)/(2Re w) in [%.10f, %.10f] < 0." % (float(min(lo_s, hi_s)), float(max(lo_s, hi_s))))
assert max(lo_s, hi_s) < 0
print("   (r itself is positive: %s; and r is irrational since it has a conjugate != r)" % mpmath.nstr(r, 15))
print("PASS: independent verification of an equidissection of a trapezoid whose base ratio has a negative real conjugate.")
