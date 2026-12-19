#!/usr/bin/env python3
"""Independent exact checks for the certificates in this package (Python 3.9+, standard library).

1. Re-implements the rule system and reproduces the four certificates:
      (m,d) = (4,2), (3,3), (5,2) directly, and (3,4) with the minimal-counterexample test.
2. Soundness sanity check: every Hilbert function of a monomial ideal containing x_1^d..x_m^d
   (every down-set of the box [0,d-1]^m) is accepted by the rules and obeys the bound.
3. Lin-Singhal's H'_{r-(m-1)}(d,m), computed from their lexicographic tuple list, equals the
   digit formula t_{N-r}, and c(L) <= N-r implies L <= H'.
4. Attainment: for every r, an initial segment of the grid {0..d-1}^m in P^m(F_p) with t_{N-r}
   points is the exact base locus of its degree-d forms, which have dimension r (exact ranks mod p).
5. Records the residual candidate lists for (6,2), (3,5), (4,3), which remain open.
"""
import sys
from itertools import product
from math import comb
from functools import lru_cache

sys.setrecursionlimit(100000)

# ---------------------------------------------------------------- combinatorics
def mrep(v, i):
    rep, k = [], i
    while v > 0 and k > 0:
        n = k
        while comb(n + 1, k) <= v:
            n += 1
        rep.append((n, k)); v -= comb(n, k); k -= 1
    return rep

def mac_up(v, i):
    return sum(comb(n + 1, k + 1) for n, k in mrep(v, i))

@lru_cache(None)
def ci_hf(types):
    p = [1]
    for e in types:
        q = [0] * (len(p) + e - 1)
        for i, c in enumerate(p):
            for j in range(e):
                q[i + j] += c
        p = q
    return tuple(p)

def digit_sum(n, d):
    s = 0
    while n:
        s += n % d; n //= d
    return s

@lru_cache(None)
def c_of(L, m, d):
    if L >= d ** m:
        return comb(m + d, d) - m
    return sum(1 for n in range(L) if digit_sum(n, d) <= d)

def strip(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return tuple(a)

def g(a, i):
    return a[i] if i < len(a) else 0

def bound_holds(a, m, d):
    return sum(a[:d + 1]) >= c_of(sum(a), m, d)

# ---------------------------------------------------------------- rules (same as Lean `chk`)
def growth_ok(a, d):
    for i in range(1, len(a) - 1):
        u = mac_up(a[i], i)
        if a[i + 1] > u:
            return False
        if i + 1 >= d and a[i] != 0 and a[i + 1] >= u:
            return False
    return True

def lemma2_ok(a, d):
    return d < 3 or g(a, d + 1) + 1 < d or comb(d + 2, 2) - 2 + 2 * d - 1 <= sum(g(a, i) for i in range(d + 1))

def ci_types(a, m, d):
    types = [tuple([d] * m)]
    for e in range(2, d):
        full = comb(e + m - 1, m - 1)
        if g(a, e) < full:
            types.append(tuple([e] + [d] * (m - 1)))
            if m >= 2 and comb(e + m - 2, m - 1) < full - g(a, e):
                types.append(tuple([e, e] + [d] * (m - 2)))
    return types

def all_links(a, m, d):
    out = []
    for T in ci_types(a, m, d):
        D = ci_hf(T)
        aa = tuple(a) + (0,) * (len(D) - len(a))
        if aa == D:
            continue
        link = lambda x: tuple(D[j] - x[len(D) - 1 - j] for j in range(len(D)))
        out.append(link(aa))
        for t in range(len(D)):
            tr = aa[:t + 1] + (0,) * (len(D) - t - 1)
            if tr != aa:
                out.append(link(tr))
    return out

def ci_bound_ok(a, m, d):
    for T in ci_types(a, m, d):
        D = ci_hf(T)
        if len(a) > len(D) or any(a[i] > D[i] for i in range(len(a))):
            return False
    return True

V42 = None   # certified (4,2) Hilbert functions, filled in below

def vsplit(a, m):
    """Rule V for d = 2: a_t = q0_t + q1_{t-1}, q1 zero or in V42, q0 in V42, q1 <= q0."""
    n = len(a)
    for q1 in [()] + sorted(V42):
        q0 = tuple(a[t] - (g(q1, t - 1) if t else 0) for t in range(n))
        if any(x < 0 for x in q0):
            continue
        if g(q0, 0) != 1 or g(q0, 1) != m - 1:
            continue
        if any(g(q1, u) > q0[u] for u in range(n)):
            continue
        if strip(q0) in V42 and (strip(q1) == () or strip(q1) in V42):
            return True
    return False

def chk(a0, m, d, full, use_v=False):
    a = strip(a0)
    if not a:
        return True
    if a[0] != 1:
        return False
    if len(a) == 1:
        return True
    if a[1] > m:
        return False
    if a[1] < m:
        return chk(a, a[1], d, True, use_v)
    if not (growth_ok(a, d) and lemma2_ok(a, d) and ci_bound_ok(a, m, d)):
        return False
    if use_v and 2 <= m <= 5 and g(a, 2) <= m - 1:
        if not vsplit(a + (0,) * (m + 1 - len(a)), m):
            return False
    if not full:
        return True
    return all(chk(ap, m, d, False, use_v) for ap in all_links(a, m, d))

def mc_possible(a0, m, d):
    a = strip(a0)
    L = sum(a)
    if sum(g(a, i) for i in range(d + 1)) + 1 != c_of(L, m, d):
        return False
    if not (d ** m <= L - 1 or digit_sum(L - 1, d) <= d):
        return False
    for ap0 in all_links(a, m, d):
        ap = strip(ap0)
        if len(ap) >= 2 and sum(ap) < L and not bound_holds(ap, m, d):
            return False
    return True

def candidates(m, d):
    """Same pruned enumeration as Lean `seqs`: a_0 = 1, a_1 <= m, a_i <= D_i, rules M and G."""
    D = ci_hf(tuple([d] * m))
    out = []
    def rec(pre):
        i = len(pre)
        if i == len(D):
            out.append(tuple(pre)); return
        cap = min(m, D[1]) if i == 1 else D[i]
        for v in range(cap + 1):
            if i >= 2:
                u = mac_up(pre[i - 1], i - 1)
                if v > u or (i >= d and pre[i - 1] != 0 and v >= u):
                    continue
            rec(pre + [v])
    rec([1])
    return out

# ---------------------------------------------------------------- 2. monomial ground truth
def downset_hfs(m, d):
    pts = sorted(product(range(d), repeat=m), key=lambda p: (sum(p), p))
    idx = {p: i for i, p in enumerate(pts)}
    preds = [[idx[p[:i] + (p[i] - 1,) + p[i + 1:]] for i in range(m) if p[i] > 0] for p in pts]
    s = m * (d - 1)
    hfs, inc, hf = set(), [False] * len(pts), [0] * (s + 1)
    def rec(i):
        if i == len(pts):
            hfs.add(tuple(hf)); return
        rec(i + 1)
        if all(inc[j] for j in preds[i]):
            inc[i] = True; hf[sum(pts[i])] += 1
            rec(i + 1)
            inc[i] = False; hf[sum(pts[i])] -= 1
    rec(0)
    hfs.discard(tuple([0] * (s + 1)))
    return hfs

# ---------------------------------------------------------------- 3. Lin-Singhal's H'
def tuples(s, k):
    if k == 1:
        yield (s,); return
    for x in range(s, -1, -1):
        for t in tuples(s - x, k - 1):
            yield (x,) + t

def hls(m, d, r):
    omega = [t for t in tuples(d, m + 1) if d not in t[1:m]]
    alpha = omega[r - m]
    return sum(alpha[i] * d ** (m - 1 - i) for i in range(m))

def t_of(m, d, H):
    """H-th admissible number (0-indexed); d^m is the last one."""
    adm = [n for n in range(d ** m) if digit_sum(n, d) <= d] + [d ** m]
    return adm[H]

# ---------------------------------------------------------------- 4. attainment over F_p
def echelon(rows, p):
    """Row-reduce over F_p; returns the pivot dictionary {column: normalized row}."""
    pivots = {}
    for row in rows:
        row = reduce_row(row, pivots, p)
        for j, x in enumerate(row):
            if x:
                inv = pow(x, -1, p)
                pivots[j] = [v * inv % p for v in row]
                break
    return pivots

def reduce_row(row, pivots, p):
    row = list(row)
    for j in sorted(pivots):
        if row[j]:
            x = row[j]
            row = [(b - x * y) % p for b, y in zip(row, pivots[j])]
    return row

def ev(pt, mons, p):
    out = []
    for e in mons:
        v = 1
        for c, k in zip(pt, e):
            v = v * pow(c, k, p) % p
        out.append(v)
    return out

def attainment(m, d, p):
    N = comb(m + d, d)
    grid = sorted(product(range(d), repeat=m))      # base-d order, x_1 most significant
    mons = list(tuples(d, m + 1))
    rows = [ev((1,) + pt, mons, p) for pt in grid]
    checked = 0
    for r in range(m, N + 1):
        L = t_of(m, d, N - r)
        piv = echelon(rows[:L], p)
        assert len(piv) == N - r, (m, d, r, L, len(piv))           # h_Z(d) = N - r exactly
        for row in rows[L:]:                                       # no other grid point is a base point
            assert any(reduce_row(row, piv, p)), (m, d, r)
        checked += 1
    return checked

# ---------------------------------------------------------------- main
def main():
    global V42
    if not __debug__:
        raise RuntimeError("run without -O")
    # (4,2) first: it supplies the pieces for rule V
    c42 = candidates(4, 2)
    ok42 = [a for a in c42 if chk(a, 4, 2, True)]
    assert all(bound_holds(a, 4, 2) for a in ok42)
    V42 = set(strip(a) for a in ok42)
    print(f"(4,2): {len(c42)} candidates, {len(ok42)} pass the rules, 0 violate the bound; |V42| = {len(V42)}")
    for (m, d, use_v, mc) in [(3, 3, False, False), (5, 2, True, False), (3, 4, False, True)]:
        cs = candidates(m, d)
        ok = [a for a in cs if chk(a, m, d, True, use_v)]
        viol = [a for a in ok if not bound_holds(a, m, d)]
        left = [a for a in viol if mc_possible(a, m, d)] if mc else viol
        assert not left, left
        extra = f", {len(viol)} violators all excluded as minimal counterexamples" if mc else ""
        print(f"({m},{d}): {len(cs)} candidates, {len(ok)} pass the rules{extra}; certificate holds")
    # 2. soundness on monomial ideals
    for (m, d, use_v) in [(4, 2, False), (3, 3, False), (5, 2, True), (3, 4, False), (2, 5, False)]:
        H = downset_hfs(m, d)
        D = ci_hf(tuple([d] * m))
        bad = [h for h in H if not chk(h, m, d, True, use_v)]
        nb = [h for h in H if not bound_holds(h, m, d)]
        assert not bad and not nb, (m, d, bad[:3], nb[:3])
        print(f"({m},{d}): all {len(H)} monomial Hilbert functions pass the rules and obey the bound")
    # 3. H' versus digits
    for (m, d) in [(4, 2), (5, 2), (3, 3), (3, 4)]:
        N = comb(m + d, d)
        for r in range(m, N + 1):
            assert hls(m, d, r) == t_of(m, d, N - r), (m, d, r)
            for L in range(d ** m + 1):
                if c_of(L, m, d) <= N - r:
                    assert L <= hls(m, d, r)
        print(f"({m},{d}): H'_(r-m+1) = t_(N-r) for all {N - m + 1} values of r")
    # 4. attainment
    for (m, d, p) in [(4, 2, 3), (5, 2, 3), (3, 3, 5), (3, 4, 5)]:
        n = attainment(m, d, p)
        print(f"({m},{d}) over F_{p}: {n} grid configurations are exact base loci with the extremal count")
    # 5. what remains open
    for (m, d) in [(6, 2), (3, 5), (4, 3)]:
        cs = candidates(m, d)
        ok = [a for a in cs if chk(a, m, d, True, use_v=(d == 2))]   # V acts only where 2 <= m <= 5
        viol = [a for a in ok if not bound_holds(a, m, d)]
        left = [strip(a) for a in viol if mc_possible(a, m, d)]
        assert all(a[1] == m for a in left)
        print(f"({m},{d}): {len(left)} Hilbert functions, all with a_1 = {m}, not excluded by these rules (open), e.g. {left[:3]}")
    print("All checks passed.")

if __name__ == "__main__":
    main()
