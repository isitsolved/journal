"""Conj 7.3 for 61 <= b < a <= 250 (fast scan, limit 40ab, not proved).  Together with
jaffe73_scan.py (b <= 60) and jaffe73_altb.py (a < b <= 250) this covers all coprime 3 <= a, b <= 250."""
import time
from math import gcd
from jaffe_g import g
t0 = time.time(); best = []
for b in range(61, 251):
    for a in range(b + 1, 251):
        if gcd(a, b) != 1: continue
        c = b + 1
        while gcd(c, a) != 1: c += 1
        best.append((g(a, c, 40) / g(a, b, 40), a, b, c))
best.sort(reverse=True)
print("61<=b<a<=250: pairs %d, time %.0fs" % (len(best), time.time() - t0))
for x in best[:10]: print(x)
