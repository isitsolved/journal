#!/usr/bin/env python3
"""Přesné počty rozkladů s částmi oddělenými paritou (Andrews), obě konvence, do N.
Rodina (lower=subscript, upper=superscript): každá dolní část < každá horní část.
DP přes velikosti částí vzestupně: dp0 = zatím jen dolní části (vč. prázdného), dp1 = už aspoň jedna horní část.
BW: zahrnuje čistě-dolní i čistě-horní; A: pro subscript ≠ eu vyloučí čistě-horní (dolní třída musí být neprázdná).
nonunit=True ⇒ zakázána část 1 (q-verze)."""
import sys, numpy as np

def mul_unres(a, j):              # a *= 1/(1-q^j), in place, sequential blocks
    N = len(a) - 1
    for s in range(j, N + 1, j):
        e = min(s + j, N + 1); a[s:e] += a[s - j:e - j]

def mul_dist(a, j):               # a *= (1+q^j)
    if j < len(a): a[j:] = a[j:] + a[:-j].copy()

def family(low, up, N, nonunit):
    """low/up like 'od','eu': parity letter + d/u. Returns (BW array, A array)."""
    lp, ld = low[0], low[1] == 'd'; upp, ud = up[0], up[1] == 'd'
    z = lambda: np.array([0] * (N + 1), dtype=object)
    dp0 = z(); dp0[0] = 1; dp1 = z(); pure_up = z(); pure_up[0] = 1
    for j in range(2 if nonunit else 1, N + 1):
        par = 'e' if j % 2 == 0 else 'o'
        if par == lp:
            (mul_dist if ld else mul_unres)(dp0, j)
        if par == upp:
            old = dp0 + dp1                      # (dp1 + dp0)·F − dp0
            new = old.copy(); (mul_dist if ud else mul_unres)(new, j)
            dp1 = new - dp0
            (mul_dist if ud else mul_unres)(pure_up, j)
    bw = dp0 + dp1; bw[0] = 0
    A = bw.copy()
    if low != 'eu':
        A = bw - pure_up; A[0] = 0
    return bw, A

if __name__ == '__main__':
    N = int(sys.argv[1])
    F = {}
    for low, up, nu in (('od', 'eu', 1), ('ed', 'ou', 1), ('eu', 'od', 1), ('eu', 'ou', 1), ('ed', 'od', 1), ('ou', 'ed', 0), ('ed', 'ou', 0)):
        F[(low, up, nu)] = family(low, up, N, bool(nu))
    import pickle; pickle.dump(F, open(f'counts_{N}.pkl', 'wb'))
    print('table1 check:')
    for key, name in ((('eu', 'ou', 1), 'q^ou_eu'), (('eu', 'od', 1), 'q^od_eu'), (('od', 'eu', 1), 'q^eu_od'), (('od', 'ed', 1), None)):
        if key in F: print(name, 'BW', list(F[key][0][1:9]), 'A', list(F[key][1][1:9]))
    E8 = F[('od', 'eu', 1)][0]; O8 = F[('ed', 'ou', 1)][0]
    print('q^eu_od(BW)(8),(9)=', E8[8], E8[9], ' q^ou_ed(BW)(8),(9)=', O8[8], O8[9])
    print('B_BW(n) n=6,8,9,11,13,15:', [O8[n] - E8[n] for n in (6, 8, 9, 11, 13, 15)])
