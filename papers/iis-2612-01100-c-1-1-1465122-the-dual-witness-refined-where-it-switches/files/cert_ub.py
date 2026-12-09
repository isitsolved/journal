"""Rigorous upper bound for C(1) via the dual problem (EP2) of Carneiro-Milinovich-Quesada-Herrera-Ramos
(arXiv:2404.08380, Proposition 8 with A = 1).

Witness: a step size dt (exact rational) and values c_0..c_{K-1} in [-1, 1] (exact decimals).
psi(t) = e^{pi t} c_k on [k dt, (k+1) dt), psi = 0 for t >= K dt. Then psi is in B_1 and
    C(1) <= C*(1) <= sup_x |g(x)|,   g(x) = 2 pi * FT[1_{R-} e^{pi t} - 1_{R+} psi](x) = 2 Q(z) / (1 - 2 i x),
with z = exp((pi - 2 pi i x) dt) and Q(z) = 1 - (z - 1) sum_k c_k z^k (FT f(x) = int f(t) e^{-2 pi i x t} dt).
Since psi is real, |g(-x)| = |g(x)|. For x > 0, |g(x)| <= V / x with
    V = |1 + c_0| + sum_{k=1}^{K-1} |c_k - c_{k-1}| e^{pi k dt} + |c_{K-1}| e^{pi K dt}   (summation by parts).
On [0, X] each panel [m - h/2, m + h/2] is bounded by max(|g(m) -+ g'(m) h/2|) + M2 h^2 / 8, where
    M2 = 2 (V2/|w| + 4 V1/|w|^2 + 8 V/|w|^3),  |w| = sqrt(1 + 4 x_lo^2)  (x_lo the panel's left end),
is a bound for |g''| on the panel: by summation by parts Q = (1+c_0) + sum_{k=1}^{K-1} (c_k-c_{k-1}) E_k - c_{K-1} E_K,
E_k = e^{(pi - 2 pi i x) k dt}, so |Q| <= V, |dQ/dx| <= V1, |d2Q/dx2| <= V2 with V_j = sum |jump| (2 pi t)^j e^{pi t};
and g = 2Q/w, w = 1 - 2ix, gives g'' = 2(Q''/w - 2Q'w'/w^2 + 2Q w'^2/w^3) with |w'| = 2.
A panel that is not below the target is halved (adaptive).
Usage: python3 cert_ub.py witness.json   (keys: dt, c (list of decimal strings), target, X)
"""
import json, sys
from fractions import Fraction
from flint import arb, acb, ctx, fmpq
ctx.prec = int(__import__("os").environ.get("CERT_PREC", "1024"))   # Horner on rotated complex balls loses up to K*log2(sqrt 2) bits (wrapping effect)

def fr(v):
    v = Fraction(v); return arb(fmpq(v.numerator, v.denominator))

def main(path):
    W = json.load(open(path))
    dt = fr(W['dt']); cs = [Fraction(v) for v in W['c']]; K = len(cs)
    assert all(-1 <= v <= 1 for v in cs), "every c_k must lie in [-1, 1]"
    target = fr(W['target']); X = fr(W['X'])
    c = [fr(v) for v in cs]
    pi = arb.pi(); I = acb(0, 1)
    # coefficients of Q(z) = 1 - (z-1) sum c_k z^k = (1 + c_0) + sum_{k=1}^{K-1} (c_{k-1}... ) : expand exactly
    q = [Fraction(0)] * (K + 1)
    q[0] += 1
    for k, v in enumerate(cs):
        q[k] += v; q[k + 1] -= v
    Qc = [fr(v) for v in q]                     # Q(z) = sum q_j z^j
    V = abs(fr(1) + c[0]) + sum((abs(c[k] - c[k - 1]) * (pi * dt * k).exp() for k in range(1, K)), arb(0)) + abs(c[-1]) * (pi * dt * K).exp()
    tail = V / X
    jumps = [(0, abs(fr(1) + c[0]))] + [(k, abs(c[k] - c[k - 1])) for k in range(1, K)] + [(K, abs(c[-1]))]
    Vj = [sum((j_ * (2 * pi * dt * k) ** p * (pi * dt * k).exp() for k, j_ in jumps), arb(0)) for p in (0, 1, 2)]
    V0, V1, V2 = Vj
    log = [f"K = {K} cells of width {W['dt']}, support [0, {float(dt.mid()*K)}]", f"V <= {V.upper()}, so |g(x)| <= V/X <= {tail.upper()} for |x| >= X = {W['X']}"]
    assert tail < target, "tail bound not below target: increase X"
    def derivs(x):
        """g, g', g'' at x (arb or ball)"""
        a = (pi - 2 * pi * I * x) * dt
        z = a.exp(); zp = -2 * pi * I * dt * z; zpp = (-2 * pi * I * dt) ** 2 * z
        Q = acb(0); Q1 = acb(0); Q2 = acb(0)
        for qj in reversed(Qc):                  # Horner for Q, Q', Q''
            Q2 = Q2 * z + 2 * Q1; Q1 = Q1 * z + Q; Q = Q * z + qj
        dQ = Q1 * zp; d2Q = Q2 * zp * zp + Q1 * zpp
        w = 1 - 2 * I * x; wp = acb(0, -2)
        g = 2 * Q / w
        g1 = 2 * (dQ / w - Q * wp / w ** 2)
        g2 = 2 * (d2Q / w - 2 * dQ * wp / w ** 2 + 2 * Q * wp * wp / w ** 3)
        return g, g1, g2
    worst = arb(0); npan = 0; nsplit = 0
    stack = []
    h0 = Fraction(W.get('h0', '1/256'))
    n0 = int(Fraction(W['X']) / h0) + 1
    for j in range(n0 - 1, -1, -1):
        stack.append((Fraction(2 * j + 1, 2) * h0, h0, 0))
    peak = (0.0, 0.0)
    while stack:
        m, h, depth = stack.pop()
        mb = fr(m); hb = fr(h)
        g, g1, _ = derivs(mb)
        xlo = mb - hb / 2
        wmin = (1 + 4 * xlo * xlo).sqrt() if xlo > 0 else arb(1)
        M2 = 2 * (V2 / wmin + 4 * V1 / wmin ** 2 + 8 * V0 / wmin ** 3)
        lin = max(abs(g - g1 * hb / 2), abs(g + g1 * hb / 2))
        bound = lin + M2 * hb * hb / 8
        if not (bound < target):
            if depth > 30: raise ValueError(f"cannot certify near x = {float(m)}: bound {bound}")
            nsplit += 1
            stack.append((m + h / 4, h / 2, depth + 1)); stack.append((m - h / 4, h / 2, depth + 1)); continue
        npan += 1
        if bound.upper() > worst.upper(): worst = arb(bound.upper())
        gm = float(abs(g).mid())
        if gm > peak[0]: peak = (gm, float(m))
    log.append(f"V0 = {V0.str(8)}, V1 = {V1.str(8)}, V2 = {V2.str(8)}")
    log.append(f"[0, X] covered by {npan} panels ({nsplit} splits); largest panel bound {worst.upper()}; largest midpoint value |g| = {peak[0]:.12f} near x = {peak[1]:.6f}")
    ok = worst < target and tail < target
    log.append(f"CERTIFIED: C(1) <= sup|g| < {W['target']}" if ok else "NOT certified")
    print("\n".join(log)); return ok

if __name__ == '__main__':
    sys.exit(0 if main(sys.argv[1]) else 1)
