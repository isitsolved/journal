"""Small nonabelian factors in Closures.md. No group database required."""
from itertools import product
from collections import Counter

P = tuple(product(range(3),repeat=3))
I = (0,0,0)
x,y,z = (1,0,0),(0,1,0),(0,0,1)


def check(b,r):
    # Normal form x^i y^j z^k, [x,y]=z^(-b), x^3=z^r.
    def mul(g,h):
        i,j,k = g
        l,m,n = h
        return ((i+l)%3,(j+m)%3,(k+n+b*j*l+r*((i+l)//3))%3)
    def power(g,t):
        out = I
        for _ in range(t):
            out = mul(out,g)
        return out
    assert all(mul(I,g)==mul(g,I)==g and power(g,9)==I for g in P)
    assert all(mul(mul(a,c),d)==mul(a,mul(c,d)) for a,c,d in product(P,repeat=3))
    assert {g for g in P if all(mul(g,h)==mul(h,g) for h in P)}=={I,z,power(z,2)}
    assert mul(x,y)==mul(mul(y,x),power(z,3-b))
    assert power(x,3)==power(z,r)
    counts = Counter(next(i for i in (1,3,9) if power(g,i)==I) for g in P)
    assert counts==({1:1,3:8,9:18} if r else {1:1,3:26})
    print(f'b={b} r={r} orders={dict(counts)}')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    for b,r in product((1,2), range(3)):
        check(b,r)
