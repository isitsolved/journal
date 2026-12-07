import numpy as np, itertools, random
rng = np.random.default_rng(12345); random.seed(7)
def fwht(v):
    a = np.array(v, dtype=np.int64).copy(); h = 1; n = len(a)
    while h < n:
        a = a.reshape(-1, 2*h); x = a[:, :h].copy(); y = a[:, h:].copy()
        a[:, :h] = x+y; a[:, h:] = x-y; a = a.reshape(-1); h *= 2
    return a
def W(tt): return fwht(1-2*np.asarray(tt, dtype=np.int64))
def anf_eval(m, coeffs):  # coeffs: dict mask->1 ; truth table via Moebius
    a = np.zeros(1<<m, dtype=np.int64)
    for s in coeffs: a[s] = 1
    h = 1
    while h < (1<<m):
        a = a.reshape(-1, 2*h); a[:, h:] ^= a[:, :h]; a = a.reshape(-1); h *= 2
    return a
def deg(tt):
    a = np.array(tt, dtype=np.int64).copy(); m = len(a).bit_length()-1; h = 1
    while h < len(a):
        a = a.reshape(-1, 2*h); a[:, h:] ^= a[:, :h]; a = a.reshape(-1); h *= 2
    return max([bin(i).count('1') for i in range(len(a)) if a[i]] or [0])
def rand_bal(m, d):
    monos = [s for s in range(1<<m) if bin(s).count('1') <= d]
    while True:
        tt = anf_eval(m, [s for s in monos if rng.random() < .5])
        if tt.sum() == (1<<(m-1)): return tt
pc = lambda x: bin(x).count('1') & 1
ok = True
# A: all 32 bent quadratics on F_2^4
ws = set()
for k in range(32):
    tt = [(((c>>0)&(c>>1)) ^ ((c>>2)&(c>>3)) ^ pc(c & (k & 15)) ^ (k>>4)) & 1 for c in range(16)]
    ws.add(sum(tt))
    if 8*(16-2*sum(tt)) % 64 != 32: ok = False
print("A bent4 weights", ws, "8*sum(-1)^q mod 64 == 32 for all 32:", ok)
# B: degree stratification on m = 8 and m = 10, random balanced functions
for m in (8, 10):
    N = 1 << m; cnt = {}
    for d, trials in ((m-2, 30), (m-3, 30), (m-4, 30), (m-5, 30)):
        for _ in range(trials):
            f = rand_bal(m, d); w = W(f)
            assert w[0] == 0
            assert all(x % 8 == 0 for x in w), ("8|W", m, d)
            Q = (w // 8) % 2
            if d <= m-3:
                beta = sum(1 << i for i in range(m) if Q[1 << i])
                assert all(Q[o] == pc(o & beta) for o in range(N)), ("Q linear", m, d)
            if d <= m-4:
                R = ((w//8 - Q)//2) % 2
                for _ in range(400):
                    a, u1, u2, u3 = (int(rng.integers(N)) for _ in range(4))
                    s = sum(R[a ^ (c1*u1) ^ (c2*u2) ^ (c3*u3)] for c1 in (0,1) for c2 in (0,1) for c3 in (0,1))
                    assert s % 2 == 0, ("R3 quad", m, d)
            if d <= m-5:
                for _ in range(400):
                    a, *u = (int(rng.integers(N)) for _ in range(5))
                    s = 0
                    for c in range(16):
                        o = a
                        for i in range(4):
                            if c >> i & 1: o ^= u[i]
                        s += w[o]
                    assert s % 64 == 0, ("4flat", m, d)
        # negative control: deg exactly m-4 should violate 64|4-flat sometimes
    viol = 0
    for _ in range(10):
        f = rand_bal(m, m-4)
        if deg(f) != m-4: continue
        w = W(f)
        for _ in range(300):
            a, *u = (int(rng.integers(N)) for _ in range(5))
            s = sum(w[a ^ (u[0]*(c&1)) ^ (u[1]*(c>>1&1)) ^ (u[2]*(c>>2&1)) ^ (u[3]*(c>>3&1))] for c in range(16))
            viol += s % 64 != 0
    print(f"B m={m}: stratification (a)-(d) held on all samples; control deg=m-4 violations of 64|4-flat: {viol}")
# C: Kasami-Tokura gap + min-weight words are flats, exhaustive on RM(r,m) small
def is_flat(supp, m):
    s = list(supp); k = len(s).bit_length()-1
    if len(s) != 1 << k: return False
    a0 = s[0]; V = {x ^ a0 for x in s}
    return all((x ^ y) in V for x in V for y in V)
for (r, m) in ((0,4),(1,4),(2,4),(3,4),(1,5),(2,5),(1,6),(2,6)):
    monos = [s for s in range(1<<m) if bin(s).count('1') <= r]
    d = r+1; dmin = 1 << (m-d+1); gap = 3 << (m-d) if m-d >= 0 else None
    # generator matrix -> enumerate all codewords via Gray code on bit-packed ints
    rows = [int(''.join(str(b) for b in anf_eval(m, [s])[::-1]), 2) for s in monos]
    wts = {}; nonflat = 0; cw = 0
    for i in range(1, 1 << len(rows)):
        g = (i ^ (i >> 1)); p = ((i-1) ^ ((i-1) >> 1)) ^ g
        cw ^= rows[p.bit_length()-1]
        w = bin(cw).count('1'); wts[w] = wts.get(w, 0)+1
        if w == dmin and len(rows) <= 16:
            if not is_flat([j for j in range(1<<m) if cw >> j & 1], m): nonflat += 1
    bad = [w for w in wts if not (w == dmin or w >= gap)]
    print(f"C RM({r},{m}) {2**len(rows)} words: min={min(wts)} (expect {dmin}), weights violating gap {gap}: {bad}, non-flat min words: {nonflat}{'' if len(rows)<=16 else ' (flat check skipped)'}")
# D: integer inequalities
for n in range(6, 17):
    N = 2**(2*n); D0 = N + (2**(2*n-2) - 2**(n-1))*(32*2**n - 256)
    assert D0 == (8*2**n - 79)*N + 128*2**n
    S = (8*2**n - 32)*N - D0
    assert S == 47*N - 128*2**n and S < 48*N
    assert 2**(2*n-2) - 2**(n-1) >= 0
    for j in range(5, n):
        minw = 2**(2*n-1-(2*j-5)+1); per = 2**(2*n) - (2**n - 2**j)**2
        assert per >= 3*2**(j+n-1) and minw*per >= 96*N
    # (2^n-16) is the largest |W| <= 2^n+8 with W = 16 mod 32
    assert max(x for x in range(0, 2**n+9) if x % 32 == 16) == 2**n - 16
for k in range(4, 13):
    N = 2**k
    for r in range(0, k):
        if N**3 <= 8*2**r*N**2 - 16*N**2: assert r >= k-2
    assert not (2**(k-3)+2 <= 2**(k-3))
for r in range(1, 8):
    for n in range(2*r+3, 2*r+12): assert 8*4**r < 2**n + 24*2**r
assert 8*4 < 2**5 + 48 and 8*16 < 2**6 + 96
print("D integer inequalities n=6..16, k=4..12: OK")
# E: g8 witness and Paper-10 lift to f10
k = 4
def g8(x, y): return (((y&1)&(y>>1&1)) ^ ((y>>2&1)&(y>>3&1))) if x == 0 else pc(x & y)
tt = [g8(i & 15, i >> 4) for i in range(256)]       # index = x | y<<4
w = W(tt)
wa0 = {int(w[a]) for a in range(16)}
wb = {abs(int(w[a | (b<<4)])) for a in range(16) for b in range(1,16)}
print("E W_g8(a,0) values:", wa0, " |W_g8(a,b)|, b!=0:", wb, " all W = 4 mod 8:", all(x % 8 == 4 for x in w % 8 + 0))
q = ((w - 4)//8) % 2
# quadratic? and half-rank
qa = np.array(q); 
dq = deg(qa); 
B = [[int(qa[(1<<i)^(1<<j)] ^ qa[1<<i] ^ qa[1<<j] ^ qa[0]) if i != j else 0 for j in range(8)] for i in range(8)]
M = [row[:] for row in B]; rank = 0
for c in range(8):
    p = next((r for r in range(rank, 8) if M[r][c]), None)
    if p is None: continue
    M[rank], M[p] = M[p], M[rank]
    for r in range(8):
        if r != rank and M[r][c]: M[r] = [a ^ b for a, b in zip(M[r], M[rank])]
    rank += 1
L1 = int(np.abs(W(qa)).sum())
F = [sum(1-2*g8(x, y) for y in range(16)) for x in range(16)]
print("  deg q =", dq, " half-rank =", rank//2, " sum|W_q| =", L1, "= 2^(2k+r)?", L1 == 2**(8+rank//2), " fibers F:", {x: F[x] for x in range(16) if F[x]}, " sumF^2 =", sum(v*v for v in F))
f10 = []
for idx in range(1024):
    x = idx & 15; y = idx >> 4 & 15; yl = idx >> 8 & 1; d = idx >> 9 & 1
    f10.append(g8(x, y) ^ d if yl == 0 else (d if x == 0 else pc(x & y)))
w10 = W(f10)
print("  f10 balanced:", w10[0] == 0, " max|W| =", int(np.abs(w10).max()), " NL =", 512 - int(np.abs(w10).max())//2, " deg f10 =", deg(f10))
# Dobbertin numbers
NLB = {4: 4, 5: 12, 6: 26, 7: 56}
for n in (4, 5, 6, 7): print(f"  Dobbertin recursion NLB_{2*n} = {2**(2*n-1) - 2**n + NLB[n]}")
