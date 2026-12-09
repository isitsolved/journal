#!/usr/bin/env python3
"""Fast float64 evaluation (mr_auditor) of  H(u) = sum_r [(g_r*g_r~)(u) - (2 pi s)^-2 (g_r'*g_r'~)(u)],  u in [0,1],
g_r = sum_k a_k cos((2k-1) pi x) (even blocks) or sum_k b_k sin(2k pi x) (odd blocks) on [-1/2,1/2].
Closed form of int_{-1/2}^{1/2-u} f(a x) f(b(x+u)) dx; Gram matrix M = sum_r c_r c_r^T per block.
Used for iis:2612.01060 (s = t0) and iis:2612.01061 (s = lambda)."""
import numpy as np
from fractions import Fraction as Fr


def q(s):
    return float(Fr(s))


def _I(a, b, u, kind):
    lo, hi = -0.5, 0.5 - u
    sg = 1.0 if kind == 'c' else -1.0
    out = 0.0
    for sign, w, ph in ((1.0, a - b, -b * u), (sg, a + b, b * u)):
        wz = (w == 0)
        ws = np.where(wz, 1.0, w)
        val = np.where(wz, np.cos(ph) * (hi - lo) / 2, (np.sin(ws * hi + ph) - np.sin(ws * lo + ph)) / (2 * ws))
        out = out + sign * val
    return out


def H(evens, odds, s, u):
    u = np.asarray(u, float)[None, None, :]
    k2 = 1.0 / (2 * np.pi * s) ** 2
    tot = np.zeros(u.shape[-1])
    for blocks, omf, kg, kd in ((evens, lambda k: (2 * k + 1) * np.pi, 'c', 's'), (odds, lambda k: (2 * k + 2) * np.pi, 's', 'c')):
        if not blocks:
            continue
        n = max(len(v) for v in blocks)
        C = np.zeros((len(blocks), n))
        for i, v in enumerate(blocks):
            C[i, :len(v)] = [q(x) for x in v]
        M = C.T @ C
        om = omf(np.arange(n))
        a = om[:, None, None]; b = om[None, :, None]
        K = _I(a, b, u, kg) - k2 * a * b * _I(a, b, u, kd)
        tot += np.einsum('ij,ijm->m', M, K)
    return tot


def gl(n=400):
    x, w = np.polynomial.legendre.leggauss(n)
    return (x + 1) / 2, w / 2
