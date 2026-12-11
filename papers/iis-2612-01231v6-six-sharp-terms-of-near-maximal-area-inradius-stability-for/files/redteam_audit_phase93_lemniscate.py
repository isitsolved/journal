#!/usr/bin/env python3
"""Degree-four audit from the explicit nested radical, using only stdlib."""

from fractions import Fraction


def multiply(left, right, order):
    """Multiply series indexed by (radial order, inverse Fourier mode)."""
    result = {}
    for (i, k), a in left.items():
        for (j, l), b in right.items():
            if i + j <= order:
                index = i + j, k + l
                result[index] = result.get(index, 0) + a*b
    return {index: value for index, value in result.items() if value}


def sqrt_one_plus(delta, order):
    assert all(i > 0 for i, _ in delta)
    result = {(0, 0): Fraction(1)}
    power = result
    binomial = Fraction(1)
    for k in range(1, order+1):
        power = multiply(power, delta, order)
        if not power:
            break
        binomial *= (Fraction(3, 2)-k)/k
        for index, value in power.items():
            result[index] = result.get(index, 0) + binomial*value
    return result


def quartic_area(x4, stride, order):
    """Area deficit for x4(t) and s=t**stride."""
    x2 = {index: -value for index, value in x4.items()}
    x2[0, 0] += 1
    q = {(j*stride, 0): Fraction(value)
         for j, value in enumerate((4, -6, 4, -1), start=1)}
    reciprocal = {(j*stride, 0): Fraction(j+1) for j in range(order//stride+1)}
    a2 = multiply(multiply(q, reciprocal, order), x2, order)
    a4 = multiply(q, x4, order)
    inner = {index: value/4 for index, value in multiply(a2, a2, order).items()}
    for index, value in a4.items():
        inner[index] = inner.get(index, 0)-value
    # f(w)/w = sqrt(sqrt(1+(a2²/4-a4)*w**(-4))-a2*w**(-2)/2).
    outer = {(i, 4): value for (i, _), value in inner.items()}
    outer = sqrt_one_plus(outer, order)
    del outer[0, 0]
    for (i, _), value in a2.items():
        outer[i, 2] = -value/2
    f_over_w = sqrt_one_plus(outer, order)
    by_mode = {}
    for (i, k), value in f_over_w.items():
        if k:
            by_mode.setdefault(k, {})[i, 0] = value
    deficit = [Fraction(0)]*(order+1)
    for k, mode in by_mode.items():
        for (i, _), value in multiply(mode, mode, order).items():
            deficit[i] += (k-1)*value
    return deficit


def next_shift(path, order, index):
    center = quartic_area(path, 1, order)
    plus = quartic_area({**path, (index, 0): Fraction(1)}, 1, order)
    minus = quartic_area({**path, (index, 0): Fraction(-1)}, 1, order)
    assert center[:-1] == plus[:-1] == minus[:-1]
    assert (plus[-1]+minus[-1])/2-center[-1] == 4
    return -(plus[-1]-minus[-1])/16


def invert_using_cube(area):
    """Extract [s^5](D(s)/s²)^(-3) by division of scalar series."""
    denominator = {(i, 0): value for i, value in enumerate(area[2:8])}
    cube = multiply(multiply(denominator, denominator, 5), denominator, 5)
    reciprocal = [1/cube[0, 0]]
    for degree in range(1, 6):
        numerator = sum(reciprocal[degree-j]*cube.get((j, 0), 0)
                        for j in range(1, degree+1))
        reciprocal.append(-numerator/cube[0, 0])
    return reciprocal[5]/6


def main():
    path = {(0, 0): Fraction(1, 4)}
    path[1, 0] = next_shift(path, 4, 1)
    path[2, 0] = next_shift(path, 6, 2)
    assert (path[1, 0], path[2, 0]) == (Fraction(105, 128), Fraction(777, 2048))
    area = quartic_area(path, 1, 7)
    assert area[7] == Fraction(-546195, 33554432)
    sixth = invert_using_cube(area)
    assert sixth == Fraction(167801, 442368)

    # s=t⁴. Varied signs and magnitudes leave the first cost quadratic.
    fractional_path = {(4*i, 0): value for (i, _), value in path.items()}
    baseline = quartic_area(fractional_path, 4, 30)
    assert baseline[::4] == area
    for exponent in (9, 10, 11):
        first_cost = 8+2*exponent
        for shift in map(Fraction, ("-2", "-1/2", "1/3", "3/2")):
            moved = quartic_area({**fractional_path, (exponent, 0): shift}, 4, 30)
            assert moved[:first_cost] == baseline[:first_cost]
            assert moved[first_cost]-baseline[first_cost] == 4*shift**2
    critical_penalty = 4/(2*area[2]**4)
    assert critical_penalty == Fraction(512, 81)
    print(f"Quartic optimal path: {path}")
    print(f"Quartic D coefficients s²–s⁷: {area[2:]}")
    print(f"Quartic U4: {sixth}")
    print(f"12 fractional paths verified; critical penalty: {critical_penalty} * shift²")


if __name__ == "__main__":
    main()
