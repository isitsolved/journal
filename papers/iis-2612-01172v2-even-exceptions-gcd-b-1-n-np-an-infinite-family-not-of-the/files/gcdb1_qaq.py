"""Kritérium pro n = q^a + q (q liché prvočíslo, a ≥ 2, p ≠ q): delta_q(n) > 0 ⟺ každé i, b(n) < i < q, je soudělné s n.
Porovnání s přímým výpočtem min nu_q(C(n,k)) − nu_q(n) přes CELÉ K(n) (Kummer), ne jen přes kandidáty."""
from math import gcd
from sympy import primerange, factorint, isprime
def lpp(n):
    m = n
    while True:
        f = factorint(m)
        if len(f) == 1: return m, next(iter(f))
        m -= 1
def sq(x, q):
    s = 0
    while x: s += x % q; x //= q
    return s
testu = nesedi = kladnych = 0
for q in primerange(3, 60):
    a = 2
    while q**a + q <= 3 * 10**5:
        n = q**a + q; pe, p = lpp(n); b = n - pe
        if p != q:
            nu_n = factorint(n)[q]
            mn = min((sq(k, q) + sq(n - k, q) - sq(n, q)) // (q - 1) for k in range(b + 1, n - b) if gcd(k, n) == 1)
            d = mn - nu_n
            krit = all(gcd(i, n) > 1 for i in range(b + 1, q))
            testu += 1; kladnych += d > 0
            if (d > 0) != krit: nesedi += 1; print('NESEDI', q, a, n, d, krit)
        a += 1
print('testu', testu, 'delta_q>0', kladnych, 'nesedi', nesedi)
