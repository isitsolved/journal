# positive integers k with D_B(k) = 7(19k+5)(37k+9) a perfect square (members of family B with integer k)
from math import isqrt
hits=[]
for kk in range(1,3*10**6):
    v=7*(19*kk+5)*(37*kk+9)
    r=isqrt(v)
    if r*r==v: hits.append(kk)
print(hits)
