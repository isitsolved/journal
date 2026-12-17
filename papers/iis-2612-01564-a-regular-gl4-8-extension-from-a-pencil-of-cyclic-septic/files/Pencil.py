"""Independent finite checks for the septic pencil. Run with python Pencil.py."""
from collections import Counter
from itertools import product
from math import lcm

if not __debug__:
    raise RuntimeError("Run without -O: verification needs assertions.")

X0 = (0, 0, 0, 0, 1, -1, 0)  # z^4 - z^5
X1 = (0, 0, 0, 1, 0, 1, 0)   # z^3 + z^5
ONE = (1, 0, 0, 0, 0, 0, 0)


def sigma(v, i):
    return tuple(v[j * pow(i, -1, 7) % 7] for j in range(7))


def reduce7(v, p):
    # Quotient by Phi_7. Keep a zero final coordinate. p=0 means integers.
    return tuple((a - v[6]) % p if p else a - v[6] for a in v)


def mul7(v, w, p):
    c = [sum(v[j] * w[i-j] for j in range(7)) for i in range(7)]
    return reduce7(c, p)


def power(v, n, p):
    out = ONE
    while n:
        if n & 1:
            out = mul7(out, v, p)
        v = mul7(v, v, p)
        n //= 2
    return out


def mul(a, b):
    # F_8 with u encoded by 2, u^3=u+1.
    result = 0
    while b:
        if b & 1:
            result ^= a
        b >>= 1
        a <<= 1
        if a & 8:
            a ^= 11
    return result


def coefficients(t, p):
    assert [i for i in range(1, 7) if p**i % 7 == 1] == [6]
    x = tuple((1-t)*a + t*b for a, b in zip(X0, X1))
    branch = [reduce7(sigma(x, i), p) for i in range(1, 7)]
    assert len(set(branch)) == 6 and power(branch[0], p, p) == branch[p-1]
    z = [reduce7(ONE[-i:] + ONE[:-i], p) for i in range(7)]
    u = [1]
    for _ in range(6):
        u.append(mul(u[-1], 2))
    assert len(set(u)) == 7 and mul(u[-1], 2) == 1
    pos, neg = [1], [1]
    for d in range(1, 5):
        a, b = pos[-1], neg[-1]  # split infinity contributes 1/(1-Z)
        for coeff in product(range(p), repeat=d):
            rad = ONE
            for i, xi in enumerate(branch, 1):
                gx = ONE
                for c in coeff:
                    h = mul7(gx, xi, p)
                    gx = ((h[0]+c) % p,) + h[1:]
                rad = mul7(rad, power(gx, pow(i, -1, 7), p), p)
                if i == 1:
                    local = power(gx, (p**6-1)//7, p)
            # The six factors give the sixth power of the local symbol.
            e = z.index(local)
            assert power(rad, (p**6-1)//7, p) == z[6*e % 7]
            a ^= u[e]
            b ^= u[-e]
        pos.append(a)
        neg.append(b)
    assert pos == [mul(pos[-1], c) for c in reversed(neg)]
    return pos


def check(t, p, expected, roots, order, cycles):
    f = coefficients(t, p)
    assert f == expected
    zeros = []
    for x in range(8):
        s = 0
        for a in f:
            s = mul(x, s) ^ a
        if s == 0:
            zeros.append(x)
    assert zeros == roots

    def step(v):  # multiplication by X modulo f, descending basis
        return tuple(a ^ mul(v[0], b) for a, b in zip(v[1:] + (0,), f[1:]))

    unit = v = (0, 0, 0, 1)
    for k in range(1, order+1):
        v = step(v)
        if not any(v[:3]):
            break
    assert k == order and v == unit  # cyclic vector, odd order => squarefree

    def point(v):
        a = next(j for j in v if j)
        b = next(j for j in range(1, 8) if mul(a, j) == 1)
        return tuple(mul(c, b) for c in v)

    unseen = {point(v) for v in product(range(8), repeat=4) if any(v)}
    assert len(unseen) == 585
    counts = Counter()
    while unseen:
        start = v = next(iter(unseen))
        length = 0
        while v in unseen:
            unseen.remove(v)
            v = point(step(v))
            length += 1
        assert v == start
        counts[length] += 1
    assert counts == cycles and lcm(*counts) == order
    print(f"t={t} p={p} P={f} roots={zeros} order={order} cycles={cycles}")


if __name__ == "__main__":
    assert mul7(tuple(a+b for a, b in zip(ONE, X1)), sigma(X1, 4), 0) == (-1,) + (0,)*6
    check(0, 3, [1, 3, 2, 4, 1], [], 585, {585: 1})
    check(0, 5, [1, 1, 2, 0, 7], [6], 511, {1: 1, 73: 1, 511: 1})
    check(1, 3, [1, 0, 2, 7, 4], [1, 3, 4, 6], 7, {1: 4, 7: 83})
