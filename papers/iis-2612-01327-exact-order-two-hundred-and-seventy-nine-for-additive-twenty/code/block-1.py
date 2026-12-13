A, B, C = {9,11}, {9,18}, {11,22}
P = [{29,31} | D for D in [set(), {9}, {11}]]
rows = [(10,16,P), (17,17,[{9},{11},C]), (18,18,[B,{18}]),
        (19,19,[A,B,C,{18}]), (20,26,[A,B,C]), (27,27,[{2,11},B,A])]
V = [frozenset(m+x for x in D | {0,20} if m+x <= 42)
     for a,b,choices in rows for m in range(a,b+1) for D in choices]
assert len(set(V)) == len(V) == 54
assert {i-k for T in V for i in T for k in T if i>k} == {2,9,11,18,20,22,29,31}
assert not any({18,40} <= U for U in V)

def transitions(lo, hi):
    return [(T,U) for T in V for U in V
            if all(i+1 in U for i in T if lo <= i <= hi)]

F = transitions(1,41)
L = transitions(29,37)
assert len(F) == 98 and len(L) == 336
assert sorted(sorted(U) for T,U in F if T=={26,37}) == [
    [18,27,36,38], [27,29,38], [27,36,38]]
assert ({26,37}, {20,29,38,40}) in L
for j,n,k,r in [(40,7,12,21), (41,11,13,12), (42,11,20,16)]:
    assert sum(j in U for U in V) == n
    assert sum(j in U for T,U in F) == k
    assert all((j in U) == (j-1 in T) for T,U in F)
    assert sum((j in U) != (j-1 in T) for T,U in L) == r

for a,ones in enumerate([47,45,43,43,39,35], 29):
    W = [sorted(i for i in T if a <= i <= a+8) for T in V]
    assert sum(len(w)==1 for w in W) == ones
    assert all(len(w)==1 or (len(w)==2 and w[1]-w[0]==2) for w in W)
for T in V:
    colors = {i%2 for t,U in L if t==T for i in U if 30 <= i <= 38}
    assert len(colors) <= 1
print("All local checks passed.")
