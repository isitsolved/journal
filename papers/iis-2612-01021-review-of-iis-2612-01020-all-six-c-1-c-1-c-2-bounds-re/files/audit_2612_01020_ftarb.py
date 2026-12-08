"""Cross-check g^(a) = sigma Q(z^2) e^{-z^2/2} by rigorous Arb integration of 2 int_0^X g(x) cos(2 pi a x) dx (+ tail bound)."""
import json, sys
sys.path.insert(0, sys.argv[1])
import v1020 as V
from fractions import Fraction as F
from flint import acb, arb, ctx
ctx.prec = 640
cert, _ = V.load(sys.argv[2])
sig = F(str(cert['sigma'])); c = [F(str(x)) for x in cert['hermite_coeffs']]
P = V.build_u_poly(c, False); Q = V.build_u_poly(c, True)
pi = arb.pi(); s = V.A(sig)
def poly(Cf, u):
    acc = acb(0)
    for q in reversed(Cf): acc = acc * u + q
    return acc
g = lambda x: poly(P, 2 * pi * x * x / (s * s)) * (-(pi * x * x / (s * s))).exp()
gh = lambda a: s * poly(Q, 2 * pi * s * s * a * a) * (-(pi * s * s * a * a)).exp()
X = 14
out = []
for a in (F(0), F(1, 2), F(13, 10), F(5, 2)):
    av = V.A(a)
    I = 2 * acb.integral(lambda x, _: g(x) * (2 * pi * av * x).cos(), arb(0), arb(X)).real
    out.append(float(abs((I - gh(acb(av)).real).mid())))
print(json.dumps(dict(file=sys.argv[2].split('/')[-1], ft_max_diff=max(out), g_at_X=float(abs(g(acb(X)).real).mid()))))
