# The genus-1 curve where both D=-7(k+1)(17k+3) and D'=7(19k+5)(37k+9) are squares has no
# rational points: on k=-(m^2+21)/(m^2+119) it becomes w^2 = 7(m^2-14)(2m^2-21), insoluble in Q_7.
import sympy as sp
m=sp.symbols('m')
k=-(m**2+21)/(m**2+119)
print('D\'(k(m)) =', sp.factor(7*(19*k+5)*(37*k+9)))
def v7(n):
    v=0
    while n%7==0: n//=7; v+=1
    return v
# 7-adic check: for coprime (p,q) the homogeneous value 7(p^2-14q^2)(2p^2-21q^2) has odd
# 7-adic valuation; it suffices to check residues mod 7^3 (valuation <= 3 is reached).
bad=0
for p in range(343):
    for q in range(343):
        if p%7==0 and q%7==0: continue
        val=7*(p*p-14*q*q)*(2*p*p-21*q*q)
        if val%7**4==0 or v7(val)%2==0: bad+=1
print('residue pairs mod 343 with valuation not provably odd:', bad)
