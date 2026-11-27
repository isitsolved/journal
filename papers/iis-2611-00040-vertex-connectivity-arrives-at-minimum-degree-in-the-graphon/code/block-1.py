from fractions import Fraction as F
from itertools import product
m=(F(1,3),F(2,3)); W=((0,F(1,2)),(F(1,2),1)); p=F(1,8)
d=[sum(m[b]*W[i][b] for b in range(2)) for i in range(2)]
T=lambda x:(1-x)**6+6*x*(1-x)**5
E=U=0
for i,j in product(range(2),repeat=2):
    Q=1-sum(m[b]*(1-p*W[i][b])*(1-p*W[j][b]) for b in range(2))
    a=p*(d[i]+d[j])/(1+2*p)
    assert 0<=a<=Q<=1
    E+=28*m[i]*m[j]*(2*p*W[i][j])*T(Q)
    U+=28*m[i]*m[j]*(2*p)*T(a)
assert E==F(1526605057296838477,461689330549653504)
assert U==F(13240610033,2332800000) and E<=U
