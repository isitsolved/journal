"""Finite checks for the two-node degeneration. Python 3, no dependencies."""
from itertools import permutations
from collections import Counter
from math import gcd

if not __debug__:
    raise RuntimeError("Enable assertions")
# The seven points are the nonzero binary vectors written as integers.
R = range(1,8)
G = [p for p in permutations(R) if all(p[(i^j)-1] == (p[i-1]^p[j-1])
     for i in R for j in R if i<j)]
E = range(len(G))
idx = {p:i for i,p in enumerate(G)}
mul = [[idx[tuple(p[j-1] for j in q)] for q in G] for p in G]
inv = [r.index(0) for r in mul]
con = [[mul[mul[g][x]][inv[g]] for x in E] for g in E]
C = [{g for g in E if con[g][x]==x} for x in E]
def cyclic(x):
    L = [0]
    while mul[L[-1]][x]:
        L.append(mul[L[-1]][x])
    return L
cyc = list(map(cyclic,E))
o = list(map(len,cyc))
T = [x for x in E if o[x]==2]
assert len(T)==21 and len(G)==168 and all(len(C[x])==8 for x in T)
def size(*gens):
    L = [0]
    S = {0}
    for x in L:
        for h in gens:
            y = mul[x][h]
            if y not in S:
                L.append(y)
                S.add(y)
    return len(S)

def jumps(x,length):
    return {j for j in cyc[x] if o[j]*gcd(o[x],length)==o[x]}
# t fixed. No quotient by other conjugations or by edge twists.
t = T[0]
rows = Counter()
for a in E:
    d = mul[inv[a]][t]
    roots = {mul[r][r] for r in C[a]&C[d]}
    choices = [(z,mul[z][j]) for z in roots for j in jumps(d,3)]
    A = jumps(a,7)
    for b in E:
        w = con[b][inv[a]]
        for z,y in choices:
            if y not in C[w] or mul[inv[z]][con[inv[b]][y]] not in A:
                continue
            for u in T:
                v = mul[mul[u][inv[w]]][d]
                if o[v]!=2 or y not in C[u] or size(a,b,d,u)!=168:
                    continue
                rows[o[d],o[a],size(a,d),size(d,w,u),o[z],o[y]] += 1
print("node orders, vertex sizes, vertical orders:",dict(rows))
assert rows=={(3,7,168,168,1,1):882*8}

# For each fixed order-seven generator, count labelled triangles.
for a in E:
    if o[a]!=7:
        continue
    D = [d for d in E if o[d]==3 and o[mul[a][d]]==2]
    assert len(D)==7 and all(size(a,d)==168 and len(C[d])==3 for d in D)
    assert len(C[a])==7 and con[a][a]==a
    assert {con[g][D[0]] for g in C[a]}==set(D)
    assert cyc[a][2] in {con[g][a] for g in E}
    assert inv[a] not in {con[g][a] for g in E}
    for s in T:
        assert size(*(con[g][s] for g in cyc[a]))==168
assert o.count(7)==48
print("two oriented triangles, normal generation OK")
print("PASS")
