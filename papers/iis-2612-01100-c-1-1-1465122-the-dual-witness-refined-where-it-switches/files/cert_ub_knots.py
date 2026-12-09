"""Rigorous upper bound for C(1) via EP2 (CMQR arXiv:2404.08380, Proposition 8, A = 1), for step witnesses on
ARBITRARY knots 0 = a_0 < a_1 < ... < a_K: psi(t) = e^{pi t} c_j on [a_j, a_{j+1}), psi = 0 for t >= a_K, c_j in [-1, A].

Jump form (independent of the Horner evaluation in cert_ub.py):
    g(x) = 2 S(x) / w,  w = 1 - 2 i x,  S(x) = sum_j D_j e^{-2 pi i a_j x},
    D_0 = 1 + c_0,  D_j = (c_j - c_{j-1}) e^{pi a_j} (1 <= j < K),  D_K = -c_{K-1} e^{pi a_K}.
Each term is evaluated on its own (no Horner recursion, so no wrapping effect); 128 bits suffice.
Bounds: |d^p S/dx^p| <= V_p = sum |D_j| (2 pi a_j)^p; tail |g(x)| <= 2 V_0/|w| for |x| >= X;
panel [m - h/2, m + h/2]: max_pm |g(m) +- g'(m) h/2| + M2 h^2/8 with
    M2 = 2 (V2/|w| + 4 V1/|w|^2 + 8 V0/|w|^3), |w| >= sqrt(1 + 4 x_lo^2).
Since psi is real, |g(-x)| = |g(x)|.
Usage: python3 cert_ub_knots.py witness.json [target] [X]
  witness: either {"dt", "c"} (uniform, as for cert_ub.py) or {"knots_num_den", "c_num_den", "A"} (nm001's format).
"""
import json, sys, os
from fractions import Fraction
from flint import arb, acb, ctx, fmpq
ctx.prec = int(os.environ.get("CERT_PREC", "128"))

def fr(v):
    v = Fraction(v); return arb(fmpq(v.numerator, v.denominator))

def load(path):
    W = json.load(open(path))
    if 'knots_num_den' in W:
        a = [Fraction(n, d) for n, d in W['knots_num_den']]; c = [Fraction(n, d) for n, d in W['c_num_den']]
        A = Fraction(W.get('A', 1)); target = W.get('certificate', {}).get('B_cert'); X = W.get('certificate', {}).get('x_max')
    else:
        dt = Fraction(W['dt']); c = [Fraction(v) for v in W['c']]; a = [k * dt for k in range(len(c) + 1)]
        A = Fraction(1); target = W.get('target'); X = W.get('X')
    return a, c, A, target, X

def main(path, target=None, X=None):
    a, c, A, t0, X0 = load(path)
    target = Fraction(str(target or t0)); X = Fraction(str(X or X0))
    K = len(c)
    assert len(a) == K + 1 and a[0] == 0 and all(a[j] < a[j + 1] for j in range(K)), "knots must increase from 0"
    assert all(-1 <= v <= A for v in c), "c_j must lie in [-1, A]"
    assert A == 1, "this certifier is for C(1)"
    pi = arb.pi()
    D = [(a[0], fr(1 + c[0]))] + [(a[j], fr(c[j] - c[j - 1]) * (pi * fr(a[j])).exp()) for j in range(1, K)] \
        + [(a[K], -fr(c[K - 1]) * (pi * fr(a[K])).exp())]
    D = [(fr(t), d) for t, d in D if not d.is_zero()]
    V = [sum((abs(d) * (2 * pi * t) ** p for t, d in D), arb(0)) for p in (0, 1, 2)]
    tb = fr(target); Xb = fr(X)
    tail = 2 * V[0] / (1 + 4 * Xb * Xb).sqrt()
    assert tail < tb, "tail bound not below target: increase X"
    I = acb(0, 1)
    def g01(x):
        S = acb(0); S1 = acb(0)
        for t, d in D:
            e = d * (-2 * pi * I * t * x).exp(); S += e; S1 += (-2 * pi * I * t) * e
        w = 1 - 2 * I * x
        return 2 * S / w, 2 * (S1 / w + 2 * I * S / w ** 2)      # w' = -2i, so -S w'/w^2 = 2i S/w^2
    h0 = Fraction(1, 64); n0 = int(X / h0) + 1
    stack = [(Fraction(2 * j + 1, 2) * h0, h0, 0) for j in range(n0 - 1, -1, -1)]
    worst = arb(0); npan = nsplit = 0; peak = (0.0, 0.0)
    while stack:
        m, h, depth = stack.pop()
        mb, hb = fr(m), fr(h)
        g, g1 = g01(mb)
        xlo = m - h / 2
        wmin = (1 + 4 * fr(xlo) ** 2).sqrt() if xlo > 0 else arb(1)
        M2 = 2 * (V[2] / wmin + 4 * V[1] / wmin ** 2 + 8 * V[0] / wmin ** 3)
        bound = max(abs(g - g1 * hb / 2), abs(g + g1 * hb / 2)) + M2 * hb * hb / 8
        if not (bound < tb):
            if depth > 34: raise ValueError(f"cannot certify near x = {float(m)}: bound {bound}")
            nsplit += 1; stack += [(m + h / 4, h / 2, depth + 1), (m - h / 4, h / 2, depth + 1)]; continue
        npan += 1
        if bound.upper() > worst.upper(): worst = arb(bound.upper())
        gm = float(abs(g).mid())
        if gm > peak[0]: peak = (gm, float(m))
    print(f"K = {K} cells on [0, {float(a[-1])}], {len(D)} nonzero jumps; V0 = {V[0].str(8)}, V1 = {V[1].str(8)}, V2 = {V[2].str(8)}")
    print(f"tail: |g| <= {float(tail.upper()):.6f} for |x| >= {float(X)}")
    print(f"[0, X] covered by {npan} panels ({nsplit} splits); largest panel bound {worst.str(12)}; max midpoint |g| = {peak[0]:.12f} near x = {peak[1]:.6f}")
    ok = worst < tb
    print(f"CERTIFIED: C(1) <= sup|g| < {target}" if ok else "NOT certified")
    return ok

if __name__ == '__main__':
    args = sys.argv[1:]
    sys.exit(0 if main(args[0], *(args[1:3])) else 1)
