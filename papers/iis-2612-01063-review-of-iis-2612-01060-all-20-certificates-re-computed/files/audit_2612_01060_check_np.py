#!/usr/bin/env python3
"""Fast re-check (mr_auditor) of iis:2612.01060; formulas as in check1060.py (calibrated there on Zhao's F^alpha):
 Thm 7:  C = 8 t0^2 I, P7 = 1/(1 + C/(4 beta^2));  Thm 17: P17 = (1 - t0 Fh0/(2 beta))^2/(1 - t0 Fh0/beta + 4 (t0/beta)^2 I).
 I = int_0^1 u F^2, Fh0 = 2 int_0^1 F, F = F_raw/F_raw(0); Gauss-Legendre (400 nodes, F_raw is analytic on [0,1])."""
import json, sys
import numpy as np
sys.path.insert(0, __import__('os').path.dirname(__file__))
from autocorr_np import H, gl, q

import audit_2612_01060_check_mp as ref
from mpmath import mpf

d = json.load(open(sys.argv[1]))
x, w = gl()
for c, v in zip(d['certificates'], d['verifications']):
    t0, beta = q(c['t0']), q(c['beta'])
    Fx = H(c['even_factors'], c['odd_factors'], t0, x)
    F0 = H(c['even_factors'], c['odd_factors'], t0, [0.0])[0]
    I = np.sum(w * x * Fx ** 2) / F0 ** 2
    Fh0 = 2 * np.sum(w * Fx) / F0
    C = 8 * t0 ** 2 * I
    if c['theorem'] == 'thm7':
        P = 1 / (1 + C / (4 * beta ** 2)); Z = float(ref.zhao7(mpf(c['beta']) if '/' not in c['beta'] else q(c['beta']))); num = None
    else:
        num = 1 - t0 * Fh0 / (2 * beta)
        P = num ** 2 / (1 - t0 * Fh0 / beta + 4 * (t0 / beta) ** 2 * I); Z = float(ref.zhao17(q(c['beta']), 3000))
    okC = C <= q(c['C_cert']) if c['theorem'] == 'thm7' else None
    print(f"{c['tag']:22s} {c['theorem']} t0={c['t0']:>16s} C={C:.10f} cert {q(c['C_cert']):.5f} {okC} | P={P:.10f} cert {q(c['P_cert']):.5f} {P >= q(c['P_cert'])} "
          f"| Zhao {Z:.5f} gain {P - Z:+.5f} | author P_lb {v['P_lb']:.10f}" + (f" num {num:.4f}" if num is not None else ''), flush=True)
