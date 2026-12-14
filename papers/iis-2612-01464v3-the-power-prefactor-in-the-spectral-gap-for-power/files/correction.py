"""Finite checks for the h^(-1/3) relative correction. Python 3.11+, SymPy 1.14.0."""
if not __debug__:raise SystemExit('enable assertions')
from fractions import Fraction as F
from sympy import symbols, sqrt, Rational as R, simplify, diff
q=sqrt(2); c=1-q/2; a=q-1; X=a*a; b=a
P=1-2*c+2*c**2; lam=2*P; Q=4*c*P-2*(1-c); A=simplify(Q-lam*(4*c-2)/2)
d2=X*(1-c); j0=q/3
cal=-b*(b-X)+(b-X)*(c/X-1-b)+X*(c-X)+X**2*c
T0=(1-c)*(X+2*(c-X-X*b)+2*(b-X)*c)+b-cal-c+X+X*b+2*X*P
A0=simplify(((4*c-2)*d2+T0-lam*X/2)/(2*d2))
# omega^2=lam^2/(64*d2)
L=simplify(A*4*sqrt(d2)/lam**2*sqrt(3*j0/2))
assert simplify(A-(4-3*q))==0
assert simplify(A0-(2+q/2))==0
assert simplify(L-(1-q)/2)==0
g=1-q/4
J0= -c-R(1,2)+g-(q+6)/(2*(2*c-2-q))+(9-5*q)/(2*(2*c-1))+(-3+4*q)/(4*(c-1))+(1-q)/(4*(c-1)**2)
# discriminant of the auxiliary Riccati equation
z,s,k=symbols('z s k')
disc=(1+z**2+s*z-s*z**3)**2-8*(1+s/z)*(z**2-s*z**3)
# G=z^2+(1+s/z)(2G-z^2)G+s*z^3*(G-1)
def ev(f):return simplify(f.subs({z:a,s:0}))
def along(e):return diff(e,s)-a*diff(e,z)
p2=simplify((1+ev(along(along(disc)))/(a*ev(diff(disc,z))))/2)
u=symbols('u');v=c*(1-u)
p3=simplify(-diff(v*(1-2*v)/(1-v),u,3).subs(u,0)/X/12)
assert ev(disc)==0 and ev(along(disc))==0
assert simplify(p2-p3)==0 and simplify(p2+c)==0
assert simplify(J0+(5+3*q)/4)==0
assert simplify(R(3,4)*L*j0-p3/4)==0
assert simplify(-L/2-A0+2*c+p2-J0)==0
print("Matching identities verified")

t=[F(-1),F(1)]
v=[F(0),F(0)]
g=[F(0),F(9,4)]
for j in range(2,101):
    t.append((3*j-4)*t[-1]+sum(t[i]*t[j-i] for i in range(1,j))/2)
    v.append((3*j-5)*v[-1]+sum(t[i]*v[j-i] for i in range(1,j))+(3*j-7)*(3*j-5)*t[j-2])
    g.append(v[j]-(F(3,4)*j-3)*t[j])
    assert g[j]>0
    if j>=4:
        def err(i):return t[i]-(3*i-3)*t[i-1]
        assert g[j]==(3*j-4)*g[j-1]+sum(t[i]*g[j-i] for i in range(2,j-1))-t[j-2]-(3*j-6)*err(j-1)-3*err(j)
assert 100*g[100]**3>t[100]**3
print("Corrected moments positive through 100 and I_100 > 1")

# Optional diagnostic for Lambda, with floating point, dropping central
# factorially small terms. This is not used in the proof of its sign.
def diagnostic(n=50000,lim=24):
    from math import sqrt
    t=[-1,1/3];r=[0.,0.]
    for j in range(2,n+1):
        a=t[-1]*(3*j-4)/(3*(j-1))
        b=r[-1]*(3*j-5)/(3*(j-1))
        b+=t[j-2]*(3*j-7)*(3*j-5)/(9*(j-1)*(j-2) if j>=3 else 9)
        m=1/(j-1)
        for i in range(1,min(lim,j//2)+1):
            if i*2<j:
                a+=m*t[i]*t[j-i]
                b+=m*(t[i]*r[j-i]+t[j-i]*r[i])
            else:
                a+=.5*m*t[i]**2
                b+=m*t[i]*r[i]
            m*=i/(j-1-i) if i+1<j else 0
        t.append(a);r.append(b)
        if j in (500,5000,50000):
            val=(r[j]/t[j]-.75*j+3)*j**(1/3)
            print('diagnostic',j,val,val*(1-sqrt(2))/2*(3/sqrt(2))**(1/3))
diagnostic()

