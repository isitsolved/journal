"""Matrices T for the tests at each even overlap k = |A intersect T(A)| (IIS-Q-0003).

usage: python3 -I work/capset/q0003/q3_target.py LAYER SEED NCLIMB STEPS MAXPERK OUT
The script builds the cap from the construction.  It writes lines "k MATRIX" (36 digits, row by row).
Each climb starts at a random invertible matrix (one half of the climbs) or at a random signed
permutation matrix with overlap 32 or 48 (one quarter each).  A step adds a row, or its double, to a
different row, so the matrix stays invertible.  The script accepts a step when the overlap does not
decrease.  It writes the matrix of each accepted step that has a new overlap, up to MAXPERK lines for
one k.  The output gives matrices for the tests of q3_check at each even k.  It proves nothing.
"""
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


# RT[t][p] is the product of the row t and the point p, modulo 3.
RT = []
for t in range(729):
    d = digits(t)
    RT.append([sum(d[i] * ((p // PW[i]) % 3) for i in range(6)) % 3 for p in range(729)])

layer, seed, nclimb, steps, maxperk, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
rng = random.Random(seed)
A = cap(layer)
inA = [False] * 729
for v in A:
    inA[v] = True


def overlap(rows):
    """rows is a list of the six rows, as numbers 0 to 728"""
    r0, r1, r2, r3, r4, r5 = (RT[t] for t in rows)
    k = 0
    for p in A:
        if inA[r0[p] + 3 * r1[p] + 9 * r2[p] + 27 * r3[p] + 81 * r4[p] + 243 * r5[p]]:
            k += 1
    return k


def monomial(kwant):
    """a random signed permutation matrix with overlap kwant, as six row numbers"""
    while True:
        perm = list(range(6))
        rng.shuffle(perm)
        sgn = [rng.choice((1, 2)) for _ in range(6)]
        rows = [PW[perm[i]] * sgn[i] for i in range(6)]
        if overlap(rows) == kwant:
            return rows


count = {}
with open(out, "w") as f:
    for _ in range(nclimb):
        u = rng.random()
        if u < 0.5:
            while True:
                rows = [rng.randrange(729) for _ in range(6)]
                # Gaussian elimination on the digits
                m = [digits(t) for t in rows]
                r = 0
                for c in range(6):
                    p = next((i for i in range(r, 6) if m[i][c]), None)
                    if p is None:
                        continue
                    m[r], m[p] = m[p], m[r]
                    inv = 1 if m[r][c] == 1 else 2
                    m[r] = [(x * inv) % 3 for x in m[r]]
                    for i in range(6):
                        if i != r and m[i][c]:
                            g = m[i][c]
                            m[i] = [(m[i][j] - g * m[r][j]) % 3 for j in range(6)]
                    r += 1
                if r == 6:
                    break
        else:
            rows = monomial(32 if u < 0.75 else 48)
        k = overlap(rows)
        d = [digits(t) for t in rows]

        def record(knew, dmat):
            if count.get(knew, 0) < maxperk:
                count[knew] = count.get(knew, 0) + 1
                f.write("%d %s\n" % (knew, "".join(str(x) for row in dmat for x in row)))

        record(k, d)
        for _s in range(steps):
            r, c = rng.sample(range(6), 2)
            g = rng.choice((1, 2))
            new = [(d[r][j] + g * d[c][j]) % 3 for j in range(6)]
            rows2 = list(rows)
            rows2[r] = sum(new[i] * PW[i] for i in range(6))
            k2 = overlap(rows2)
            if k2 >= k:
                rows = rows2
                d[r] = new
                if k2 > k:
                    record(k2, d)
                k = k2
    print("lines for each k: " + " ".join("%d:%d" % kv for kv in sorted(count.items())))
