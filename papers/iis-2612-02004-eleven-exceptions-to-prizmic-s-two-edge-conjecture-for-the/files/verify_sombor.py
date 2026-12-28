"""An integer-only certificate for the small cases of Prizmic's Conjecture 35.

Run with Python 3.9+ (standard library only). The inequalities charge each
mixed edge a rounded-down lower bound in units of 1/S for sqrt(2)*R^2
times its excess. A true candidate always has total charge at most S.
"""
from fractions import Fraction
from itertools import combinations

S = 10**8


def charge(R, a, b):
    return 2*S*R**2*(a-b)**2 // (4*(a+b)**2 + (a-b)**2)


def parameters(R):
    for s in range(2, R+1, 2):
        for n in range(2*R+s, 3*R+s+1, 4):
            yield n, s
    for a in range(2, R, 2):
        for s in range(2*R+4, 3*R+5, 4):
            yield s+a, -a


def classes(R, D, N, T, prefix=(), spent=0):
    """Append N positive degrees <= D with total T, in descending classes."""
    if N == 0:
        if T == 0:
            yield prefix
        return
    for d in range((T+N-1)//N, D+1):
        if prefix and charge(R, d, prefix[-1][0]) > S:
            continue  # some edge crosses this gap
        c = charge(R, d, d+1 if prefix else d-1)
        for k in range(1, N+1):
            if not N-k <= T-k*d <= (d-1)*(N-k):
                continue
            b = max(k*(d+1-k), 2-(d*k % 2))
            if b*c <= S and spent+b*c <= 2*S:
                yield from classes(R, d-1, N-k, T-k*d,
                                   prefix+((d, k, b),), spent+b*c)


def patterns(R, seq):
    """Enumerate surviving mixed-edge counts, omitting zero entries."""
    incident = {d: 0 for d, _, _ in seq}
    pairs = [(a, b, x*y, charge(R, a, b))
             for (a, x, _), (b, y, _) in combinations(seq, 2)]

    def search(i, left, edges):
        if i == len(pairs):
            if all(b <= incident[d] <= d*k and (d*k-incident[d]) % 2 == 0
                   for d, k, b in seq):
                yield edges
            return
        a, b, limit, c = pairs[i]
        for e in range(min(limit, left//c)+1):
            incident[a] += e
            incident[b] += e
            yield from search(i+1, left-e*c, edges+(((a,b,e),) if e else ()))
            incident[a] -= e
            incident[b] -= e

    yield from search(0, S, ())


def standard(R, n, sig):
    return ((R+1,(n+sig)//2), (R-1,(n-sig)//2)), ((R+1,R-1,2),)


def exceptions(R, n, sig):
    if R == 6 and (n,sig) in {(20,4), (22,6)}:
        yield ((7,n-11),(6,6),(5,5)), ((7,6,1),(6,5,5))
    if R == 6 and (n,sig) in {(22,-2), (24,-4)}:
        yield ((7,7),(6,6),(5,n-13)), ((7,6,7),(6,5,1))
        yield ((7,9),(6,n//2-4),(5,1),(4,n//2-6)), ((7,6,1),(6,5,3),(5,4,2))
    if R == 8 and (n,sig) in {(26,2),(28,4),(30,6),(32,8),(30,-2),(32,-4),(34,-6)}:
        yield ((9,(n-8+sig)//2),(8,8),(7,(n-8-sig)//2)), ((9,8,6),(8,7,2))


def witness(R, n, sig, seq, pat):
    """Build the standard or exceptional extremizer and verify its claims."""
    E = set()
    groups = {}
    start = 0
    for d,k in seq:
        groups[d] = list(range(start, start+k))
        start += k
    if start != n:
        raise ArithmeticError('sizes')

    def add(u, v):
        key = min(u,v), max(u,v)
        if u == v or key in E:
            raise ArithmeticError('invalid edge')
        E.add(key)

    def block(d, holes):
        vertices = groups[d]
        k = len(vertices)
        for i in range(k):
            for j in range(1,(d+1)//2):
                add(vertices[i],vertices[(i+j)%k])
        for i in range(holes//2,k//2):
            add(vertices[i], vertices[i+k//2])
        return vertices[:holes//2] + vertices[k//2:k//2+holes//2] + vertices[k-k%2:]

    if len(seq)==2:
        for u,v in zip(block(R-1,2), block(R+1,2)):
            add(u,v)
    else:
        mid = groups[R]
        for u,v in combinations(mid, 2):
            add(u,v)
        if R==6 and sig>0:
            leaves = groups[5] + block(7,1)
            for u,v in combinations(groups[5],2):
                add(u,v)
        elif R==6:
            E.remove((mid[0],mid[1]))
            leaves = block(5,1) + groups[7]
            for u,v in combinations(groups[7],2):
                add(u,v)
            mid = mid + mid[:2]
        else:
            leaves = block(7,2) + block(9,6)
        if len(leaves) != len(mid):
            raise ArithmeticError('mixed ends')
        for u,v in zip(leaves,mid):
            add(u,v)

    adj = [set() for _ in range(n)]
    for u,v in E:
        adj[u].add(v)
        adj[v].add(u)
    seen = {0}
    todo = [0]
    while todo:
        for v in adj[todo.pop()] - seen:
            todo.append(v)
            seen.add(v)
    if len(seen)!=n or 2*len(E)!=R*n+sig:
        raise ArithmeticError('connectivity or size')
    if any(len(adj[v]) != d for d,arr in groups.items() for v in arr):
        raise ArithmeticError('degrees')
    actual = {}
    for u,v in E:
        a,b = sorted((len(adj[u]),len(adj[v])),reverse=True)
        if a!=b:
            actual[a,b] = actual.get((a,b),0)+1
    if actual != {(a,b):e for a,b,e in pat}:
        raise ArithmeticError('edge pattern')
    return E


def verify(R):
    count = stage1 = stage2 = final = 0
    for n, sig in parameters(R):
        count += 1
        result = set()
        for seq in classes(R, n-1, n, R*n+sig):
            stage1 += 1
            if sum(b*min(charge(R,d,e) for e,_,_ in seq if e != d)
                   for d,_,b in seq) > 2*S:
                continue
            stage2 += 1
            for pat in patterns(R, seq):
                result.add((tuple((d,k) for d,k,_ in seq), pat))
                final += 1
        expected = {standard(R,n,sig), *exceptions(R,n,sig)}
        if result != expected:
            raise ArithmeticError((R, n, sig, result ^ expected))
        for seq,pat in result:
            if len(seq)<=3:
                witness(R,n,sig,seq,pat)
        if len(result) > 1:
            for seq, pat in result:
                lower = sum(k*charge(R,a,b) for a,b,k in pat)
                upper = sum(Fraction(k*R**2*(a-b)**2, 2*(a+b)**2) for a,b,k in pat)
                if len(seq)==3 and upper >= Fraction(96,100):
                    raise ArithmeticError(('upper', R,n,sig,seq,pat))
                if len(seq)!=3 and 100*lower <= 99*S:
                    raise ArithmeticError(('lower', R,n,sig,seq,pat))
            print("  Exception (n,m) =", (n,(R*n+sig)//2))
    print("R, parameter pairs, initial, nearest, final =", R, count, stage1, stage2, final)


if __name__ == '__main__':
    for R in (6,8):
        verify(R)

