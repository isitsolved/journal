#!/usr/bin/env python3
"""Independent verifier for EP2 upper bounds C(A) <= C*(A) <= B (Carneiro-Milinovich-Quesada-Herrera-Ramos,
arXiv:2404.08380, Extremal Problem 2 + Proposition 6 [= Prop. 8 in the journal numbering]).

Written from the definition only; it does not reuse the certificate author's code.

Test function: psi(t) = e^{pi t} * c_j on (a_j, a_{j+1}), 0 = a_0 < ... < a_M, zero for t > a_M.
Admissible (class B_A) iff -1 <= c_j <= A for all j (psi is then real, bounded, compactly supported => L^1).

Fourier convention of the paper: F^(x) = int e^{-2 pi i x t} F(t) dt. With E_k(x) = exp(pi a_k (1 - 2 i x)):
  g(x) = 2 pi (FT[1_{R-} e^{pi t}] - FT[1_{R+} psi])(x)
       = 2/(1-2ix) * (1 - sum_j c_j (E_{j+1} - E_j))
       = 2/(1-2ix) * P(x),   P(x) = sum_{k=0}^{M} w_k exp(pi a_k) exp(-2 pi i a_k x)
  with (summation by parts) w_0 = 1 + c_0, w_k = c_k - c_{k-1} (1 <= k <= M-1), w_M = -c_{M-1}.
psi real => g(-x) = conj(g(x)), so sup over R = sup over x >= 0.

Certification of sup_{x>=0} |g(x)| < B, all in Arb ball arithmetic (python-flint):
  * tail: |g(x)| <= 2 K0 / sqrt(1+4x^2), K0 = sum |w_k| e^{pi a_k}; pick X with 2 K0/sqrt(1+4X^2) < B.
  * [0, X]: adaptive bisection. On [x0-r, x0+r]: Taylor of order 2 for G = g,
        |G(x0+h)| <= max(|G(x0)+r G'(x0)|, |G(x0)-r G'(x0)|) + r^2/2 * sup|G''|
    (|G(x0)+hG'(x0)| is convex in h, so its max over [-r, r] is at an endpoint), with the global bound
        sup|G''| <= 2 (K2 + 4 K1 + 8 K0),  Kn = sum |w_k| e^{pi a_k} (2 pi a_k)^n
    from G = 2 P u, u = 1/(1-2ix), |u| <= 1, |u'| <= 2, |u''| <= 8.
  Every accepted box has a rigorous upper bound < B; boxes are processed from a stack covering [0, X] exactly.
Usage: verify_ep2.py CERT.json [--A a] [--B bound]   (CERT: knots_num_den / c_num_den, single dict or list)
"""
import json
import sys
import time
from fractions import Fraction

from flint import acb, arb, ctx

ctx.prec = 128


def load(path):
    d = json.load(open(path))
    return d if isinstance(d, list) else [d]


def frac(p):
    if isinstance(p, list):
        return Fraction(int(p[0]), int(p[1]))
    return Fraction(str(p))


def check(entry, B=None, verbose=True):
    A = Fraction(str(entry['A']))
    a = [frac(p) for p in entry['knots_num_den']]
    c = [frac(p) for p in entry['c_num_den']]
    M = len(c)
    # --- exact admissibility -------------------------------------------------------------------
    assert len(a) == M + 1, 'need M+1 knots'
    assert a[0] == 0, 'a_0 must be 0'
    assert all(a[k] < a[k + 1] for k in range(M)), 'knots not strictly increasing'
    assert all(-1 <= cj <= A for cj in c), 'coefficient outside [-1, A]'
    assert any(cj != 0 for cj in c), 'psi = 0'
    if B is None:
        B = Fraction(str((entry.get('certificate') or {}).get('B_cert') or entry['B_cert']))
    B = Fraction(str(B))
    w = [1 + c[0]] + [c[k] - c[k - 1] for k in range(1, M)] + [-c[M - 1]]
    pi = arb.pi()
    ea = [(pi * arb(ak.numerator) / ak.denominator).exp() for ak in a]          # e^{pi a_k}
    wa = [arb(wk.numerator) / wk.denominator * e for wk, e in zip(w, ea)]       # w_k e^{pi a_k}
    fr = [2 * pi * arb(ak.numerator) / ak.denominator for ak in a]              # 2 pi a_k
    K0 = sum(abs(x) for x in wa)
    K1 = sum(abs(x) * f for x, f in zip(wa, fr))
    K2 = sum(abs(x) * f * f for x, f in zip(wa, fr))
    G2 = 2 * (K2 + 4 * K1 + 8 * K0)
    Barb = arb(B.numerator) / B.denominator
    # --- tail ----------------------------------------------------------------------------------
    X = 1
    while not (2 * K0 / (1 + 4 * arb(X) ** 2).sqrt() < Barb):
        X += 1
    I = acb(0, 1)
    idx = [k for k in range(M + 1) if w[k] != 0]

    def G_and_dG(x0):
        x = arb(x0.numerator) / x0.denominator
        P = acb(0)
        dP = acb(0)
        for k in idx:
            t = wa[k] * (-I * fr[k] * x).exp()
            P += t
            dP += -I * fr[k] * t
        u = 1 / (1 - 2 * I * x)
        return 2 * P * u, 2 * (dP * u + P * 2 * I * u * u)

    # --- bisection over [0, X] -----------------------------------------------------------------
    stack = [(Fraction(0), Fraction(X))]
    boxes = 0
    worst = arb(0)
    covered = []
    while stack:
        lo, hi = stack.pop()
        boxes += 1
        x0, r = (lo + hi) / 2, (hi - lo) / 2
        G, dG = G_and_dG(x0)
        rr = arb(r.numerator) / r.denominator
        ub = max(abs(G + rr * dG).upper(), abs(G - rr * dG).upper()) + (rr * rr / 2 * G2).upper()
        if ub < Barb:
            worst = max(worst, ub)
            covered.append((lo, hi))
            continue
        if abs(G).lower() >= Barb:
            return {'ok': False, 'reason': f'|g({float(x0)})| >= B', 'x': float(x0)}
        if r < Fraction(1, 10 ** 12):
            return {'ok': False, 'reason': f'cannot separate at x={float(x0)}'}
        stack.append((x0, hi))
        stack.append((lo, x0))
    covered.sort()
    assert covered[0][0] == 0 and covered[-1][1] == X and all(covered[i][1] == covered[i + 1][0] for i in range(len(covered) - 1))
    return {'ok': True, 'A': str(A), 'M': M, 'T': str(a[-1]), 'B': str(B), 'X_tail': X,
            'tail_bound_at_X': float((2 * K0 / (1 + 4 * arb(X) ** 2).sqrt()).upper()),
            'max_upper_bound_on_0_X': float(worst.upper()), 'boxes': boxes, 'K0': float(K0.upper())}


if __name__ == '__main__':
    args = sys.argv[1:]
    B = args[args.index('--B') + 1] if '--B' in args else None
    only = args[args.index('--A') + 1] if '--A' in args else None
    for e in load(args[0]):
        if only and str(e['A']) != only:
            continue
        t = time.time()
        res = check(e, B)
        res['seconds'] = round(time.time() - t, 1)
        print(json.dumps(res), flush=True)
