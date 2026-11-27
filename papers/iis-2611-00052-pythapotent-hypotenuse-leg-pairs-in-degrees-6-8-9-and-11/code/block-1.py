from math import gcd
x,y = 70224400000,20262467425200000
C,D = 5**9,4**9
k,l = 8217706657088,2435392719375
assert y*y == x*(x+C*C)*(x-D*D)
assert gcd(k,l)==1 and 3*k-4*l != 0
assert k*k+l*l == 8570988297713**2
assert (C*k)**2-(D*l)**2 == 16037506111108120000**2
