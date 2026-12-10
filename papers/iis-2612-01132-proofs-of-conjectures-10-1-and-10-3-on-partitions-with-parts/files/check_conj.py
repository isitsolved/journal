#!/usr/bin/env python3
import sys, pickle
N = int(sys.argv[1]); F = pickle.load(open(f'counts_{N}.pkl', 'rb'))
qE_bw, qE_A = F[('od', 'eu', 1)]          # q^{eu}_{od}
qO_bw, qO_A = F[('ed', 'ou', 1)]          # q^{ou}_{ed}
qeuod = F[('eu', 'od', 1)][1]             # q^{od}_{eu} (same both conv.)
pOUED_bw = F[('ou', 'ed', 0)][0]          # p^{ed}_{ou}
pEDOU_bw = F[('ed', 'ou', 0)][0]          # p^{ou}_{ed}
fails = {}
def rec(name, n):
    fails.setdefault(name, []).append(n)
for n in range(1, N + 1):
    if n % 2 == 0 and n > 6 and not (qE_bw[n] > qO_bw[n]): rec('10.1 BW even n>6: q^eu_od > q^ou_ed', n)
    if n % 2 == 1 and n > 15 and not (qO_A[n] > qE_A[n]): rec('10.1 A odd n>15: q^ou_ed > q^eu_od', n)
    if n % 2 == 0 and n >= 2 and not (qeuod[n] > 5 * qE_A[n]): rec('10.3 A even: q^od_eu > 5 q^eu_od', n)
    if (n == 23 or n >= 25) and not (pOUED_bw[n] > 2 * pEDOU_bw[n]): rec('10.3 BW: p^ed_ou > 2 p^ou_ed', n)
    if n % 2 == 1 and n > 7 and not (qO_bw[n] > qE_bw[n]): rec('Thm 1.12 (proved) sanity', n)
for k, v in fails.items(): print('FAIL', k, v[:20], '... count', len(v))
if not fails: print(f'all conjectures 10.1 and 10.3 hold for n <= {N}')
n = N if N % 2 == 0 else N - 1
print('even n=%d: q^eu_od(BW)-q^ou_ed(BW) digits %d, ratio %.6f' % (n, len(str(qE_bw[n])), qE_bw[n] / qO_bw[n]))
