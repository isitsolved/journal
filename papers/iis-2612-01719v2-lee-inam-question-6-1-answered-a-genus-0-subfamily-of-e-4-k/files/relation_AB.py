# Are families A and B quadratic twists of each other over Q(m)?  Compare j-invariants and the
# square class of the twisting factor.
import sympy as sp
m=sp.symbols('m')
def es(kexpr):
    a=9*kexpr+3; b=25*kexpr+5; c=64*kexpr+16
    return [-b*c,-a*c,-a*b]
def j(e):
    e1,e2,e3=e
    lam=(e3-e1)/(e2-e1)
    return sp.factor(256*(lam**2-lam+1)**3/(lam**2*(lam-1)**2))
kA=-(m**2+21)/(m**2+119); kB=(63-5*m**2)/(19*m**2-259)
jA=j(es(kA)); jB=j(es(kB))
print('jA == jB :', sp.simplify(jA-jB)==0)
print('k_A(m) and k_B(m) related by Mobius map?', sp.factor(kA), sp.factor(kB))
k=sp.symbols('k')
sig=-(47*k+12)/(180*k+47)
print('sigma(sigma(k)) =', sp.simplify(sig.subs(k,sig)))
print('kB(m) == sigma(kA(m)) :', sp.simplify(sig.subs(k,kA)-kB)==0)
print('j(E_{4,sigma(k)}) == j(E_{4,k}) identically in k:', sp.simplify(j(es(sig))-j(es(k)))==0)
# twist factor: compare e_i(sigma k) with lambda*e_{pi(i)}(k) + const for some permutation pi
eS=[sp.factor(v) for v in es(sig)]; eK=[sp.factor(v) for v in es(k)]
import itertools
for pi in itertools.permutations(range(3)):
    r=sp.factor((eS[0]-eS[1])/(eK[pi[0]]-eK[pi[1]]))
    r2=sp.factor((eS[0]-eS[2])/(eK[pi[0]]-eK[pi[2]]))
    if sp.simplify(r-r2)==0:
        print('permutation',pi,' (e_i(sigma k)-e_j(sigma k)) = mu(k)*(e_pi(i)(k)-e_pi(j)(k)), mu =',r)
sing=[sp.Rational(-1,3),sp.Rational(-1,4),sp.Rational(-1,5),sp.Rational(-1,8),sp.Rational(-11,39),sp.Rational(-13,55)]
pairs=sorted({tuple(sorted((s0,sig.subs(k,s0)))) for s0 in sing})
print('sigma swaps the singular k in the pairs:', pairs)
expected={tuple(sorted(p)) for p in [(sp.Rational(-1,3),sp.Rational(-11,39)),(sp.Rational(-1,4),sp.Rational(-1,8)),(sp.Rational(-1,5),sp.Rational(-13,55))]}
assert set(pairs)==expected and all(sig.subs(k,s0)!=s0 for s0 in sing)
# each pair is the root pair of one difference e_i-e_j
for i,j in [(0,1),(1,2),(2,0)]:
    print('roots of e%d-e%d:'%(i+1,j+1), sorted(sp.solve(sp.numer(sp.together(eK[i]-eK[j])),k)))
print('PAIRING CHECK PASSED')
