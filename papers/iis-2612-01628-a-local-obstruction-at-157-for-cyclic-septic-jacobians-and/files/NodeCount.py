"""Independent count on the quotient of the septic three-point curve at 157."""
from collections import Counter

p = 157
q = p*p
# K = F_p[a]/(a^6-5). The two tests force degree divisible by 2 and 3:
# a^3 is a root of an irreducible quadratic and a^2 of an irreducible cubic.
assert pow(5, 78, p) != 1 and pow(5, 52, p) != 1
# Six unsigned 20-bit digits for the six basis coefficients.
# Even after folding the high half by a^6 = 5, digits never overflow.
B = 1 << 20
assert 5*6*(p-1)**2 < B
shifts = range(0, 120, 20)
mask = (1 << 120)-1
offset = p * sum(1 << i for i in shifts)


def reduce_digits(z):
    return sum((((z >> i) & (B-1)) % p) << i for i in shifts)


def mul(x, y):
    z = x*y
    return reduce_digits((z & mask) + 5*(z >> 120))


def sub(x, y):
    return reduce_digits(x+offset-y)


def power(x, n):
    y = 1
    while n:
        if n & 1:
            y = mul(x, y)
        x = mul(x, x)
        n //= 2
    return y


def symbol(n, d):
    # t=n/d. Clear the denominator of t(1-t)^4 by the seventh power d^7.
    assert n and d and n != d
    z = mul(mul(n, power(sub(d, n), 4)), mul(d, d))
    return power(z, (q**3-1)//7)


def main():
    a = B
    b = power(a, q)
    c = power(b, q)
    assert a != b and power(c, q) == a
    # Coordinate x on the rational quotient. Map a,b,c to 0,1,infinity.
    u, v = sub(b, c), sub(b, a)
    counts = Counter([symbol(u, v)])  # x = infinity
    # F_q = F_p + F_p a^3.
    for i in range(p):
        for j in range(p):
            x = i + j*B**3
            counts[symbol(mul(u, sub(x, a)), mul(v, sub(x, c)))] += 1
    assert len(counts) == 7 and all(power(k, 7) == 1 for k in counts)
    assert counts[1] == 3656 and sorted(counts.values()) == [3499]*6 + [3656]
    print("trivial", counts[1], "nontrivial", sorted(v for k,v in counts.items() if k != 1))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main()
