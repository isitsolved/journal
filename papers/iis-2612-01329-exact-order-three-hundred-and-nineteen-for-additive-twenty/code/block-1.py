L = set(range(1,30))
B,c = {0},319
for k in range(7):
    C = {i:{j for j in L if i-j in B} for i in L}
    cost = {i:i+sum(L-C[i]) for i in L}
    if k == 6: break
    assert min(cost.values()) > c
    if k == 5: assert (c,cost[29],min(cost.values())) == (304,305,305)
    i = min(L,key=lambda x:(-len(C[x]),x))
    j = min(L-C[i])
    assert (i,j) == (k+1,k+2)
    c -= i
    B |= {x+j-i for x in B}
assert B == set(range(7)) and c == 298
assert min(i for i in L if cost[i]<=c) == 27 and cost[27] == 294
assert C[27] == set(range(21,28))
q = (27,29,19)
for y in [(29,19,29),(29,19,26)]:
    assert q[1:] == y[:2] and not C[27].intersection(y[:2])
    if y[-1] == y[0]: assert sum(q[1:]) == sum(y[1:]) == 48
    else: assert y[-1] in C[27] and sum(q)+1 == sum(y)+2 == 76
assert 764136+581332-99271 == 1246197
assert 43514037+584085-114245 == 43983877
assert 29*42531368 == 1080024455+153385217 == 1233409672

def check(data,a,R,j,n,m,e):
    V = {frozenset(int(s[i:i+2]) for i in range(0,len(s),2))
         for s in data.split()}
    I = {min(T)+1 for T in V}
    assert len(V)==n and I==set(range(a,31))
    def component(p):
        K = {p}
        while True:
            W = K.union(*(U&I for U in V if U&K))
            if W==K: return K
            K = W
    assert component(30)==I-R and component(min(R))==R
    M = {U for U in V if U&R}
    assert len(M)==m and all(29 not in U for U in M)
    assert all(j not in U for U in V-M)
    out = {T:[U for U in V if {i+1 for i in T if i<44}<=U] for T in V}
    assert sum(map(len,out.values()))==e
    assert all((U in M)==(min(T)+1 in R) for T in V for U in out[T])
    if a==11: assert len(out[frozenset({26,35})])==4

check("""
1121324243 1122324243 11324243 1222334344 1223334344 12334344 13233444 13243444
133444 142435 142535 1435 152536 152636 1536 162637 162737 1637 172738 172838
1738 182839 182939 1839 192940 193040 20304041 204041 21313242 21314142 21324243
22323343 22324243 22334344 23333444 23334344 233444 243435 243444 2435 2535
253536 2536 2636 263637 2637 2737 273738 2738 2838 283839 2839 2939 293940 2940
""",12,{21},31,55,4,98)
check("""
10193241 10233241 103241 11203342 11243342 113342 12213443 122534 12253443
123443 13223544 132635 13263544 133544 142336 142736 1436 152437 152837 1537
162538 162938 1638 172639 173039 173539 18273640 183640 19283241 19283741 193241
193741 20293342 20293842 203342 203842 21303443 21303943 213443 213943 22313544
22314044 223544 233236 233241 2336 243337 243342 2437 2534 253438 253443 2538
2635 263539 263544 2639 2736 273640 2837 283741 293342 2938 293842
""",11,{14,18,23,27},36,64,11,121)
print("Local checks passed.")
