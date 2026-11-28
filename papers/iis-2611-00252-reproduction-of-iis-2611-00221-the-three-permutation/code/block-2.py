# Independent check of the claimed counterexample to Conjecture 5.1 of
# Hassler-Kirgizov (arXiv:2511.02442v3). Own code, standard library only.
import itertools, sys
from fractions import Fraction

def std(w):
    """relative-order pattern of a tuple, as a tuple in 1..len"""
    s = sorted(w)
    return tuple(s.index(x) + 1 for x in w)

def avoiders_dfs(n, forbidden, m):
    """All permutations of 1..n with no consecutive window in `forbidden`,
    built by extending prefixes (a prefix of an avoider is window-clean)."""
    out = []
    def rec(prefix, used):
        if len(prefix) >= m and std(prefix[-m:]) in forbidden:
            return
        if len(prefix) == n:
            out.append(tuple(prefix)); return
        for v in range(1, n + 1):
            if not used[v]:
                used[v] = True; prefix.append(v)
                rec(prefix, used)
                prefix.pop(); used[v] = False
    rec([], [False] * (n + 1))
    return out

def avoiders_brute(n, forbidden, m):
    return [p for p in itertools.permutations(range(1, n + 1))
            if all(std(p[i:i+m]) not in forbidden for i in range(n - m + 1))]

def occ(perm, pat, m):
    return sum(1 for i in range(len(perm) - m + 1) if std(perm[i:i+m]) == pat)

def run(m, nmax, brute_max):
    allpats = set(itertools.permutations(range(1, m + 1)))
    inc = tuple(range(1, m + 1)); dec = inc[::-1]
    p = inc[:m-2] + (m, m - 1)          # increasing with last two swapped
    allowed = {inc, dec, p}
    FA = allpats - allowed               # k = m! - 3 forbidden patterns
    FB = FA | {p}
    q = inc
    print(f"m={m}: p={''.join(map(str,p))} q={''.join(map(str,q))}, |F_A|={len(FA)}")
    for n in range(m, nmax + 1):
        A = avoiders_dfs(n, FA, m); B = avoiders_dfs(n, FB, m)
        if n <= brute_max:
            assert sorted(A) == sorted(avoiders_brute(n, FA, m))
            assert sorted(B) == sorted(avoiders_brute(n, FB, m))
        pA = sum(occ(s, p, m) for s in A)
        qA = sum(occ(s, q, m) for s in A)
        qB = sum(occ(s, q, m) for s in B)
        fpA = Fraction(pA, n * len(A)); fqA = Fraction(qA, n * len(A)); fqB = Fraction(qB, n * len(B))
        # claimed closed forms (paper normalization: total occurrences / (n |class|))
        exp = (Fraction(1, 3*n), Fraction(3*n - 2*(m-1) - 1 , 3*n) if False else None)
        ok = (len(A) == 3 and len(B) == 2 and pA == 1 and qA == 2*(n-m+1) - 1 and qB == n - m + 1)
        print(f"  n={n:2d} |A|={len(A)} |B|={len(B)} occ_A(p)={pA} occ_A(q)={qA} occ_B(q)={qB}"
              f"  pA={fpA} qA={fqA} qB={fqB} {'ok' if ok else 'MISMATCH'}")
        if m == 4 and n <= 6:
            print("     A =", [''.join(map(str, s)) for s in sorted(A)])
            print("     B =", [''.join(map(str, s)) for s in sorted(B)])

if __name__ == "__main__":
    run(4, 14, 9)
    run(5, 12, 9)
    run(6, 11, 9)
