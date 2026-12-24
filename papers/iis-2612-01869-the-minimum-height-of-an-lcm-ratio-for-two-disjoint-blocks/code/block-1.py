from fractions import Fraction
from math import lcm

U = (2, 4, 6, 8, 12, 24)
ratios = {Fraction(i*u, j*v)
          for i in range(1, 19) for j in range(1, 19)
          for u in U for v in U if i*u > j*v}
assert len(ratios) == 454
assert max(q.numerator for q in ratios) == 216
assert 32 in ratios and 57 not in ratios
assert Fraction(lcm(*range(18, 23)), lcm(*range(7, 12))) == Fraction(19, 2)
