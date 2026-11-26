"""Check the rational jet of the strict comparison between y²=x³+1 and y²=x³+4."""

from fractions import Fraction
from math import isqrt


def jet(limit):
    # Write h(t)=t*g(t^6). The differential equation is
    # (1+s)(g+6s*g')^2 = 1+4s*g^6, with g(0)=1.
    powers = [[Fraction(1)] for _ in range(7)]
    derivative = [Fraction(1)]
    for k in range(1, (limit - 1) // 6 + 1):
        cross = sum(derivative[i] * derivative[k-i] for i in range(1, k))
        previous = sum(derivative[i] * derivative[k-1-i] for i in range(k))
        coeff = (4 * powers[6][k-1] - cross - previous) / (2 * (6*k + 1))
        powers[1].append(coeff)
        derivative.append((6*k + 1) * coeff)
        for exponent in range(2, 7):
            powers[exponent].append(sum(
                powers[1][i] * powers[exponent-1][k-i] for i in range(k+1)
            ))
    return dict(zip(range(1, limit + 1, 6), powers[1]))


def primes(limit):
    flags = bytearray([1]) * (limit + 1)
    for q in range(2, isqrt(limit) + 1):
        if flags[q]:
            flags[q*q::q] = bytes((limit-q*q)//q + 1)
    return [q for q in range(5, limit + 1) if flags[q]]


def remove_factor(n, q):
    count = 0
    while n % q == 0:
        n //= q
        count += 1
    return n, count


def check(limit):
    coefficients = jet(limit)
    qs = primes(limit)
    first = {}
    for n, coefficient in coefficients.items():
        denominator, _ = remove_factor(coefficient.denominator, 2)
        denominator, _ = remove_factor(denominator, 3)
        for q in qs:
            if denominator == 1:
                break
            denominator, exponent = remove_factor(denominator, q)
            if exponent:
                first.setdefault(q, n)
        assert denominator == 1, (n, denominator)
    bad = [q for q in qs if all(pow(x, 3, q) != 2 for x in range(q))]
    assert first == {q: q for q in bad}, first
    checked = []
    for q in bad:
        n = q*q
        while n <= limit:
            _, exponent = remove_factor(coefficients[n].denominator, q)
            assert exponent == (n-1)//(q-1), (q, n, exponent)
            checked.append((q, n, exponent))
            n *= q
    print(f'Degrees through {limit}: first denominators match all {len(bad)} rootless primes.')
    print(f'h_7 = {coefficients[7]}; (prime, prime power, denominator exponent): {checked}')


if __name__ == '__main__':
    check(500)
