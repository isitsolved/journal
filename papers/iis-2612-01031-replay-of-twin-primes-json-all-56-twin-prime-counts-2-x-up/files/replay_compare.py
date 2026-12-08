# Compare isitsolved prime-counting, prime-gaps, twin-primes datasets with sieve output (sieve.c)
import json, math
from mpmath import mp, li, quad, log, mpf
mp.dps = 30
cnt = {int(a): (int(b), int(c)) for a, b, c in (l.split() for l in open('counts_out.txt'))}
gaps = [(int(a), int(b)) for a, b in (l.split() for l in open('gaps_out.txt'))]

pc = json.load(open('prime-counting.json'))['points']
bad_pi = [p for p in pc if cnt[p['x']][0] != p['pi']]
bad_li = [p for p in pc if abs(float(li(p['x'])) - p['li']) > 0.0015 * max(1, 1)]
bad_xl = [p for p in pc if abs(p['x'] / math.log(p['x']) - p['xlog']) > 0.0015]
print(f"prime-counting: {len(pc)} points | pi mismatches {len(bad_pi)} | li mismatches {len(bad_li)} | x/log x mismatches {len(bad_xl)}")
for p in (bad_pi + bad_li + bad_xl)[:5]: print('   ', p, cnt[p['x']][0], float(li(p['x'])), p['x']/math.log(p['x']))

tp = json.load(open('twin-primes.json')); C2 = tp['C2']
c2 = mp.mpf(1)
# twin prime constant check: prod_{p>2} (1 - 1/(p-1)^2), from our own primes up to 1e7 via simple sieve
import numpy as np
M = 10**7; s = np.ones(M+1, bool); s[:2] = False
for i in range(2, int(M**0.5)+1):
    if s[i]: s[i*i::i] = False
pr = np.nonzero(s)[0][1:].astype(np.float64)
c2_est = float(np.exp(np.sum(np.log1p(-1.0/(pr-1)**2))))
print(f"C2 given {C2!r} | own product over odd p < 1e7: {c2_est:.12f} (tail error ~1e-8)")
def hl(x, lo):  # 2*C2 * integral_lo^x dt/log^2 t
    return float(2*C2*quad(lambda t: 1/log(t)**2, [lo, x]))
bad_pi2 = [p for p in tp['points'] if cnt[p['x']][1] != p['pi2']]
conv = {}
for lo in (2,):
    conv[lo] = sum(abs(hl(p['x'], lo) - p['hl']) <= 0.015 for p in tp['points'])
print(f"twin-primes: {len(tp['points'])} points | pi2 mismatches {len(bad_pi2)} | hl matches with 2*C2*int_2^x dt/log^2 t: {conv[2]}/{len(tp['points'])}")
for p in bad_pi2[:5]: print('   ', p, cnt[p['x']][1])
if conv[2] < len(tp['points']):
    for p in tp['points'][:6]: print('    hl', p['x'], p['hl'], hl(p['x'], 2))

pg = json.load(open('prime-gaps.json'))['records']
mine = [(p, g) for p, g in gaps]
theirs = [(r['p'], r['gap']) for r in pg]
merit_bad = [r for r in pg if abs(r['gap']/math.log(r['p']) - r['merit']) > 0.00015]
print(f"prime-gaps: {len(theirs)} records given, {len(mine)} computed | identical lists: {mine == theirs} | merit mismatches {len(merit_bad)}")
if mine != theirs:
    print('   only mine:', [m for m in mine if m not in theirs][:5], ' only theirs:', [t for t in theirs if t not in mine][:5])
