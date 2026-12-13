G = set(range(299))
L = [{0}]
for i in range(1,299):
    L.append({(x+b)%299 for x in L[-1] for b in (134,135)})
    assert len(L[i]) == i+1
assert G.difference(*L[1:28]) == {174,184}
assert {174,184} <= L[28] and L[298] == G
assert 0 in L[20] and L[9] == set(range(10,20)) == {29-z for z in L[9]}
T = [{i for i in range(1,44) if y in L[i]} for y in range(299)]
W = set(range(10,38))
assert {y for y in G if T[y] & W == {18}} == {29}
assert T[29] == {18,38}
assert T[163] == {19,30,39} and T[164] == {19,28,39}
assert {19,30,39,41} not in T

def delta(n, X, b, c):
    return [int((y+b)%n in X) - int((y+c)%n in X) for y in range(n)]

X = L[19] & L[30]
assert X == set(range(154,164))
f = delta(299, X, 134, 135)
assert [(y,v) for y,v in enumerate(f) if v] == [(19,-1),(29,1)]
assert delta(2,{0},0,1) == [1,-1]
assert delta(3,{0},0,1) == [1,0,-1]
H = {186+11*r+9*q for r in range(9) for q in range(12) if r*q == 0}
assert all(any(h<=j and (j-h)%20==0 for h in H) for j in range(270,298))
print("All local checks passed.")
