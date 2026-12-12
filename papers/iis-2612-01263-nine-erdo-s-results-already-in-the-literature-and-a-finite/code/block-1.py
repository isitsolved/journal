from math import isqrt
def prime(n):
    return n >= 2 and all(n%d for d in range(2, isqrt(n)+1))
seen = {1}
v, first, sums = 1, 2, set()
while first <= 196:
    w = first
    while w in seen or not prime(v+w):
        w += 1
    sums.add(v+w)
    seen.add(w)
    v = w
    while first in seen:
        first += 1
print(len(seen), first, v, 197 in sums)
assert (len(seen), first, v, 197 in sums) == (202, 203, 196, False)
