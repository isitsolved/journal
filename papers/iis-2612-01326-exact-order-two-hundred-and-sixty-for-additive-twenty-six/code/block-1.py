def patterns(t):
    p = t-9
    Z = {t+9, t+p}
    P = [Z, Z|{9}, Z|{p}]
    A, B, C = {9,p}, {9,18}, {p,2*p}
    R = [A,B,C]
    if t == 19:
        rows = [(10,16,P), (17,17,[{9},{p}]), (18,18,[B,{18}]), (19,26,R)]
    else:
        rows = [(9,13,P), (14,14,P+[C,{2*p}]), (15,15,[{9},{p},C,{18}]),
                (16,16,[B,C,{18}]), (17,17,R+[{18}]), (18,24,R),
                (25,26,[A,B,{2,p}])]
    return [frozenset(m+i for i in D|{0,t} if m+i <= 41)
            for a,b,choices in rows for m in range(a,b+1) for D in choices]

def component(S, edges):
    K = {S}
    while True:
        n = len(K)
        for E in edges:
            if K & E:
                K.update(E)
        if len(K) == n:
            return frozenset(K)

for t,n,k in [(19,49,84), (20,58,114)]:
    V = patterns(t)
    assert len(set(V)) == len(V) == n
    assert all(min(S) <= 26 and not {26,41} <= S for S in V)
    O = {T: {U for U in V if {i+1 for i in T if i < 41} <= U} for T in V}
    arcs = [(T,U) for T in V for U in O[T]]
    assert len(arcs) == k and sum(41 in U for T,U in arcs) == 20
    assert all((40 in T) == (41 in U) for T,U in arcs)
    parts = {component(S,O.values()) for S in V}
    assert len(parts) == 13 and all(not {26,41} <= set().union(*K) for K in parts)
    H = set().union(*(U for U in V if 41 in U))
    assert sum(41 in U for U in V) == 11
    F = sorted(sorted(T) for T in V if 40 not in T and min(T)+1 in H)
    assert len(F) == 4
    print(t, sorted(H), F)
    if t == 20:
        for a,s in [(27,50), (28,46)]:
            W = [sorted(T & set(range(a,a+9))) for T in V]
            assert sum(len(X)==1 for X in W) == s
            assert all(len(X)==1 or (len(X)==2 and X[1]-X[0]==2) for X in W)
        assert all(not {28,29} <= set().union(*K) for K in parts)
