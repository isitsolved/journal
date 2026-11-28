"""Check the cleared eigenvalue identity by exact evaluation in degree <= 16."""
from math import comb, prod

def denominator(j, u):
    return (comb(8-j, 2)*(1-u)**2 + j*(8-j)*(1-u*u)
            + comb(j, 2)*(1+u)**2)

for u in range(-8, 9):
    terms = [denominator(j, u) for j in range(9)]
    cleared = sum((-1)**j * comb(8, j) * prod(terms[:j] + terms[j+1:])
                  for j in range(9))
    expected = 505774080*u**8*(1-u*u)*(4*u**6-190*u**4+791*u*u-245)
    assert cleared == expected, u
print("Cleared numerator verified at 17 distinct integers.")
