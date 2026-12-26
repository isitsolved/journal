#!/usr/bin/env python3
"""Full nonlinear ordered equations at epsilon=1/200, without a Taylor series.

Integer sine and cosine coefficients. No Fourier cutoff. A rounded trial vector
is validated by its exact residual on *all* modes and the bound in note.pdf.
"""
from collections import defaultdict
from fractions import Fraction as Q


M = 3002
S = 10**48                   # direction coefficients are integers / S
B = 6000*S                   # path coefficients are integers / B
steps = [(1000, 30), (3001, 30), (3002, 1)]  # increments are a / 6000
rho = Q(1, 200)


def require(condition, reason):
    if not condition:
        raise ArithmeticError(reason)


def plus(x, y, factor=1):
    r = dict(x)
    for k, a in y.items():
        r[k] = r.get(k, 0) + factor*a
    return {k: a for k, a in r.items() if a}


def cosines(x, y):
    # Both inputs in normalized sines. Output in ordinary cosines, including 0.
    r = defaultdict(int)
    for i, a in x.items():
        for j, b in y.items():
            r[abs(i-j)] += a*b
            r[i+j] -= a*b
    return {k: a for k, a in r.items() if a}


def twice_product(x, c):
    # Twice a normalized sine series times an ordinary cosine series.
    r = defaultdict(int)
    for i, a in x.items():
        for j, b in c.items():
            r[i+j] += a*b
            if i != j:
                r[abs(i-j)] += a*b if i > j else -a*b
    return {k: a for k, a in r.items() if a}


def nonlinear(f, g):
    ff, gg = cosines(f, f), cosines(g, g)
    return (twice_product(g, plus(gg, ff, -3)),
            twice_product(f, plus({k: 3*v for k, v in gg.items()}, ff, -1)))


def norm_numerator(field):
    return sum(max(M, k)*abs(v) for k, v in field.items())


def rounded(n, d):
    # This rounding is only a search aid. Certification uses exact differences.
    if d < 0:
        n, d = -n, -d
    return (n+d//2)//d


def evaluate(trial, low=1, high=None):
    f, g = {}, {}
    old = ({}, {})
    next_trial = []
    residual = 0
    for (m, a), (p, q) in zip(steps, trial, strict=True):
        require(m not in p and norm_numerator(p)+norm_numerator(q) <= S*M, "outside ball")
        f = plus(f, plus(p, {m: S}), a)
        g = plus(g, q, a)
        new = tuple({k: v for k, v in field.items() if k >= low and (high is None or k <= high)}
                    for field in nonlinear(f, g))
        # K = (N(z_new)-N(z_old))/(a/6000), with denominator B^3.
        require(6000 % a == 0, "inexact multiplier")
        K = [{k: v*(6000//a) for k, v in plus(r, s, -1).items()}
             for r, s in zip(new, old)]
        old = new
        shift = K[0].get(m, 0)
        updated = []
        error = 0
        for sign, w, part in [(-1, p, K[0]), (1, q, K[1])]:
            coeffs = {}
            for k in w.keys() | part.keys():
                d = m*m + sign*k*k
                if d == 0:
                    continue  # axial equation defines the multiplier
                n = shift*w.get(k, 0) - S*part.get(k, 0)
                value = rounded(n, d*B**3)
                if value:
                    coeffs[k] = value
                # Before rounding. Dropping 1/abs(d) enlarges this bound.
                error += max(M, k)*abs(n - d*B**3*w.get(k, 0))
            updated.append(coeffs)
        residual = max(residual, error)
        next_trial.append(tuple(updated))
    return next_trial, Q(residual, M*S*B**3), f, g


def energy_gap(f, g):
    def kin(x):
        return sum(k*k*v*v for k, v in x.items())
    axial = {m: a*S for m, a in steps}
    fg = cosines(f, g)
    diff = plus(cosines(g, g), cosines(f, f), -1)
    twice_integral = sum(v*diff.get(k, 0)*(1 if k else 2) for k, v in fg.items())
    return Q(kin(axial) + kin(g) - kin(f), 2*B**2) + Q(twice_integral, B**4)


cases = {"all": (1, None, 593), "high": (1000, None, 687), "band": (1000, 3002, 538)}


def certify(label="all"):
    low, high, floor = cases[label]
    trial = [({}, {}) for _ in steps]
    for _ in range(10):
        new, residual, f, g = evaluate(trial, low, high)
        if residual < Q(1, 10**36):
            break
        trial = new
    require(residual < Q(1, 10**36), "residual too large")
    lip = 10368*rho**2
    require(lip < 1 and 5184*rho**2 < 1, "contraction")
    error = 3*rho*(6*rho*M**2 + 12*(6*rho)**3)*residual/(1-lip)
    value = energy_gap(f, g)
    require(error < Q(1, 10**32), "gap error")
    require(Q(floor, 10**21) < value-error and value+error < Q(floor+1, 10**21),
            "nonlinear gap outside enclosure")
    return value, error, residual


if __name__ == "__main__":
    for label, (_, _, floor) in cases.items():
        value, error, residual = certify(label)
        print(f"{label:5}  {floor} < 10^21 (H - H_axial) < {floor+1}")
    print("All residuals < 1e-36 and all gap errors < 1e-32")
