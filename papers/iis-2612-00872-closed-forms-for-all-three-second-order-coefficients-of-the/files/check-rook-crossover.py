"""Reproduce the coefficient and crossover checks for IIS-N-00005 (stdlib)."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as Q
from math import comb, factorial


def stirling_rows(limit):
    rows = [[1]]
    for n in range(1, limit + 1):
        padded = rows[-1] + [0]
        rows.append([0] + [padded[k-1] + k*padded[k] for k in range(1, n+1)])
    return rows


def diagonal(rows, s, j):
    return Q(factorial(s-j) * rows[s][s-j], factorial(s))


def newton_table(rows, j):
    values = [diagonal(rows, s, j) for s in range(j, 2*j+1)]
    coeff = []
    while values:
        coeff.append(values[0])
        values = [b-a for a, b in zip(values, values[1:])]
    return coeff


def evaluate(coeff, s, j):
    return sum(value * comb(s-j, r) for r, value in enumerate(coeff))


def decimal(q):
    return D(q.numerator) / D(q.denominator)


def numerical_crossing(m, tables, mu):
    L = D(m).ln()
    ell = (1 + 1/D(m)).ln()
    eta = D(m+1).ln() / ell
    rows = []
    for a in (0, 1):
        s = m+a
        terms = []
        for j, coeff in enumerate(tables[:s]):
            amplitude = evaluate(coeff, s, j)
            logbase = 2 * (1-D(j)/s).ln()
            weight = decimal(amplitude)**2 * ((eta-2*a)*logbase).exp()
            terms.append((weight, logbase))
        rows.append(terms)

    def residual(d):
        sums = [sum(w*(-d*v).exp() for w, v in terms) for terms in rows]
        return (sums[1]/sums[0]).ln() - 2*d*ell

    d0 = mu*(L+3)
    lo, hi = d0-1, d0+1
    for _ in range(9):
        f, g = residual(lo), residual(hi)
        if g == 0 or g == f:
            break
        lo, hi = hi, hi - g*(hi-lo)/(g-f)
    return (hi-d0)*m


def main():
    getcontext().prec = 160
    rows = stirling_rows(140)
    tables = [newton_table(rows, j) for j in range(65)]
    for j, coeff in enumerate(tables):
        for s in range(2*j+1, min(2*j+8, 141)):
            assert evaluate(coeff, s, j) == diagonal(rows, s, j)
        assert coeff[-1] == Q(1, 2**j)
        if j:
            # Convert the top two Newton terms from binom(s-j,r) to powers of s.
            u = j*coeff[-2]/coeff[-1] - Q(j*(3*j-1), 2)
            assert u == -Q(j*(5*j+1), 6)
    weights = [D(1)/(4**j * factorial(j)**2) for j in range(100)]
    mu = sum(j*w for j, w in enumerate(weights))/sum(weights)
    var = D(1)/4 - mu**2
    kappa = 2*mu*var - D(1)/4
    b = -D(11)/12 - mu**2 + (D(2)/3+12*mu)*var
    c = mu/6 - 3*mu**2 - D(19)/24 + (2+18*mu)*var
    print('kappa, b, c:', *(f'{z:.25f}' for z in (kappa, b, c)))
    for power in (10, 20, 40, 80, 100):
        m = 2**power
        L = D(m).ln()
        predicted = (kappa*L+b)*L+c
        actual = numerical_crossing(m, tables, mu)
        shorter = numerical_crossing(m, tables[:49], mu)
        assert abs(shorter - actual) < D('1e-65')
        error = actual - predicted
        print(f'm=2^{power:3}, m*r - quadratic = {error:.12E}')
        assert abs(error) < (1+L)**3/m


if __name__ == '__main__':
    main()
