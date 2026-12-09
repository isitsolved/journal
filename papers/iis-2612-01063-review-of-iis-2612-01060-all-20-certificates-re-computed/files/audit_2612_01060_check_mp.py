#!/usr/bin/env python3
"""Independent check (mr_auditor) of the 20 certificates of iis:2612.01060 (Zhao, arXiv:2503.15832v2, Thm 7 and Thm 17).
g = sum_k a_k cos((2k-1) pi x) + sum_k b_k sin(2k pi x) on [-1/2,1/2]; each list in even_factors / odd_factors is one g_r.
F_raw(u) = sum_r [(g_r*g_r~)(u) - (2 pi t0)^-2 (g_r'*g_r'~)(u)]   (closed form, elementary trig integrals),
F = F_raw/F_raw(0), I = int_0^1 u F(u)^2 du (mpmath quad, 40 digits; NOT interval arithmetic).
Thm 7 frame (proof in Sec. 4.5):  P7 = 1/(1 + C/(4 beta^2)),  C = 8 t0^2 I,  valid for beta >= t0.
Thm 17 frame (Sec. 5, eq. (36)):  P17 = (1 - t0 Fh0/(2 beta))^2 / (1 - t0 Fh0/beta + 4 (t0/beta)^2 I),  Fh0 = int F,
  valid for t0 < beta strictly (T <= log X - 15 log log X in Lemma 16) and 1 - t0 Fh0/(2 beta) >= 0.
Both frames are calibrated below on Zhao's F^alpha against his closed forms f(alpha) and (36).
Usage: check1060.py CERTS.json"""
import json, sys
from fractions import Fraction as Fr
from mpmath import mp, mpf, cos, sin, pi, quad, sqrt, findroot, diff

mp.dps = 40
Q = lambda s: mpf(Fr(s).numerator) / Fr(s).denominator


def Iint(a, b, u, lo, hi, kind):
    """int_lo^hi f(a x) f(b (x+u)) dx with f = cos ('c') or sin ('s')."""
    def prim(x):
        s = 1 if kind == 'c' else -1
        out = mpf(0)
        for sign, w, ph in ((1, a - b, -b * u), (s, a + b, b * u)):
            out += sign * cos(ph) * x / 2 if w == 0 else sign * sin(w * x + ph) / (2 * w)
        return out
    return prim(hi) - prim(lo)


def make_F(evens, odds, t0):
    k2 = 1 / (2 * pi * t0) ** 2
    blocks = []
    for v in evens:
        blocks.append(([Q(x) for x in v], [(2 * k + 1) * pi for k in range(len(v))], 'c', 's'))
    for v in odds:
        blocks.append(([Q(x) for x in v], [(2 * k + 2) * pi for k in range(len(v))], 's', 'c'))

    def F(u):
        u = abs(u)
        if u >= 1:
            return mpf(0)
        lo, hi = mpf(-1) / 2, mpf(1) / 2 - u
        s = mpf(0)
        for c, om, kg, kd in blocks:
            for i, ci in enumerate(c):
                for j, cj in enumerate(c):
                    a, b = om[i], om[j]
                    s += ci * cj * (Iint(a, b, u, lo, hi, kg) - k2 * a * b * Iint(a, b, u, lo, hi, kd))
        return s
    return F, blocks


def stats(F):
    F0 = F(0)
    pts = [mpf(k) / 8 for k in range(9)]
    I = quad(lambda u: u * F(u) ** 2, pts) / F0 ** 2
    Fh0 = 2 * quad(F, pts) / F0
    return F0, I, Fh0


def P7(C, beta):
    return 1 / (1 + C / (4 * beta ** 2))


def P17(t0, beta, I, Fh0):
    n = 1 - t0 * Fh0 / (2 * beta)
    return n ** 2 / (1 - t0 * Fh0 / beta + 4 * (t0 / beta) ** 2 * I), n


def zhao7(beta):
    b = mpf(beta)
    f = lambda al: (al + 1) / (al - 1) * (6 * al ** 2 + pi ** 2 - 3) / (12 * pi ** 2)
    a0 = findroot(lambda al: diff(f, al), 1.8652)
    b0 = sqrt((a0 + 1) / (a0 - 1)) / 2
    if b >= b0:
        return 1 / (1 + f(a0) / (4 * b ** 2))
    return 1 / (1 + (3 + pi ** 2 + 72 * b ** 2 - 8 * pi ** 2 * b ** 2 + 48 * b ** 4 + 16 * pi ** 2 * b ** 4) / (12 * pi ** 2 * (4 * b ** 2 - 1) ** 2))


def zhao17(beta, n=4000):
    b = mpf(beta); best = mpf(0)
    for i in range(1, n):
        al = 1 + mpf(i) / n * 30
        r = sqrt((al + 1) / (al - 1))
        if r >= 2 * b or r * (al + 1) >= pi ** 2 * b:
            continue
        x = r * (al + 1) / (pi ** 2 * b)
        v = (1 - x) ** 2 / (1 - 2 * x + (6 * al ** 2 + pi ** 2 - 3) * (al + 1) / (24 * pi ** 2 * b ** 2 * (al - 1)))
        best = max(best, v)
    return best


if __name__ == '__main__':
    # calibration on Zhao's own F^alpha
    al = mpf('1.8652'); t0a = sqrt((al + 1) / (al - 1)) / 2
    Fa = lambda x: ((1 - abs(x)) * cos(pi * x) + al / pi * sin(pi * abs(x))) if abs(x) < 1 else mpf(0)
    F0, I, Fh0 = stats(Fa)
    fa = (al + 1) / (al - 1) * (6 * al ** 2 + pi ** 2 - 3) / (12 * pi ** 2)
    print('calib Thm7: 8 t0^2 I =', mp.nstr(8 * t0a ** 2 * I, 15), ' f(alpha) =', mp.nstr(fa, 15))
    bb = mpf('1.3'); r = 2 * t0a; x = r * (al + 1) / (pi ** 2 * bb)
    z = (1 - x) ** 2 / (1 - 2 * x + (6 * al ** 2 + pi ** 2 - 3) * (al + 1) / (24 * pi ** 2 * bb ** 2 * (al - 1)))
    print('calib Thm17 (beta 1.3): mine', mp.nstr(P17(t0a, bb, I, Fh0)[0], 15), ' (36) =', mp.nstr(z, 15))
    d = json.load(open(sys.argv[1]))
    for c, v in zip(d['certificates'], d['verifications']):
        t0, beta = Q(c['t0']), Q(c['beta'])
        F, _ = make_F(c['even_factors'], c['odd_factors'], t0)
        F0, I, Fh0 = stats(F)
        C = 8 * t0 ** 2 * I
        if c['theorem'] == 'thm7':
            p = P7(C, beta); z = zhao7(beta); extra = ''
            okC = C <= Q(c['C_cert'])
        else:
            p, n = P17(t0, beta, I, Fh0); z = zhao17(beta); extra = f' num={mp.nstr(n, 6)}'
            okC = True
        okP = p >= Q(c['P_cert'])
        print(f"{c['tag']:22s} t0={c['t0']:>16s} F0={mp.nstr(F0, 8)} C={mp.nstr(C, 12)} (cert {float(Q(c['C_cert'])):.5f} {okC}) "
              f"P={mp.nstr(p, 10)} (cert {float(Q(c['P_cert'])):.5f} {okP}) Zhao={mp.nstr(z, 7)} Fh0={mp.nstr(Fh0, 8)}{extra}", flush=True)
