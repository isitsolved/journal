"""
Exact verification (sympy, rational arithmetic only) that the curve
    E_{4,k}: y^2 = ((9k+3)x+1)((25k+5)x+1)((64k+16)x+1)
of Lee-Inam (arXiv:2612.27414) has rank >= 4 over Q(m) on the two genus-0 subfamilies
    family A: k = -(m^2+21)/(m^2+119)
    family B: k = (63-5m^2)/(19m^2-259).
Method: complete 2-descent map phi: E(K) -> (K*/K*^2)^2, X |-> (X-e1, X-e2) on the model
Y^2=(X-e1)(X-e2)(X-e3), X=abc*x, e1=-bc, e2=-ac, e3=-ab.  phi is a homomorphism.
If phi(P1..Pn), phi(T1), phi(T2) are F2-independent then P1..Pn are Z-independent
(argument in the report).  Square classes in Q(m)* are read off from the
factorisation over Q: odd-exponent irreducible factors + square class of the constant.
"""
import sympy as sp
from sympy import Rational as Q

m, k, x = sp.symbols('m k x')

def setup(kexpr):
    a = 9*kexpr+3; b = 25*kexpr+5; c = 64*kexpr+16
    return sp.together(a), sp.together(b), sp.together(c)

def sqfree_int(n):
    n = sp.Rational(n)
    s = -1 if n < 0 else 1
    N = abs(n.p*n.q)
    r = 1
    for p, e in sp.factorint(N).items():
        if e % 2: r *= p
    return s, r

def sqclass(expr, var):
    """square class of a nonzero element of Q(var), as a frozenset of 'atoms'."""
    expr = sp.together(sp.expand(expr) if not expr.is_Mul else expr)
    num, den = sp.fraction(sp.together(expr))
    atoms = {}
    def toggle(key):
        atoms[key] = atoms.get(key, 0) ^ 1
    for pol, sgn in ((num, 1), (den, 1)):
        P = sp.Poly(pol, var)
        cont, facs = P.factor_list()  # cont rational, facs primitive integer polys
        for f, e in facs:
            # normalise sign: leading coeff positive
            if f.LC() < 0:
                f = -f
                if e % 2: cont = -cont
            if e % 2:
                toggle(('poly', tuple(f.all_coeffs())))
        s, r = sqfree_int(cont)
        if s < 0: toggle(('const', -1))
        for p in sp.factorint(r):
            toggle(('const', p))
    return frozenset(key for key, v in atoms.items() if v)

def sqrt_rf(expr, var):
    """exact square root of a rational function that is a square in Q(var); None otherwise."""
    num, den = sp.fraction(sp.together(expr))
    root = sp.Integer(1)
    for pol, sgn in ((num, 1), (den, -1)):
        cont, facs = sp.Poly(pol, var).factor_list()
        if cont < 0:
            return None
        cr = sp.sqrt(sp.Rational(cont))
        if not cr.is_Rational:
            return None
        part = cr
        for f, e in facs:
            if e % 2:
                return None
            part *= f.as_expr()**(e//2)
        root *= part**sgn
    assert sp.expand(sp.together(root**2 - expr)) == 0 or sp.simplify(root**2 - expr) == 0
    return root

def F2rank(vecs):
    allatoms = sorted(set().union(*vecs), key=str)
    idx = {t: i for i, t in enumerate(allatoms)}
    piv = []
    for v in vecs:
        w = sum(1 << idx[t] for t in v)
        for p in piv:
            w = min(w, w ^ p)
        if w: piv.append(w)
    return len(piv)

def phi(X, e, var):
    e1, e2, e3 = e
    out = []
    for (ei, ej, el), tagc in (((e1, e2, e3), 1), ((e2, e1, e3), 2)):
        d = sp.simplify(X - ei)
        if d == 0:
            cl = sqclass(sp.factor((ei-ej)*(ei-el)), var)
        else:
            cl = sqclass(sp.factor(d), var)
        out += [(tagc,)+t for t in cl]
    return frozenset(out)

def check_family(name, kexpr, xs):
    print('=== family', name, ': k =', kexpr)
    a, b, c = setup(kexpr)
    e = (sp.factor(-b*c), sp.factor(-a*c), sp.factor(-a*b))
    vecs = []
    for nm, xv in xs:
        xv = sp.together(xv.subs(k, kexpr))
        fx = sp.factor((a*xv+1)*(b*xv+1)*(c*xv+1))
        y = sqrt_rf(fx, m)
        ok = y is not None and sp.simplify(sp.together(y**2 - fx)) == 0
        print(f'  {nm}: x = {sp.factor(xv)},  y = {y},  on curve over Q(m): {ok}')
        assert ok
        X = sp.factor(a*b*c*xv)
        vecs.append(phi(X, e, m))
    for nm, ei in (('T1', e[0]), ('T2', e[1])):
        vecs.append(phi(ei, e, m))
    r = F2rank(vecs)
    print('  F2-rank of phi-images of', [n for n, _ in xs], '+ T1, T2 :', r, 'of', len(vecs))
    return r

if __name__ == '__main__':
    kA = -(m**2+21)/(m**2+119)
    kB = (63-5*m**2)/(19*m**2-259)
    xsA = [('P', sp.Integer(0)), ('R', Q(3,40)/(3*k+1)),
           ('S1', -1/(2*(4*k+1))), ('S2', -1/(10*(3*k+1)))]
    xsB = [('P', sp.Integer(0)), ('R', Q(3,40)/(3*k+1)),
           ('S1', 1/(2*(5*k+1))), ('S2', 1/(4*(3*k+1)))]
    rA = check_family('A', kA, xsA)
    rB = check_family('B', kB, xsB)
    assert rA == 6 and rB == 6
    # third points S3: their 2-descent images lie in the span (F2-rank stays 6).  In fact
    # S1+S2+S3 = O, because S1,S2,S3 lie on the line y = s*x, s^2 = D (see the report).
    xsA3 = xsA + [('S3', -1/(12*(5*k+1)))]
    xsB3 = xsB + [('S3', -1/(30*(4*k+1)))]
    print('with third point:', check_family('A+', kA, xsA3), check_family('B+', kB, xsB3))
    print('ALL CHECKS PASSED')
