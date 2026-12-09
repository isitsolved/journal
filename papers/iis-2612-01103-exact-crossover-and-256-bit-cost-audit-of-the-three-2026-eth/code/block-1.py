import math
from fractions import Fraction as F
from math import isqrt

# 1. Bochum §1.4 (m=7) at b=256
b = 256
bochum_cross = ((14 / 5) * 10**7) ** 2
bochum_rel_log2 = b / 7 + (10**7) * b / math.sqrt(math.log2(b))
assert abs(bochum_cross - 7.84e14) < 1
assert abs(bochum_rel_log2 - 905096716.49) < 0.05

# 2. Kaarelson v2 exact rational stepB checker
LN2U = F(6931471808, 10**10)
RHOU = F(707106781187, 10**12)
D = 10**12
cdiv = lambda a, b: -(-a // b)

def chain(x0, ss, zs=None):
    x, E = x0, F(1, 4) + F(1, 2 * 2**x0)
    for l, s in enumerate(ss):
        if zs is None:
            q = LN2U * (1 + 2*x + s) / F(2**(s+1))
            nv = cdiv(q.numerator * D * D, q.denominator)
            zn = isqrt(nv)
            zn += (zn * zn < nv)
            z = F(zn, D)
        else:
            z = zs[l]
        R = (RHOU + 3*z) * E + F(3, 2**min(x, 60))
        E = F(cdiv(R.numerator * D, R.denominator), D)
        x = 2 * (x + s)
    return x, E

def stop(xn):
    zt = F(1, 2**20)
    return next(st for st in range(1, 200) if zt*zt*(2**(st+1)) >= LN2U*(1 + 2*xn + st))

xp18, Ep18 = chain(18, [3*l+18 for l in range(18)], [F(1, 2**(l+5)) for l in range(18)])
xp17, Ep17 = chain(18, [3*l+18 for l in range(17)], [F(1, 2**(l+5)) for l in range(17)])
xf18, Ef18 = chain(8, [13,17,21,25,27,31,34,37,40,44,47,49,51,66,66,79,79,79])

assert 4 * (xp18 + stop(xp18) + 1) == 62914220
assert Ep18 * 5 * F(890104, 10**4) <= F(3, 10)
assert 4 * (xp17 + stop(xp17) + 1) == 31456960
assert Ep17 * 5 * F(6452, 100) <= F(3, 10)
assert Ep17 * 5 * F(6934, 100) > F(3, 10)   # generic a != 0 fails ell=17
assert 4 * (xf18 + stop(xf18) + 1) == 43717832
assert Ef18 * 5 * F(890104, 10**4) <= F(3, 10)

# 3. Necessary floor on stepB for W = 322.6, x0 = 8, E0 = 1/4
assert F(3226, 10) * (RHOU**16) / 4 > F(3, 10)
assert 4 * (8 * 2**17 + 1) == 4194308

# 4. secp256k1 Pollard rho & LZR/Saroha storage baseline
n = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
assert abs(0.5 * math.log2(math.pi * n / 12) - 127.033267) < 1e-5
assert abs(math.log2(7.75) + 0.5 * math.log2(n) - 130.954196) < 1e-5
print("ALL CHECKS PASSED")
