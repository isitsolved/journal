"""Selects the matrices for the tests of q3_check at each even overlap (IIS-Q-0003).

usage: python3 -I work/capset/q0003/q3_target_select.py LAYER PERK TARGET_DIR OUT_FILE
The script reads the files TARGET_DIR/target_LAYER_S*.txt of q3_target.py.  It sorts the lines by the
sha256 of the line.  This order depends on the files only.  It writes at most PERK matrices for each
even k from 26 to 64.  For each k in 48, 64 and 80 it adds random signed permutation matrices
(seed 20261128) until the set has PERK matrices.  It prints the count of the lines for each k.
"""
import glob
import hashlib
import random
import sys

DESIGN = {(0, 1, 2), (0, 1, 3), (0, 2, 4), (0, 3, 5), (0, 4, 5), (1, 2, 5), (1, 3, 4), (1, 4, 5), (2, 3, 4), (2, 3, 5)}
PW = [1, 3, 9, 27, 81, 243]


def digits(v):
    return [(v // PW[i]) % 3 for i in range(6)]


def cap(layer):
    pts = []
    for v in range(729):
        x = digits(v)
        support = tuple(i for i in range(6) if x[i])
        if len(support) == 6 and x.count(2) % 2 == 0:
            pts.append(v)
        elif len(support) == 3 and ((support in DESIGN) == (layer == 0)):
            pts.append(v)
    return pts


RT = [[sum(digits(t)[i] * ((p // PW[i]) % 3) for i in range(6)) % 3 for p in range(729)] for t in range(729)]
layer, perk, tdir, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
A = cap(layer)
inA = [False] * 729
for v in A:
    inA[v] = True


def overlap(rows):
    r0, r1, r2, r3, r4, r5 = (RT[t] for t in rows)
    return sum(1 for p in A if inA[r0[p] + 3 * r1[p] + 9 * r2[p] + 27 * r3[p] + 81 * r4[p] + 243 * r5[p]])


rng = random.Random(20261128)
mono = {k: [] for k in (48, 64, 80)}
while any(len(v) < perk for v in mono.values()):
    perm = list(range(6))
    rng.shuffle(perm)
    sgn = [rng.choice((1, 2)) for _ in range(6)]
    rows = [PW[perm[i]] * sgn[i] for i in range(6)]
    k = overlap(rows)
    if k in mono and len(mono[k]) < perk:
        mono[k].append("".join(str(x) for i in range(6) for x in digits(rows[i])))

lines = []
for name in sorted(glob.glob(tdir + "/target_L%d_S*.txt" % layer)):
    with open(name, encoding="utf-8") as f:
        lines += [ln.strip() for ln in f if ln.strip()]
lines = sorted(set(lines), key=lambda s: hashlib.sha256(s.encode()).hexdigest())
chosen = {k: [] for k in range(26, 65, 2)}
for ln in lines:
    k = int(ln.split()[0])
    if k in chosen and len(chosen[k]) < perk:
        chosen[k].append(ln.split()[1])
    if all(len(v) >= perk for kk, v in chosen.items() if kk not in mono):
        break
for k in mono:
    chosen.setdefault(k, [])
    chosen[k] += mono[k][: max(0, perk - len(chosen[k]))]
with open(out, "w", encoding="utf-8") as f:
    for k in sorted(chosen):
        for m in chosen[k]:
            f.write("%d %s\n" % (k, m))
print("layer %d: lines for each k: %s" % (layer, " ".join("%d:%d" % (k, len(chosen[k])) for k in sorted(chosen))))
