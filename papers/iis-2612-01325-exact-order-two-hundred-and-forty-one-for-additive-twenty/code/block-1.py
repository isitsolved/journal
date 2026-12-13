H = (0,19,28,29)
rows = [
    (9,14, [H, H+(9,), H+(10,)]),
    (15,15, [(0,9,19), (0,10,19), (0,10,19,20), (0,18,19)]),
    (16,16, [(0,10,19,20), (0,18,19)]),
    (17,24, [(0,9,10,19), (0,9,18,19), (0,10,19,20)]),
    (25,25, [(0,1,10), (0,9), (0,9,10)])]
V = [frozenset(m+d for d in D if m+d <= 40)
     for a,b,choices in rows for m in range(a,b+1) for D in choices]
assert len(V) == len(set(V)) == 51
out = {T: {U for U in V if {i+1 for i in T if i < 40} <= U} for T in V}
assert sum(map(len,out.values())) == 92
assert all((26 in T) == (27 in U) for T in V for U in out[T])
assert all(not {25,27} <= U for U in V)
assert all(U & set(range(10,27)) == {18} for U in V if 18 in U)
def component(x, edges):
    C = {x}
    while True:
        n = len(C)
        for E in edges:
            if C & E:
                C.update(E)
        if len(C) == n:
            return frozenset(C)
parts = {component(U, out.values()) for U in V}
assert len(parts) == 14
assert all(not {25,27} <= set().union(*C) for C in parts)
assert all(len(C) == 1 for C in parts if 27 in set().union(*C))
hits, cuts = 0, []
for a in range(1,40):
    for b in range(a,40):
        if not all(T & set(range(a,b+1)) for T in V):
            continue
        hits += 1
        J = set(range(a+1,b+2))
        need = {i for i in J if i >= 13}
        if not need <= component(b+1, [T & J for T in V]):
            cuts.append((b-a+1,a,b))
assert hits == 274 and sorted(c for c in cuts if c[0] <= 17) == [(17,9,25)]
print("All local checks passed.")
