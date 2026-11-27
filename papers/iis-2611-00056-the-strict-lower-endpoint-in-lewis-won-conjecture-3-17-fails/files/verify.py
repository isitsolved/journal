from functools import cache
from math import factorial


@cache
def stirling(m, k):
    if k == 0 or m == 0:
        return int(m == k == 0)
    return stirling(m - 1, k - 1) + k * stirling(m - 1, k)


def value(n, m):
    return sum((stirling(m, k) * k ** (n - 2 * m) * factorial(k)) ** 2
               for k in range(1, m + 1))


n = 3
x = 1
# Exponentiating (n-2x) log(1+1/x) = log(x+1) and clearing denominators.
e = n - 2 * x
assert e >= 0 and (x + 1) ** e == (x + 1) * x ** e
values = {m: value(n, m) for m in range(n // 2 + 1)}
assert values == {0: 0, 1: 1}
assert not any(x < m < x + 2 and v == max(values.values()) for m, v in values.items())
print('n=3; endpoint=1; feasible values:', values, '; no maximizer in (1,3)')
