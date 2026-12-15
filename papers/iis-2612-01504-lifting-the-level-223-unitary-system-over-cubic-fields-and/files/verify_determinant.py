"""Arithmetic checks for Determinant.md and InertBases.md. No third-party packages."""
from collections import Counter
from itertools import product

ONE = 1, 0, 0
X = 0, 1, 0
ZERO = 0, 0, 0


class Cubic:
    """(Z/n)[x] / (x^3 - t*x^2 - (t+3)*x - 1), low coefficient first."""
    def __init__(self, t, n):
        self.t, self.n = t, n

    def mul(self, a, b):
        r = [0]*5
        for i in range(3):
            for j in range(3):
                r[i+j] += a[i]*b[j]
        for k in (4, 3):
            r[k-3] += r[k]
            r[k-2] += (self.t+3)*r[k]
            r[k-1] += self.t*r[k]
        return tuple(v % self.n for v in r[:3])

    def power(self, a, n):
        r = ONE
        while n:
            if n & 1:
                r = self.mul(r,a)
            a = self.mul(a,a)
            n //= 2
        return r

    def conjugate(self):
        # (1+x)*(x^2-(t+1)x-2)=-1.
        t, n = self.t, self.n
        a = (-2 % n, (-1-t) % n, 1)
        assert self.mul((1,1,0),a) == (n-1,0,0)
        return a


def roots(t, p):
    return [i for i in range(p) if (i**3-t*i*i-(t+3)*i-1)%p == 0]


def check_residues():
    for t in (0,1):
        for p in (2,223):
            assert not roots(t,p)
    assert not roots(1,3)
    assert Cubic(1,9).power(X,26) == (4,0,3)
    for t,p,z,l in ((0,19,[10,12,16],[11,1,7]),
                    (1,31,[4,6,22],[1,25,5]),
                    (0,73,[14,25,34],[64,64,64])):
        assert roots(t,p)==z
        assert [pow(i,(p-1)//3,p) for i in z]==l
        assert {(-pow(i+1,-1,p)) % p for i in z} == set(z)
        print(f't={t} p={p} roots={z} cubic_symbols={l}')


def inertia223(t):
    # All local roots, for either choice of the nontrivial cubic character.
    F = Cubic(t,223)
    n = 223**3-1
    assert n%9==0 and n%27!=0
    z = next(v for k in range(223)
             if (v := F.power((k,1,0), n//9)) != ONE and F.power(v,3) != ONE)
    assert F.power(z,9)==ONE
    logs = {F.power(z,j):j for j in range(9)}
    assert len(logs)==9
    xs = [F.power(u,n//9) for u in (X, F.conjugate())]
    assert xs == [(183 if t==0 else 1,0,0)]*2
    print(f't={t} p=223 ninth_symbols={xs}')
    return [[tuple((logs[v]*j)%9 for v in xs) for j in range(9) if (3*j)%9 == a]
            for a in (3,6)]


def inertia3(t):
    # Enumerate local units and their cube classes in the complete quotient
    # modulo 27 (t=0) or 9 (t=1). Deeper units are cubes by the binomial lemma.
    n = 9 if t else 27
    R = Cubic(t,n)
    ring = list(product(range(n),repeat=3))
    if t:
        units = [u for u in ring if any(x%3 for x in u)]
        pi = 3, 0, 0
    else:
        units = [u for u in ring if sum(u)%3]
        pi = n-1,1,0
    cubes = {R.power(u,3) for u in units}
    assert len(units) == 27 * len(cubes)
    # Construct a basis of the quotient without prescribing any global units.
    classes = {u:(0,0,0) for u in cubes}
    for i in range(3):
        v = next(u for u in units if u not in classes)
        old = list(classes.items())
        for j in (1,2):
            w = R.power(v,j)
            for u,coord in old:
                y = R.mul(u,w)
                assert y not in classes
                classes[y] = coord[:i]+(j,)+coord[i+1:]
    assert classes.keys()==set(units)
    filtr = [set(classes.values())]
    for i in range(1, (2 if t else 9)+1):
        v = R.power(pi,i)
        vals = set()
        for u in ring:
            a,b,c = R.mul(u,v)
            vals.add(classes[((a+1)%n,b,c)])
        filtr.append(vals)
    assert filtr[-1]=={ZERO}
    print(f't={t} p=3 units={len(units)} cubic_quotient_filtration={[len(a) for a in filtr]}')
    results = []
    for c in product(range(3),repeat=3):
        def evaluate(s):
            # Additive values in Z/9, with order dividing 3.
            return 3*(sum(a*b for a,b in zip(s,c))%3)
        f = next(i for i,vals in enumerate(filtr) if all(evaluate(v)==0 for v in vals))
        results.append((f,tuple(evaluate(classes[v]) for v in (X,R.conjugate()))))
    return results


def main():
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    check_residues()
    assert [i for i in range(9) if 222*i%9==0]==[0,3,6]
    for t in (0,1):
        chars3 = inertia3(t)
        for k,chars223 in zip((3,6),inertia223(t)):
            assert len(chars3)==27 and len(chars223)==3
            tally = Counter(f for f,x in chars3 for y in chars223
                            if all((a+b)%9==0 for a,b in zip(x,y)))
            assert tally == ({0:3,2:6} if t else {2:3,5:6})
            print(f't={t} p=223 determinant_log={k} p=3 conductor_counts={dict(sorted(tally.items()))}')
    print('All checks passed.')


if __name__ == '__main__':
    main()
