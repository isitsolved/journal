"""Generates Jaffe72/Table.lean's NTable: for every coprime pair 3 <= a < b <= 109 (ordered by b, then a,
as pairsList in Lean), the least N >= 4(ab - a - b) that is not a*x + b*y with gcd(x, y) = 1."""
from math import gcd
def inexpr(N, a, b):
    for y in range(N // b + 1):
        r = N - b * y
        if r % a == 0 and gcd(r // a, y) == 1:
            return False
    return True
Ns = []
for b in range(110):
    for a in range(b):
        if a >= 3 and gcd(a, b) == 1:
            N = 4 * (a * b - a - b)
            while not inexpr(N, a, b):
                N += 1
            Ns.append(N)
print(len(Ns), "entries; first 10:", Ns[:10])
