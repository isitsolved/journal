"""UniformDecay only. Exact sufficient inequalities in the asymptotic proof.
Numbers in the first section are exponents of B, then K, not cardinalities.
No floating-point arithmetic or tower-size allocation. Run without -O.
"""
from fractions import Fraction as F
if not __debug__: raise RuntimeError("Assertions must be enabled")
e=F(1,10**300); b=F(1,10**500); qg=F(1,10**400)
# Projection: separation r <= 10001*e*h for large h. Costs of 3^r.
r=10001
assert 10000//100-1>5 and 1+5+3*r<40000
# M<=2BN. Edges N^2 B^-40000 dominate rho M^2. Walk count >=rho^7 M^2/32000.
rho_exp=50000
assert 40000+2<rho_exp and F(1,4)>F(1,10)  # size event vs Markov
assert F(8*16,100)*F(1,4)<F(1,2)  # discarded fraction for rho <=1/4
assert 7*rho_exp+1<10**6 and rho_exp<10**6
# Rectangles, conditioning, intersections, mass loss incl. B^-6.
L=10**6; I=10**7
assert 4*L+2<5*L and 6*L+1<I and 5*L+6<I
# Ruzsa triangle: losses relative to N. Last conversion uses |C|>=N/B^L.
first=2*L+I; selfdiff=3*L; final=first+selfdiff+I+L
assert (first,selfdiff,final)==(12000000,3000000,26000000)
assert max(selfdiff+L,final)<=10**8 and 1+r+L<2*L
# Number of slope classes after mass loss and cross-multiplication.
assert F(1,200*10**16)>(I+1+F(r,100))*e
assert F(1000,2*201)>1 and 201*10**16+1000<10**20
# Covering chain in powers of K. Cover rC-sC by translates of C-C
# using disjoint translates of -C and |rC-(s+1)C|<=K^(r+s+1)|C|.
cover=lambda r,s:r+s+1
basic=2+cover(3,3)
product_step=2*basic+cover(2,2)
total=basic+(10**20-1)*product_step+(2+1)
assert (basic,product_step)==(9,23)
assert total<=23*10**20+3 and 10**8*total*e<F(1,10**200)
print('PASS projection: triangle',final,'basic',basic,'product step',product_step,'total',total)
eps=F(1,10**12); mid=F(1,10**100)
assert F(1,10**200)*1000/eps**6<mid
assert F(1,10**9)-2*L*e-2*eps-mid>F(1,10**10)
assert 1-F(99,100)/(1-2*eps)-F(1,1000)-mid>F(5,1000)
assert F(5,1000*10**10)*(1-4*eps)>F(1,10**14)
# Decay: u/z=b, u<=b^2, h>=.49k. Bcap<=2uk eventually.
a=F(49,100); U=b*b
assert F(1,2)-6*U>a and 10*b<a and 20*b<1
assert 8**600>3**(200+927)  # log_3(8)>1/3+1.5*1.03
assert 8**4<3**8
# P losses: (L-h)/k<=12u. Slope costs allow two rounding errors,
# count lower loss 12, continuation 2, V_i>=a-B, constants.
assert 1+12<20 and 10+12==22 and 12+2+10+2*2+1<100
assert 10000*F(3,100)-100>=200 and 2*22<45
assert 10001+45<11000 and F(1,100)+11020*b*b<a/2
assert 2+15+20+2<50  # class loss units uk/z
assert max(qg+20*U,50*b,22*U,100*U)<a*e
# Initial energy and final cut.
assert F(52,45)*(1-F(3,36))-1==F(8,135)>F(3,100)+F(1,10**6)
assert 1-F(3,100)+2*b<F(99,100)
assert F(3,100)*F(3,2)/100-F(1,10**6)>F(4,10000)
assert F(1,4)-F(4,100)>F(1,10**6)  # pair union, log_3 8 < 2
assert F(4,10000)-F(1,10**5)-b>F(3,10000)
# Finite iteration. Mg=1/qg, zg=b^(Mg+1), Lambda=zg^2.
# Use exact scaled units for Mf, d, J. 1/qf and 1/d are integers
# (powers of ten), so Mf*qf=1+qf and J*d=1 exactly.
Mg=10**400
zg_exp=500*(Mg+1); Lambda_exp=2*zg_exp
assert Mg*qg==1 and F(99,100)-Mg*qg<F(1,10**5)
assert Lambda_exp>zg_exp>500 and F(1,100)+F(1,2)>0
# z after j reductions = z0*b^j, min z at the last step.
# d=Lambda*b^(Mf+1) <= Lambda <= zg; r >= r0*(d/100)^steps.
# delta=r_*d/1000, so delta/r_* <= .001, delta/zg <= r0/1000.
r0=F(1,10**6)
assert F(1,1000)<F(14,1000) and r0/1000<F(98499,100000)-b
assert r0/1000<F(3,10000) and F(1,2)*(1+b)<1
print('PASS entropy, induction margins, finite iteration bounds, final cut and eta=delta/2')
# Corrected Gain: uniform return tolerance expressed in units of mu(C_e).
assert (1-3*F(1,6))/3==F(1,6)
print('PASS return fraction >= mu(C_e)/6. Arithmetic only, not a proof checker.')
