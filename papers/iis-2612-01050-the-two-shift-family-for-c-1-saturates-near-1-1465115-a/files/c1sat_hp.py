# high-precision orthonormal basis for the two-shift family, then convex solve in that basis
import numpy as np, cvxpy as cp, time, sys, json
from flint import arb, acb, arb_mat, ctx, fmpq
from fractions import Fraction
from math import lgamma, factorial
ctx.prec = 640
def zgrid():
    z = [Fraction(j, 256) for j in range(0, 16*256)] + [Fraction(j, 64) for j in range(16*64, 64*64+1)]
    zf = np.array([float(t) for t in z]); w = np.zeros(len(z)); d = np.diff(zf); w[:-1] += d/2; w[1:] += d/2
    return z, zf, w
def build(scale_s, c_s, n):
    """rows: sqrt(w/pi)*[Re H_k ; Im H_k] per basis column; returns arb_mat M (2*nz x 2*len(n))"""
    s = arb(scale_s); c = arb(c_s); kap = c / s
    z, zf, w = zgrid()
    rows_re, rows_im = [], []
    for zi, wi in zip(z, w):
        zz = arb(fmpq(zi.numerator, zi.denominator))
        v = 1 / (1 + acb(0, 1) * zz) ** 2
        e = (acb(0, -1) * kap * zz).exp()
        sq = arb(wi / np.pi).sqrt() if wi > 0 else arb(0)
        vp = v ** int(n[0]); cols = []
        for k in range(len(n)):
            cols.append(vp); vp = vp * v
        cols = cols + [cc * e for cc in cols]
        rows_re.append([cc.real * sq for cc in cols]); rows_im.append([cc.imag * sq for cc in cols])
    return arb_mat(rows_re + rows_im)
def basis(M):
    G = M.transpose() * M
    G = arb_mat([[G[i,j].mid() for j in range(G.ncols())] for i in range(G.nrows())])
    p = G.nrows()
    # Cholesky in arb (manual)
    Lc = [[arb(0)]*p for _ in range(p)]
    for i in range(p):
        for j in range(i+1):
            ssum = G[i, j] - sum((Lc[i][k]*Lc[j][k] for k in range(j)), arb(0))
            ssum = ssum.mid()
            if i == j: Lc[i][j] = ssum.sqrt().mid()
            else: Lc[i][j] = (ssum / Lc[j][j]).mid()
    Lm = arb_mat(Lc)
    # T = Lm^{-T}: back substitution with midpoints
    p=Lm.nrows(); Inv=[[arb(0)]*p for _ in range(p)]
    for col in range(p):
        for i in range(p):
            ssum=(arb(1) if i==col else arb(0)) - sum((Lc[i][k]*Inv[k][col] for k in range(i)), arb(0))
            Inv[i][col]=(ssum/Lc[i][i]).mid()
    T = arb_mat(Inv).transpose()
    return T
def tofloat(Mat):
    return np.array([[float(Mat[i, j].mid()) for j in range(Mat.ncols())] for i in range(Mat.nrows())])

def ymat(scale_s, c_s, n, step=Fraction(1,256)):
    s = arb(scale_s); c = arb(c_s); U = c / s
    Uf = float(U.mid()); us = [arb(fmpq(j*step.numerator, step.denominator)) for j in range(int(Uf/float(step))+1)] + [U]
    uf = np.array([float(x.mid()) for x in us]); wu = np.zeros(len(uf)); d = np.diff(uf); wu[:-1] += d/2; wu[1:] += d/2
    rows = []
    for x in us:
        row = []
        for k in n:
            row.append(x ** int(2*k-1) / arb(factorial(int(2*k-1))))
        rows.append(row)
    return arb_mat(rows), uf, wu
def linvec(scale_s, c_s, n):
    s = arb(scale_s); c = arb(c_s)
    return arb_mat([[2*s*c.exp()/(1+s)**int(2*k) for k in n] + [2*s/(1+s)**int(2*k) for k in n]])

def setup(scale_s, c_s, n):
    M = build(scale_s, c_s, n); T = basis(M)
    B = tofloat(M*T)
    _, zf, wz = zgrid()
    sq = np.sqrt(wz/np.pi); nz = len(zf)
    Y, uf, wu = ymat(scale_s, c_s, n)
    p = len(n)
    TL = arb_mat([[T[i, j] for j in range(T.ncols())] for i in range(p)])
    YT = tofloat(Y*TL)
    lT = tofloat(linvec(scale_s, c_s, n)*T)[0]
    return dict(T=T, Bre=B[:nz], Bim=B[nz:], sq=sq, YT=YT, uf=uf, wu=wu, lT=lT, n=n, scale=scale_s, c=c_s)

def solve(S, verbose=False):
    s = float(arb(S['scale']).mid()); c = float(arb(S['c']).mid())
    p2 = S['Bre'].shape[1]
    w = cp.Variable(p2); t = cp.Variable(len(S['uf']))
    keep = S['sq'] > 0
    Dexpr = S['sq'][keep] @ cp.norm(cp.vstack([S['Bre'][keep]@w, S['Bim'][keep]@w]), 2, axis=0)
    pen = 4*s*np.exp(c)*np.exp(-(1+s)*S['uf'])*S['wu']
    ew = np.exp(-(1+s)*S['uf'])
    N = S['lT']@w - (pen/ew)@t
    prob = cp.Problem(cp.Maximize(N), [t >= (ew[:,None]*S['YT'])@w, t >= 0, Dexpr <= 1])
    prob.solve(solver='CLARABEL', verbose=verbose, max_iter=300)
    return prob.value, np.asarray(w.value), prob.status

def coeffs(S, w, maxabs=1e4):
    """exact x = T w (w rounded to doubles), rescaled so max|x| = maxabs; returns decimal strings (30 places)"""
    T = S['T']; p2 = T.nrows()
    wv = arb_mat([[arb(float(x))] for x in w])
    x = T*wv
    xs = [x[i, 0] for i in range(p2)]
    mx = max(abs(float(v.mid())) for v in xs)
    f = arb(maxabs) / arb(mx)
    out = []
    for v in xs:
        q = (v*f).mid()
        out.append(q.str(40, radius=False, more=True))
    return out

def ND_hp(scale_s, c_s, L, R):
    """same discretization as fe.ND but in 320-bit arithmetic (trapezoid on z in [0,64] step 1/256,1/64 + tail; u step 1/4096)"""
    from flint import ctx as cx
    old = cx.prec; cx.prec = 320
    s = arb(scale_s); c = arb(c_s); kap = c/s
    Lb = [arb(x) for x in L]; Rb = [arb(x) for x in R]
    def pol(cs, x):
        o = cs[-1]
        for b in reversed(cs[:-1]): o = o*x + b
        return o
    full = sum((2*s*c.exp()*b/(1+s)**(2*k) for k, b in enumerate(Lb, 1)), arb(0)) + sum((2*s*b/(1+s)**(2*k) for k, b in enumerate(Rb, 1)), arb(0))
    U = c/s; nu = 4096*int(float(U.mid())+1); h = U/nu
    cl = [b/arb(factorial(2*k-1)) for k, b in enumerate(Lb, 1)]
    tot = arb(0)
    for j in range(nu+1):
        u = h*j; y = u*pol(cl, u*u)
        f = (-(1+s)*u).exp()*2*(y if y > 0 else arb(0))
        tot += f/2 if j in (0, nu) else f
    N = full - 2*s*c.exp()*tot*h
    z, zf, wz = zgrid(); D = arb(0)
    for zi, wi in zip(z, wz):
        zz = arb(fmpq(zi.numerator, zi.denominator)); v = 1/(1+acb(0,1)*zz)**2
        H = v*(pol(Lb, v) + (acb(0,-1)*kap*zz).exp()*pol(Rb, v))
        D += abs(H)*arb(wi)
    D = (D + sum((abs(b)/((2*k-1)*arb(64)**(2*k-1)) for row in (Lb, Rb) for k, b in enumerate(row, 1)), arb(0)))/arb.pi()
    cx.prec = old
    return float(N.mid()), float(D.mid()), float((N/D).mid())
