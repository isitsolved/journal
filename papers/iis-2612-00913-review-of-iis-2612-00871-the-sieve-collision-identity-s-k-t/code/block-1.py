# Independent check of iis:2612.00871 (Math.SE 886041). Own code, not the author's.
import numpy as np, math, sys
def S(k, L):
    beta = np.zeros(L+1, dtype=np.int64)
    for d in range(1, k+1):
        beta[d::d] = d          # larger d overwrites -> largest divisor <= k
    return int(beta[1:].sum())
def T(k, L):
    mark = np.zeros(k*L+1, dtype=np.bool_)
    for i in range(1, k+1):
        mark[i:i*L+1:i] = True  # i*1, i*2, ..., i*L
    return int(mark.sum())
def lcm_upto(k):
    return math.lcm(*range(1, k+1))
A126959 = [1,3,12,58,352,2376,19296,168912,1670976,18000000]
A101459 = [1,3,12,29,176,198,1608,3519,11604,12500,152720,160970,2292000,2417700,2549904,5336115]
ok = True
print("k!-version (A126959):")
for k in range(1, 11):
    L = math.factorial(k); s, t = S(k, L), T(k, L)
    print(k, s, t, s == t, A126959[k-1] == s); ok &= (s == t == A126959[k-1])
print("lcm-version (A101459):")
for k in range(1, 17):
    L = lcm_upto(k); s, t = S(k, L), T(k, L)
    print(k, s, t, s == t, A101459[k-1] == s); ok &= (s == t == A101459[k-1])
print("other multiples L = c*lcm(1..k), k<=9, c in 1..5:")
for k in range(1, 10):
    for c in range(1, 6):
        L = c*lcm_upto(k); s, t = S(k, L), T(k, L); ok &= (s == t)
        if s != t: print("MISMATCH", k, c, s, t)
print("non-multiple L (expected to fail sometimes), k=4, L=1..30:")
print([L for L in range(1, 31) if S(4, L) != T(4, L)])
print("ALL OK" if ok else "SOMETHING FAILED")
