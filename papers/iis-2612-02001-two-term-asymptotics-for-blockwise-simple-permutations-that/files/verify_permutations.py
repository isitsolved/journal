"""Reproduce the finite checks for blockwise simple permutations (Python 3).

Only the displayed approximation to exp(2) and the scaled output use
decimal arithmetic. All counting operations use integers.
"""
from decimal import Decimal, localcontext
from itertools import permutations
from math import factorial


def count(limit):
    # F = x + 2 I F + S(F), I = F - I F, and W = x + S(W).
    # The coefficient of x^n in F^n or W^n is 1 for n >= 1.
    f = [0] + [factorial(j) for j in range(1, limit + 1)]
    indecomp = [0] * (limit + 1)
    s = [0] * (limit + 1)
    w = [0] * (limit + 1)
    w[1] = 1
    for n in range(1, limit + 1):
        indecomp[n] = f[n] - sum(indecomp[i] * f[n-i] for i in range(1, n))

    # powers[n][r] stores [x^n] A(x)^r. For r >= 2, the required
    # coefficients of A have indices at most n-1, already known.
    def powers_at(n, a, powers):
        for r in range(2, n + 1):
            powers[n][r] = sum(a[i] * powers[n-i][r-1]
                               for i in range(1, n-r + 2))

    fp = [[0] * (n + 1) for n in range(limit + 1)]
    wp = [[0] * (n + 1) for n in range(limit + 1)]
    for n in range(1, limit + 1):
        powers_at(n, f, fp)
        powers_at(n, w, wp)
        if n >= 4:
            s[n] = 2 * indecomp[n] - f[n] - sum(
                s[r] * fp[n][r] for r in range(4, n))
            w[n] = sum(s[r] * wp[n][r] for r in range(4, n + 1))
        fp[n][1] = f[n]
        wp[n][1] = w[n]
    # As in S(x), s is stored only for lengths at least four.
    return s, w


def brute_force(n):
    """Check simplicity and the direct/skew sum characterization separately."""
    s = w = 0
    for p in permutations(range(n)):
        simple = blockwise = True
        for first in range(n - 1):
            for end in range(first + 2, n + 1):
                b = p[first:end]
                if max(b) - min(b) != len(b) - 1:
                    continue
                if len(b) < n:
                    simple = False
                for split in range(1, len(b)):
                    left, right = b[:split], b[split:]
                    if max(left) < min(right) or min(left) > max(right):
                        blockwise = False
                        break
                if not blockwise and not simple:
                    break
            if not blockwise and not simple:
                break
        s += simple
        w += blockwise
    return s, w


if __name__ == "__main__":
    s, w = count(180)
    for n in range(4, 9):
        brute = brute_force(n)
        if brute != (s[n], w[n]):
            raise ArithmeticError((n, brute, s[n], w[n]))
        print(f"n={n}   s_n={s[n]}   w_n={w[n]}   direct counts agree")
    with localcontext() as ctx:
        ctx.prec = 60
        for n in (40, 80, 180):
            probability = Decimal(w[n] - s[n]) / factorial(n)
            scaled = n * (Decimal(2).exp() * n**2 * probability - 2)
            print(f"n={n:3d}   n*(exp(2)*n^2*R_n-2)={scaled:.8f}")
