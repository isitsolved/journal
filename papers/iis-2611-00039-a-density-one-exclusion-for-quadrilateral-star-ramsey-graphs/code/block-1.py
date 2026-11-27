from fractions import Fraction as F
from math import isqrt

def root_bounds(x):
    scale = 10**12
    a = isqrt(x.numerator * scale**2 // x.denominator)
    return F(a,scale), F(a+1,scale)

def candidates(m):
    n = m*m+m+4
    x = F(3,m)
    l,u = root_bounds(F(m,m-3))
    top = (m+1)*u - F(n,2*m)
    bot = (m+1)*l - F(n,2*m) - F(3*n,4*m*m) - F(5*n,16)*x**3/(1-x)
    l,u = root_bounds(F(m))
    assert 0 < bot <= top < m*l
    return [h for h in range(1,m,2) if h*l <= top and h*u >= bot]

extra = [(m,h) for m in range(6,1000,2) for h in candidates(m)
         if 4*h*h-m not in (6,8)]
assert extra == [(6,1)]
x = F(1,1000)
assert F(3,2)+F(27,8)*(1+x)/(1-3*x) < 5
assert F(135,16)*(1+x+4*x*x)/(1-3*x) < 9
assert 36+4*(2+9*x)**2 < 53
assert 8-3*(1+x+4*x*x)-53*x > 4 and 8+53*x < 10
