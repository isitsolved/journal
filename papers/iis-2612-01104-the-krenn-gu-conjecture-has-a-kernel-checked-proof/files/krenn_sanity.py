# Emulates the Formal Conjectures definitions pmSumListAux / EqSystemN and checks that the
# known K4 solution (N=4, D=3) satisfies EqSystemN, so the definitions are not vacuous.
import itertools
def pm_sum(W, iota, L):
    if len(L) == 0: return 1
    if len(L) == 1: return 0
    v, vs = L[0], L[1:]
    return sum(W.get((v, u, iota[v], iota[u]), 0) * pm_sum(W, iota, [x for x in vs if x != u]) for u in vs)
N, D = 4, 3
M = [[(0, 1), (2, 3)], [(0, 2), (1, 3)], [(0, 3), (1, 2)]]
W = {(u, v, c, c): 1 for c in range(D) for (u, v) in M[c]}
ok = all(pm_sum(W, iota, list(range(N))) == (1 if len(set(iota)) == 1 else 0)
         for iota in itertools.product(range(D), repeat=N))
print("K4, D=3 solution satisfies EqSystemN:", ok)
