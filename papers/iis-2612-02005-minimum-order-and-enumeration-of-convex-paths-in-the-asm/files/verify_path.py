"""Reproduce the tests in the note on convex paths in the ASM threshold poset.
Only the Python standard library is needed. Run with assertions enabled.
"""
from collections import Counter
from itertools import groupby, product
from math import comb


def run_histogram(word):
    """Returns the number of admissible colourings by their minimum mass."""
    runs = [(1 if sign == '+' else -1, len(list(g))) for sign, g in groupby(word)]
    pairs = [(x, y) for x in (0, 3) for y in (1, 2)]  # (a,d) to (b,c)
    hist = Counter()
    prefix = [(0, 0, 0, 0)]

    def extend(i, prev):
        if i == len(runs):
            ma, mb, mc, md = zip(*prefix)
            hist[max(ma)+max(md)-min(mb)-min(mc)] += 1
            return
        sign, width = runs[i]
        for x, y in pairs:
            if (x, y) == prev:
                continue
            u = list(prefix[-1])
            u[x] += sign*width
            u[y] += sign*width
            if any(all(sign*(p-q) >= 0 for p, q in zip(u, prefix[j]))
                   for j in range(i-2, -1, -2)):
                continue
            prefix.append(tuple(u))
            extend(i+1, (x, y))
            prefix.pop()

    extend(0, None)
    return hist


def kg_bound(word):
    def maxsum(w):
        return max(w[:i].count('-')+w[i:].count('+') for i in range(len(w)+1))
    return 2+min(maxsum(word), maxsum(word.translate(str.maketrans('+-','-+'))))


def threshold_graph(n):
    """Definition 7.1 in the source, without the tetrahedral model."""
    t = [(r, j, k) for r in range(1,n) for j in range(1,r+1)
         for k in range(j+1, j+n-r+1)]
    U = set(t)
    below = {v: {v} for v in t}
    for v in t:
        r, j, k = v
        below[v].update(U.intersection(
            ((r,j,k-1), (r,j+1,k+1), (r-1,j,k), (r+1,j+1,k))))
    for v in t:
        for u in t:
            if v in below[u]:
                below[u].update(below[v])
    above = {v:{u for u in t if v in below[u]} for v in t}
    return t, below, above


def direct(n, max_edges):
    """Enumerate all words at once. Reject mixed comparisons and nonconvex intervals."""
    t, below, above = threshold_graph(n)
    nxt = {u:[] for u in t}
    inter = {}
    for u in t:
        for v in above[u]-{u}:
            d = len(above[u] & below[v])
            inter[u,v] = inter[v,u] = d
            if d == 2:
                nxt[u].append((v,'+'))
                nxt[v].append((u,'-'))
    freq = Counter()
    def visit(path, word, length):
        freq[word] += 1
        if len(word) >= max_edges:
            return
        for v, sign in nxt[path[-1]]:
            if v in path:
                continue
            new_len = length+1 if word.endswith(sign) else 1
            for gap, u in enumerate(reversed(path),1):
                if gap <= new_len:
                    if inter[u,v] != gap+1:
                        break
                elif (u,v) in inter:
                    break
            else:
                visit(path+[v], word+sign, new_len)
    for u in t:
        visit([u], '', 0)
    return freq


def snake(A, B):
    """Two-column strips and one bridge in each intervening column."""
    assert A >= 1 and B >= 1
    s = (2*A+2)//3
    uv = []
    for i in range(s):
        if i:
            uv.append((3*i-1, 2*B if i%2 else -1))
        w = [(3*i + (v-3*i)%2, v) for v in range(2*B)]
        uv.extend(w[::-1] if i%2 else w)
    assert len(uv) == (2*B+1)*s-1
    assert len(set(uv)) == len(uv)
    out = []
    for u,v in uv:
        assert (u-v)%2 == 0
        a, b = u//2, (v+1)//2
        c, d = B+(u%2)-b, A-(u%2)-a
        assert min(a,b,c,d) >= 0 and a+b+c+d == A+B
        # r=a+b+1, j=a+1, k=a+c+2.
        out.append((a+b+1, a+1, a+c+2))
    return out


def check_snake(A,B):
    path = snake(A,B)
    positions = {v:i for i,v in enumerate(path)}
    assert len(positions) == len(path)
    # Generate all downward implications, accounting for every possible chord.
    # The path lies in two adjacent ranks, so these are all strict comparisons.
    seen = set()
    for i,(r,j,k) in enumerate(path):
        assert 1 <= j <= r < A+B+2 and j < k <= j+A+B+2-r
        assert r+k-2*j-1 == B+(i%2)
        for v in ((r,j,k-1),(r,j+1,k+1),(r-1,j,k),(r+1,j+1,k)):
            if v in positions:
                h = positions[v]
                assert i%2 and abs(i-h) == 1
                seen.add(min(i,h))
    assert seen == set(range(len(path)-1))
    return len(path)


def main():
    if not __debug__:
        raise RuntimeError('Please enable assertions.')
    hist = {''.join(w):run_histogram(''.join(w))
            for k in range(9) for w in product('+-', repeat=k)}
    gaps = Counter(kg_bound(w)-2-min(h) for w,h in hist.items() if 1<=len(w)<=6)
    assert gaps == {0:98, 1:26, 2:2}
    print('Source bound minus minimum for 2..7 vertices:', sorted(gaps.items()))
    print('Mass histogram for +--+:', sorted(hist['+--+'].items()))
    print('Mass histogram for +--++-:', sorted(hist['+--++-'].items()))
    for n in range(2,9):
        freq = direct(n,8)
        for w,h in hist.items():
            x = sum(count*comb(n+1-d,3) for d,count in h.items() if d <= n-2)
            assert x == freq[w],(n,w,x,freq[w])
        print('n =',n, 'all',len(hist),'words verified,',sum(freq.values()),'embeddings')
    print('Checking snakes for A,B in 1..40')
    for A,B in product(range(1,41),repeat=2):
        N = check_snake(A,B)
        assert 3*N <= 4*(A+1)*(B+2)-5 <= (A+B+3)**2-5
    print('All checks passed.')


if __name__ == '__main__':
    main()
