"""Exact check of the interval theorem for quotients of the Boolean lattice by an involution.

For an involution pi of [n], P = B_n / <pi> (orbits; O <= O' iff X ⊆ X' for some X in O, X' in O').
For every open interval (a, b) of P of rank length r >= 2 the script computes the reduced integral homology of
its order complex exactly (integer boundary matrices, cancellation of unit pivots, Smith normal form of the rest)
and compares it with Theorem 3 of the note:

  * a, b both pi-fixed, S = B minus A, pi on S with s two-cycles and f fixed points:
      homotopy type Sigma^(s+f-1) RP^(s-1)   (a sphere S^(r-2) if s = 0);
  * otherwise: a wedge of N spheres S^(r-2), N = #{B in b : A ⊆ B} for A in a if a moves,
      N = #{A in a : A ⊆ B} for B in b if only b moves.

For pi = w0 it also checks the whole complex against Conjecture 3.5 of Hallam-Machacek, as printed.
Python 3 standard library only.

  python3 verify.py              # w0 for n = 2..7, and every involution type for n <= 6 (seconds)
  python3 verify.py --w0 8 9     # w0 only, given n (n = 9 takes about two minutes)
"""
import argparse
import sys
from collections import defaultdict


# ---------- exact integral homology of a finite simplicial complex given by its simplices ----------

def reduced_integral_homology(simplices_by_dim):
    """{degree: (rank, [torsion orders])}, nonzero groups only."""
    if not simplices_by_dim:
        return {-1: (1, [])}
    top = max(simplices_by_dim)
    index = {d: {c: i for i, c in enumerate(cs)} for d, cs in simplices_by_dim.items()}
    cols, rows = {}, {}
    for d in range(1, top + 1):
        cols[d] = {j: {index[d - 1][c[:i] + c[i + 1:]]: (-1) ** i for i in range(len(c))}
                   for j, c in enumerate(simplices_by_dim[d])}
        rows[d] = defaultdict(dict)
        for j, col in cols[d].items():
            for i, v in col.items():
                rows[d][i][j] = v
    alive = {d: set(range(len(simplices_by_dim[d]))) for d in range(top + 1)}

    for d in range(top, 0, -1):  # cancel pairs joined by a +-1 entry; homology is unchanged
        for j in list(cols[d]):
            col = cols[d].get(j)
            piv = next((i for i, v in col.items() if v in (1, -1)), None) if col else None
            if piv is None:
                continue
            a, pivcol = col[piv], dict(col)
            for jj, b in list(rows[d][piv].items()):
                if jj == j:
                    continue
                target = cols[d][jj]
                for i, v in pivcol.items():
                    nv = target.get(i, 0) - b * a * v
                    if nv:
                        target[i] = nv
                        rows[d][i][jj] = nv
                    else:
                        target.pop(i, None)
                        rows[d][i].pop(jj, None)
            for i in cols[d].pop(j):
                rows[d][i].pop(j, None)
            if d + 1 in rows:
                for jj in rows[d + 1].pop(j, {}):
                    cols[d + 1][jj].pop(j, None)
            for jj in rows[d].pop(piv, {}):
                cols[d][jj].pop(piv, None)
            if d - 1 >= 1:
                for ii in cols[d - 1].pop(piv, {}):
                    rows[d - 1][ii].pop(piv, None)
            alive[d].discard(j)
            alive[d - 1].discard(piv)

    diag = {d: smith_diagonal(cols[d], sorted(alive[d - 1]), sorted(alive[d])) for d in range(1, top + 1)}
    out = {}
    for d in range(top + 1):
        free = len(alive[d]) - len(diag.get(d, [])) - len(diag.get(d + 1, [])) - (d == 0)
        tors = sorted(x for x in diag.get(d + 1, []) if x > 1)
        if free or tors:
            out[d] = (free, tors)
    return out


def smith_diagonal(matrix_cols, row_ids, col_ids):
    if not row_ids or not col_ids:
        return []
    ri = {r: k for k, r in enumerate(row_ids)}
    M = [[0] * len(col_ids) for _ in row_ids]
    for c, j in enumerate(col_ids):
        for i, v in matrix_cols[j].items():
            M[ri[i]][c] = v
    diag = []
    while M and M[0]:
        nz = [(abs(v), r, c) for r, row in enumerate(M) for c, v in enumerate(row) if v]
        if not nz:
            break
        _, r, c = min(nz)
        M[0], M[r] = M[r], M[0]
        for row in M:
            row[0], row[c] = row[c], row[0]
        p, clean = M[0][0], True
        for r in range(1, len(M)):
            q = M[r][0] // p
            if q:
                M[r] = [x - q * y for x, y in zip(M[r], M[0])]
            clean &= M[r][0] == 0
        for c in range(1, len(M[0])):
            q = M[0][c] // p
            if q:
                for row in M:
                    row[c] -= q * row[0]
            clean &= M[0][c] == 0
        if not clean:
            continue
        bad = next(((r, c) for r in range(1, len(M)) for c in range(1, len(M[0])) if M[r][c] % p), None)
        if bad:
            M[0] = [x + y for x, y in zip(M[0], M[bad[0]])]
            continue
        diag.append(abs(p))
        M = [row[1:] for row in M[1:]]
    return diag


# ---------- the quotient poset and the predictions ----------

def quotient_poset(n, pi):
    act = lambda s: sum(1 << pi[i] for i in range(n) if s >> i & 1)
    orbits = sorted({frozenset((s, act(s))) for s in range(1 << n)}, key=lambda o: (bin(min(o)).count("1"), min(o)))
    rank = [bin(min(o)).count("1") for o in orbits]
    above = [{j for j, p in enumerate(orbits) if rank[j] > rank[i] and any(x & y == x for x in o for y in p)}
             for i, o in enumerate(orbits)]
    return orbits, rank, above


def interval_homology(lo, hi, above):
    elems = {v for v in above[lo] if hi in above[v]}
    up = {v: sorted(above[v] & elems) for v in elems}
    by_dim = defaultdict(list)

    def extend(chain):
        by_dim[len(chain) - 1].append(tuple(chain))
        for u in up[chain[-1]]:
            extend(chain + [u])

    for v in sorted(elems):
        extend([v])
    return reduced_integral_homology(dict(by_dim))


def suspended_projective_space(shift, dim):
    """Reduced integral homology of Sigma^shift RP^dim (dim >= 0)."""
    out = {}
    for j in range(1, dim + 1, 2):
        out[j + shift] = (1, []) if j == dim else (0, [2])
    return out


def predicted(n, pi, a, b, ra, rb):
    r = rb - ra
    if len(a) == 1 and len(b) == 1:
        S = min(b) & ~min(a)
        s = sum(1 for i in range(n) if S >> i & 1 and pi[i] > i)
        f = sum(1 for i in range(n) if S >> i & 1 and pi[i] == i)
        return {r - 2: (1, [])} if s == 0 else suspended_projective_space(s + f - 1, s - 1)
    if len(a) == 2:
        A = min(a)
        count = sum(1 for B in b if A & B == A)
    else:
        B = min(b)
        count = sum(1 for A in a if A & B == A)
    return {r - 2: (count, [])}


def conjecture_3_5(n):
    """Hallam-Machacek, Conjecture 3.5, as printed (n >= 6)."""
    c = (n + 1) // 2
    out = {}
    if n % 4 in (0, 1):
        out[n - 2] = (1, [])
    for i in range(c, n - 2):
        if (i - c) % 2 == 0:
            out[i] = (0, [2])
    return out


def check(n, pi, label):
    orbits, rank, above = quotient_poset(n, pi)
    bottom, top = 0, len(orbits) - 1
    count = mismatches = 0
    primes = set()
    cm = {"Q": True, "F_3": True, "F_2": True}
    whole = None
    for lo in range(len(orbits)):
        for hi in sorted(above[lo]):
            r = rank[hi] - rank[lo]
            if r < 2:
                continue
            got = interval_homology(lo, hi, above)
            want = predicted(n, pi, orbits[lo], orbits[hi], rank[lo], rank[hi])
            count += 1
            if got != want:
                mismatches += 1
                print(f"  MISMATCH {sorted(orbits[lo])} < {sorted(orbits[hi])}: got {got}, predicted {want}")
            for deg, (free, tors) in got.items():
                if free and deg < r - 2:
                    cm = dict.fromkeys(cm, False)
                for t in tors:
                    primes.update(p for p in range(2, t + 1) if t % p == 0 and all(p % q for q in range(2, p)))
                    cm["F_2"] &= t % 2 == 1
                    cm["F_3"] &= t % 3 != 0
            if lo == bottom and hi == top:
                whole = got
    print(f"{label} n={n}: {count} intervals of rank length >= 2, {mismatches} mismatches with Theorem 3; "
          f"whole complex {fmt(whole)}; torsion primes {sorted(primes) or 'none'}; "
          f"Cohen-Macaulay over Q {cm['Q']}, F_3 {cm['F_3']}, F_2 {cm['F_2']}")
    ok = mismatches == 0
    if label == "w0" and n >= 6:
        agrees = whole == conjecture_3_5(n)
        print(f"  Conjecture 3.5 as printed, n={n}: {fmt(conjecture_3_5(n))}; agrees with computation: {agrees}")
        ok &= agrees
    return ok


def fmt(groups):
    if not groups:
        return "acyclic"
    parts = []
    for d, (free, tors) in sorted(groups.items()):
        terms = ([f"Z^{free}" if free > 1 else "Z"] if free else []) + [f"Z/{t}" for t in tors]
        parts.append(f"H_{d} = " + " + ".join(terms))
    return ", ".join(parts)


def long_element(n):
    return [n - 1 - i for i in range(n)]


def involution(n, s):
    """(1 2)(3 4)...(2s-1 2s) on [n], 0-based."""
    return [i ^ 1 if i < 2 * s else i for i in range(n)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--w0", type=int, nargs="*", help="only w0, for these n")
    args = ap.parse_args()
    ok = True
    if args.w0:
        for n in args.w0:
            ok &= check(n, long_element(n), "w0")
    else:
        for n in range(2, 8):
            ok &= check(n, long_element(n), "w0")
        for n in range(2, 7):
            for s in range(1, n // 2 + 1):
                ok &= check(n, involution(n, s), f"s={s} transpositions")
    print("all checks passed" if ok else "FAILURES")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
