"""Rigorózní horní mez pro q^ou_ed(2m)/p(m) (domněnka 10.1 BW, arXiv:2611.38934). Viz DUKAZ_10_1.md."""
from mpmath import mp, mpf, pi, sqrt, exp, cos, log
mp.dps = 40
I3 = mpf("16.5")         # analyticky: Re s ≥ |s|/√2 ⇒ ∫(8x³+12x)e^{-x²/√2}dx = 8 + 6√2 < 16.5
def C_c(t):              # |c(e^{-τ})| ≤ C|τ| pro |θ|≤t, |τ|≤√2 t, s=τ/24
    S = sqrt(2)*t/24     # max |s|
    lin = 2*24 + 2*3 + 21*(2 + 41*S) + 23*I3   # f''≤82 ⇒ zbytek 41|s|²     # v jednotkách |s|
    return lin/24 * exp(sqrt(2)*t/24)            # |e^{τ/24}| ≤ e^{t/24}; |s|=|τ|/24
def bound(m):
    m = mpf(m); n = 2*m; t = pi/sqrt(12*n); A = pi**2/(12*t); mu0 = pi*sqrt(2*m/3)
    Rat = mpf('1.001')
    C = C_c(t)
    major = C/(2*pi*sqrt(2)) * Rat * exp(t/24) * t**2 * sqrt(2*pi/A) * (1 + 1/(2*A))      # × e^{mu0}
    Delta = mpf("0.24")/t   # analyticky (DUKAZ §3): Δ ≥ (1-t)³(1-t²/6)²/(4t) ≥ 0.24/t pro t ≤ 0.0105
    minor = (2 + exp(t/24)*sqrt(6*pi/t)) * Rat/sqrt(2) * exp(t/24) * exp(-Delta)          # × e^{mu0}
    S = major + minor
    qm = Rat/sqrt(2)*exp(pi*sqrt(m/3) - mu0)        # q(m)/e^{mu0} (sedlo pro (-x;x)), zanedbatelné
    pm = mpf('0.99')*sqrt(3)/(12*m)                 # p(m)/e^{mu0} dolní mez (Lehmer/DeSalvo–Pak, m ≥ 15001)
    return (qm/2 + S/2)/pm, C, major/S, Delta*t
for m in (15001, 20000, 50000, 10**5, 10**6, 10**8, 10**12):
    b, C, fr, Dt = bound(m)
    print(m, 'mez q^ou_ed/p(m) ≤', mp.nstr(b, 6), ' C=', mp.nstr(C, 5), ' podíl hlavního oblouku', mp.nstr(fr, 6), ' Δ·t', mp.nstr(Dt, 4))
