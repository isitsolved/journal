#!/usr/bin/env python3
"""Independent quartic audit by exact constant terms in a boundary integral."""

from fractions import Fraction


def mul(left, right, order):
    result = {}
    for (i, k), a in left.items():
        for (j, l), b in right.items():
            if i + j <= order:
                index = i + j, k + l
                result[index] = result.get(index, 0) + a*b
    return {key: value for key, value in result.items() if value}


def binomial_series(delta, exponent, order):
    assert all(i > 0 for i, _ in delta)
    power = {(0, 0): Fraction(1)}
    result = power.copy()
    coefficient = Fraction(1)
    for k in range(1, order+1):
        power = mul(power, delta, order)
        if not power:
            break
        coefficient *= (exponent+1-k)/k
        for key, value in power.items():
            result[key] = result.get(key, 0) + coefficient*value
    return result


def quartic_integral(x4, stride, order):
    """Expand the normalized area deficit directly in the Green integrand."""
    x2 = {(i, 0): -value for i, value in x4.items()}
    x2[0, 0] += 1
    x4 = {(i, 0): value for i, value in x4.items()}
    q = {(j*stride, 0): Fraction(value)
         for j, value in enumerate((4, -6, 4, -1), start=1)}
    inverse_radius_squared = {(j*stride, 0): Fraction(j+1)
                              for j in range(order//stride+1)}
    a2 = mul(mul(q, inverse_radius_squared, order), x2, order)
    a4 = mul(q, x4, order)
    gamma = {(i, 4): value/4 for (i, _), value in mul(a2, a2, order).items()}
    for (i, _), value in a4.items():
        gamma[i, 4] = gamma.get((i, 4), 0)-value

    # f(w)^2/w^2 = R(u) = sqrt(1+gamma*u^4)-a2*u^2/2, u=1/w.
    # Area/pi is the constant Fourier mode of (R-uR'/2)*conj(R)/abs(R).
    r = binomial_series(gamma, Fraction(1, 2), order)
    for (i, _), value in a2.items():
        r[i, 2] = -value/2
    reflected = {(i, -k): value for (i, k), value in r.items()}
    norm_squared = mul(r, reflected, order)
    assert norm_squared.pop((0, 0)) == 1
    inverse_norm = binomial_series(norm_squared, Fraction(-1, 2), order)
    # The derivative combination R-uR'/2 is (1+gamma*u^4)^(-1/2).
    derivative = binomial_series(gamma, Fraction(-1, 2), order)
    integral = mul(mul(derivative, reflected, order), inverse_norm, order)
    assert integral[0, 0] == 1
    return [Fraction(0)] + [-integral.get((i, 0), 0) for i in range(1, order+1)]


def optimum_quartic_jet():
    weights = {0: Fraction(1, 4)}
    for j in range(1, 4):
        order = 2*j+2
        base = quartic_integral(weights, 1, order)
        plus = quartic_integral({**weights, j: Fraction(1)}, 1, order)
        minus = quartic_integral({**weights, j: Fraction(-1)}, 1, order)
        assert base[:-1] == plus[:-1] == minus[:-1]
        assert (plus[-1]+minus[-1])/2-base[-1] == 4
        weights[j] = -(plus[-1]-minus[-1])/16
    return weights


def eighth_from_deficit(deficit):
    # Compute [s^7](D(s)/s²)^(-4) by scalar formal division.
    base = {(j, 0): value for j, value in enumerate(deficit[2:10])}
    square = mul(base, base, 7)
    fourth_power = mul(square, square, 7)
    a4 = fourth_power[0, 0]
    quotient = [1/a4]
    for j in range(1, 8):
        quotient.append(-sum(fourth_power.get((k, 0), 0)*quotient[j-k]
                             for k in range(1, j+1))/a4)
    return quotient[7]/8


def main():
    weights = optimum_quartic_jet()
    assert list(weights.values()) == [Fraction(1, 4), Fraction(105, 128),
                                     Fraction(777, 2048), Fraction(-19923, 131072)]
    deficit = quartic_integral(weights, 1, 9)
    assert deficit[9] == Fraction(-27892154757, 68719476736)
    eighth = eighth_from_deficit(deficit)
    assert eighth == Fraction(387411847, 509607936)

    # Convert the exponents 13/4, 7/2 and 15/4 to integer powers of t.
    path = {4*i: value for i, value in weights.items()}
    baseline = quartic_integral(path, 4, 38)
    assert baseline[::4] == deficit
    for power in (13, 14, 15):
        for shift in map(Fraction, ("-2", "-1/2", "1/3", "3/2")):
            moved = quartic_integral({**path, power: shift}, 4, 38)
            first_cost = 8+2*power
            assert baseline[:first_cost] == moved[:first_cost]
            assert moved[first_cost]-baseline[first_cost] == 4*shift**2
    penalty = 4/(2*deficit[2]**5)
    assert penalty == Fraction(2048, 243)
    print(f"Quartic D coefficients s²–s⁹: {deficit[2:]}")
    print(f"Quartic Y4: {eighth}")
    print(f"12 fractional paths verified; critical penalty: {penalty} * shift²")


if __name__ == "__main__":
    main()
