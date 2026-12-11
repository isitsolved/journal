#!/usr/bin/env python3
"""Independent audit using the exterior inverse and direct series reversion."""

from fractions import Fraction as F
from math import comb


def product(left, right, order):
    result = {}
    for (i, k), a in left.items():
        for (j, l), b in right.items():
            if i + j <= order:
                key = (i + j, k + l)
                result[key] = result.get(key, F(0)) + a * b
    return {key: value for key, value in result.items() if value}


def laurent_area(n, path, order=6, stride=1):
    """Expand D=sum (k-1)*b[k]^2 using s=t**stride."""
    assert sum(path[0].values()) == 1
    assert all(sum(jet.values()) == 0 for jet in path[1:])
    limit = order - 1
    q = {(j*stride, 0): F((-1)**(j+1) * comb(n, j))
         for j in range(1, min(n, limit//stride)+1)}
    coefficients = {}
    for k in path[0]:
        jet = {(j, k): values[k] for j, values in enumerate(path)}
        exponent = n-k
        scale = {(0, 0): F(1)}
        if exponent:
            scale.update({(j*stride, 0): F(comb(exponent+j-1, j))
                          for j in range(1, limit//stride+1)})
        coefficients.update(product(product(q, scale, limit), jet, limit))

    inverse = {}
    power = {(0, 0): F(1)}
    for j in range(1, limit//stride+1):
        power = product(power, coefficients, limit)
        for (i, k), value in power.items():
            binomial = F(1)
            for l in range(j):
                binomial *= (F(k-1, n)-l)/(l+1)
            mode = inverse.setdefault(k, {})
            mode[i, 0] = mode.get((i, 0), F(0)) - value*binomial/(k-1)
    area = [F(0)] * (order+1)
    for k, series in inverse.items():
        for (i, _), value in product(series, series, order).items():
            area[i] += (k-1)*value
    return area


def norm(v):
    return sum((k-1)*a*a for k, a in v.items())


def derive_jet(n, path):
    """Read the linear term in the next jet and solve the tangent system."""
    order = 2*len(path)+2
    x = path[0]
    gradient = dict.fromkeys(x, F(0))
    for k in x:
        if k == 2:
            continue
        vector = dict.fromkeys(x, F(0))
        vector[k], vector[2] = F(1), F(-1)
        plus = laurent_area(n, (*path, vector), order)
        minus = laurent_area(n, (*path, {j: -a for j, a in vector.items()}), order)
        base = laurent_area(n, path, order)
        assert base[:-1] == plus[:-1] == minus[:-1]
        assert (plus[-1]+minus[-1])/2-base[-1] == norm(vector)
        gradient[k] = (plus[-1]-minus[-1])/2
    mean = sum(x[k]*a for k, a in gradient.items())
    return {k: (mean-a)/(2*(k-1)) for k, a in gradient.items()}


def revert(area):
    """Solve D(s(t))/A=t^2 directly, where t=sqrt(D/A)."""
    series = {(1, 0): F(1)}
    for k in range(2, 6):
        order = k+1
        power = {(0, 0): F(1)}
        residue = F(0)
        for coefficient in area[1:order+1]:
            power = product(power, series, order)
            residue += coefficient * power.get((order, 0), 0)
        series[k, 0] = -residue/(2*area[2])
    return series[5, 0]/area[2]**2  # Coefficient in d^5 divided by K.


def fractional_checks(n, x, y, z, optimum):
    # Substituting s=t^4 makes each fractional path an exact rational series.
    zero = dict.fromkeys(x, F(0))
    direction = dict(zero)
    direction[2], direction[max(x)] = F(3, 5), F(-3, 5)
    path = [x, zero, zero, zero, y, zero, zero, zero, z, zero]
    baseline = laurent_area(n, path, 24, stride=4)
    assert baseline[::4] == optimum
    for power in (7, 8, 9):
        for sign in (-1, 1):
            moved = list(path)
            moved[power] = {k: path[power][k]+sign*direction[k] for k in x}
            trial = laurent_area(n, moved, 24, stride=4)
            first_cost = 8+2*power
            assert trial[:first_cost] == baseline[:first_cost]
            if first_cost <= 24:
                assert trial[first_cost]-baseline[first_cost] == norm(direction)


def main():
    expected = {
        2: F(23, 128),
        3: F(-5, 18),
        4: F(21833, 110592),
        5: F(-25469, 103680),
        6: F(4270181595181, 28778176821600),
        8: F(241348400987598823, 1755447448043520000),
        12: F(14332792885094770243403911695871, 94039890093415867283555720601600),
    }
    for n, value in expected.items():
        c = {k: F(1, k-1) for k in range(2, n+1, 2)}
        x = {k: a/sum(c.values()) for k, a in c.items()}
        y = derive_jet(n, (x,))
        z = derive_jet(n, (x, y))
        optimum = laurent_area(n, (x, y, z))
        assert revert(optimum) == value
        if n == 4:
            # From the explicit older quartic and p(1-s)=1:
            # (4/3-2s+s^2)*epsilon + (19/96)*(2s-s^2)*epsilon^2 = 1-(1-s)^4.
            epsilon1 = F(4)/F(4, 3)
            epsilon2 = (-6+2*epsilon1)/F(4, 3)
            epsilon3 = (4+2*epsilon2-epsilon1-F(19, 48)*epsilon1**2)/F(4, 3)
            assert (epsilon1, epsilon2, epsilon3) == (3, 0, F(-123, 64))
            assert (epsilon2/3+F(19, 96)*epsilon1**2+6*x[4])/4 == y[4]
            old4 = (epsilon3/3+F(19, 48)*epsilon1*epsilon2+6*y[4]-4*x[4])/4
            old = {2: -old4, 4: old4}
            prior = laurent_area(n, (x, y, old))
            assert (old4, z[4]) == (F(105, 128), F(777, 2048))
            assert optimum[:-1] == prior[:-1]
            assert prior[-1]-optimum[-1] == F(815409, 1048576)
            assert revert(prior) == F(-640745, 884736)
            assert revert(optimum)-revert(prior) == F(90601, 98304)
            print(f"n=4: optimal area jet={optimum[2:]}; old fifth/K={revert(prior)}")
        if n >= 4:
            fractional_checks(n, x, y, z, optimum)
            # Exact cost for signed drifts and shifts of the dominant coordinate.
            modes = tuple(x)[1:]
            for index in range(12):
                drift = {k: F(((index+1)*k) % 13 - 6, 11) for k in modes}
                drift[2] = -sum(drift.values())
                moved = {k: z[k]+drift[k] for k in x}
                trial = laurent_area(n, (x, y, moved))
                assert trial[:-1] == optimum[:-1]
                assert trial[-1]-optimum[-1] == norm(drift)
        print(f"n={n}: fifth/K={value}; y={y}; z={z}")


if __name__ == "__main__":
    main()
