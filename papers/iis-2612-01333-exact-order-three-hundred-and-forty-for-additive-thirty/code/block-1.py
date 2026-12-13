n = 341
G = set(range(n))
def layer(k, b=32):
    return {(k*b+j) % n for j in range(k+1)}

def missing(b):
    return G.difference(*(layer(k, b) for k in range(1, 31)))

assert [b for b in range(n) if not missing(b)] == [32, 308]
L = [layer(k) for k in range(341)]
assert G.difference(*L[1:30]) == {287, 298}
assert all(len(L[k]) == k+1 for k in range(341))

def value(i, j):
    return (32*i + 33*j) % n

F = [(i, j) for i in range(22) for j in range(21) if i < 11 or j < 10]
assert len(F) == n and {value(*a) for a in F} == G
assert {(i, j) for i, j in F if i+j >= 30} == {(10, 20), (21, 9)}
assert (value(10, 20), value(21, 9)) == (298, 287)
for i, j in F:
    y = value(i, j)
    r = -y % 11
    t = 21*((y-32*r)//11) % 31
    assert (r+11*(t//21), t%21) == (i, j)
for a, b in [((22, 0), (0, 11)), ((0, 21), (11, 0)), ((11, 10), (0, 0))]:
    assert value(*a) == value(*b) and sum(a) > sum(b)

for d in range(340):
    assert G - L[339-d] == {(276-x) % n for x in L[d]}
assert set.intersection(*L[310:340]) == {319, 330}
assert not set.intersection(*L[309:339])

J = set(range(310, 340))
def add(A, B):
    return {a+b for a in A for b in B if a+b <= 339}

for x in (44, 11):
    B = {k for k in range(1, 340) if x in L[k]}
    A = {0}
    while A:
        A = add(A, B)
        assert not J <= A

assert 0 in L[21] and 5*44 + 10*11 == 330
A = {0}
for x, B in [(44, {12, 22, 44})]*5 + [(11, {11, 21})]*10:
    assert all(x in L[k] for k in B)
    A = add(A, B)
assert J <= {a+21*q for a in A for q in range((339-a)//21+1)}
print("All checks passed.")
