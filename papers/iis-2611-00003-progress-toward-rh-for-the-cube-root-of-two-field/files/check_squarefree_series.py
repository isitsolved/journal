"""Compare denominator primes from ideal lattices with direct cubic root tests."""

from math import gcd, isqrt, lcm, prod


def lattice_counts(limit):
    counts = [[0] * (limit + 1) for _ in range(3)]
    classes = {(1, 0): 0, (4, 3): 1, (1, 3): 2}
    radius = 2 * isqrt(limit) + 2
    for a in range(-radius, radius + 1):
        for b in range(-radius, radius + 1):
            norm = a*a - a*b + b*b
            label = classes.get((a % 6, b % 6))
            if label is not None and 0 < norm <= limit:
                counts[label][norm] += 1
    assert counts[1] == counts[2]
    return counts


def quotient(counts):
    total = list(map(sum, zip(*counts)))
    assert total[1] == 1
    remainder = [a-b for a, b in zip(counts[0], counts[1])]
    limit = len(total) - 1
    for n in range(1, limit + 1):
        coefficient = remainder[n]
        if coefficient:
            for d in range(2, limit // n + 1):
                remainder[n*d] -= coefficient * total[d]
    return remainder


def check(limit):
    coefficients = quotient(lattice_counts(limit))
    squarefree = [True] * (limit + 1)
    prime = bytearray([1]) * (limit + 1)
    for q in range(2, isqrt(limit) + 1):
        if prime[q]:
            prime[q*q::q] = bytes((limit-q*q)//q + 1)
            for n in range(q*q, limit+1, q*q):
                squarefree[n] = False
    bad = [q for q in range(5, limit+1)
           if prime[q] and all(pow(x, 3, q) != 2 for x in range(q))]
    expected = [0] * (limit + 1)
    expected[1] = 1
    for q in bad:
        for n in range(limit // q, 0, -1):
            expected[q*n] += -3 * expected[n]
    squarefree_coefficients = [b if squarefree[n] else 0
                               for n, b in enumerate(coefficients)]
    assert squarefree_coefficients == expected
    first = set(bad)
    ordinary_denominator = radical = 1
    for n in range(1, limit + 1):
        term = squarefree_coefficients[n]
        ordinary_denominator = lcm(ordinary_denominator, n // gcd(n, term))
        if n in first:
            radical *= n
        assert ordinary_denominator == radical, n
    # Removing 7 for the analytic comparison preserves the same factors at other primes.
    signed = [a if n % 7 else 0 for n, a in enumerate(squarefree_coefficients)]
    convolution = [0] * (limit + 1)
    for i in range(1, limit + 1):
        if signed[i]:
            for j in range(1, limit//i + 1):
                convolution[i*j] += signed[i] * abs(signed[j])
    expected_product = [0] * (limit + 1)
    expected_product[1] = 1
    for q in bad:
        if q != 7 and q*q <= limit:
            for n in range(limit//(q*q), 0, -1):
                expected_product[q*q*n] += -9 * expected_product[n]
    assert convolution == expected_product
    assert ordinary_denominator == prod(bad)
    print(f'Checked all {limit} truncations; {len(bad)} denominator primes. '
          f'The signed-times-unsigned Euler product agrees through {limit}.')


if __name__ == '__main__':
    check(10_000)
