"""Exact coefficient test for the Bessel quotient paper by ZMD Math Lab.

Use python verify_bessel.py for m = 1,...,50, or pass a smaller bound
on the command line. A list holds coefficients in ascending power order.
First compute H_m(m+u,2+v) as a polynomial in v on a grid of integers u.
Then recover every ordinary coefficient in u by exact interpolation.
Python 3 standard library only.
"""
from math import factorial
import sys


def exact_div(x, y):
    q, r = divmod(x, y)
    if r:
        raise ArithmeticError("Nonexact division")
    return q


def mul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i+j] += x*y
    return out


def times_linear(p, c, d=1):
    """Multiply p by (c + d*x)."""
    out = [c*y for y in p] + [0]
    for i, y in enumerate(p):
        out[i+1] += d*y
    return out


def C(j, a):
    """D_j / D_(j-1)."""
    t = j
    for h in range(1, j+1):
        if j % h == 0:
            t *= a+h-1
    return t


def polynomial_at(m, a):
    """Return the coefficients of H_m(a,2+v) in v for fixed a."""
    D, E, rf = [1], [1], [1]
    for b in range(1, m+2):
        rf.append(rf[-1]*(a+b-1))
        D.append(D[-1]*C(b, a))
        E.append(sum((-1)**(i+1)*E[b-i] *
                     exact_div(D[b], D[b-i]*factorial(i)*rf[i])
                     for i in range(1, b+1)))

    def P(b, shift):
        # P_b(a,2+v+shift) = D_b (a+2+v+shift)_b r_(2+v+shift)(b)
        p = [E[b]]
        for i in range(1, b+1):
            p = times_linear(p, a+2+shift+i-1)
            p[0] += (-1)**i*E[b-i]*exact_div(D[b], D[b-i]*factorial(i))
        return p

    p = P(m, 0)
    left = mul(p, p)
    right = mul(P(m-1, 1), P(m+1, -1))
    for c, d in [(2*a+1, 2), (2*a+1, 1), (2*m+2, 1)]:
        left = times_linear(left, c, d)
    for c, d in [(2*a+3, 2), (2*a, 1), (2*m+3, 1)]:
        right = times_linear(right, c, d)
    if len(left) != len(right) or len(left) != 2*m+4:
        raise ArithmeticError("Incorrect degree bound")
    c, d = C(m+1, a), C(m, a)
    return [c*x-d*y for x, y in zip(left, right)]


def interpolate(column):
    """Newton forward differences followed by a change to the power basis."""
    coef = []
    for j in range(len(column)):
        coef.append(exact_div(column[0], factorial(j)))
        column = [a-b for a,b in zip(column[1:], column)]
        if not any(column):
            break
    out = [coef[-1]]
    for i in range(len(coef)-2, -1, -1):
        out = times_linear(out, -i)
        out[0] += coef[i]
    return out


def verify(m):
    degree_D = sum(m//j for j in range(1, m+1))
    bound = 2*degree_D + 3*m + 4
    grid = [polynomial_at(m, m+u) for u in range(bound+1)]
    if any(len(row) != 2*m+4 for row in grid):
        raise ArithmeticError("Incorrect grid width")
    coeff = [interpolate(list(col)) for col in zip(*grid)]
    count = 0
    for j, col in enumerate(coeff):
        for i, x in enumerate(col):
            if x < 0:
                raise ValueError(f"Negative coefficient at m={m}, u^{i} v^{j}, value={x}")
            count += (x > 0)
    if coeff[0][0] <= 0:
        raise ValueError("Constant term is not positive")
    print(f"m={m:2d}  deg_u<={bound:3d}  positive={count:6d}  negative=0", flush=True)
    return count


if __name__ == "__main__":
    stop = int(sys.argv[1]) if len(sys.argv) > 1 else 50
    if stop < 1:
        raise ValueError("The upper bound must be positive")
    total = sum(verify(m) for m in range(1, stop+1))
    print(f"PASS m=1..{stop}, positive={total}, negative=0")
