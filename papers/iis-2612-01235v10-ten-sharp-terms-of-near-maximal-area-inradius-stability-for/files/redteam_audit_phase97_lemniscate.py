#!/usr/bin/env python3
"""Independent quartic audit by triangular recursion in the exterior mode."""

from fractions import Fraction


def mul(left, right, order):
    result = {}
    for i, a in left.items():
        for j, b in right.items():
            if i+j <= order:
                result[i+j] = result.get(i+j, 0) + a*b
    return {i: value for i, value in result.items() if value}


def accum(target, series, factor):
    for i, value in series.items():
        target[i] = target.get(i, 0) + factor*value


def quartic_area(x4, stride, order):
    """Expand the quartic area deficit for s=t**stride."""
    limit = order-stride
    x2 = {i: -value for i, value in x4.items()}
    x2[0] += 1
    q = {j*stride: Fraction(value) for j, value in enumerate((4, -6, 4, -1), start=1)}
    radial_scale = {j*stride: Fraction(j+1) for j in range(limit//stride+1)}
    a2 = mul(mul(q, radial_scale, limit), x2, limit)
    a4 = mul(q, x4, limit)

    # With z=w^(-2), g=f(w)/w and r=g², solve r² + a2*z*r + a4*z² = 1.
    # Since a2 and a4 start at order stride, only these modes can enter the area.
    root = [{0: Fraction(1)}]
    square = [{0: Fraction(1)}]
    deficit = {}
    for mode in range(1, 2*(limit//stride)+1):
        next_square = {}
        accum(next_square, mul(a2, square[mode-1], limit), Fraction(-1, 2))
        if mode == 2:
            accum(next_square, a4, Fraction(-1, 2))
        for j in range(1, mode):
            accum(next_square, mul(square[j], square[mode-j], limit), Fraction(-1, 2))
        square.append({i: value for i, value in next_square.items() if value})

        next_root = {i: value/2 for i, value in square[-1].items()}
        for j in range(1, mode):
            accum(next_root, mul(root[j], root[mode-j], limit), Fraction(-1, 2))
        root.append({i: value for i, value in next_root.items() if value})
        accum(deficit, mul(root[-1], root[-1], order), 2*mode-1)
    return [deficit.get(i, Fraction(0)) for i in range(order+1)]


def optimum_quartic_jet():
    weights = {0: Fraction(1, 4)}
    for j in range(1, 5):
        order = 2*j+2
        base = quartic_area(weights, 1, order)
        plus = quartic_area({**weights, j: Fraction(1)}, 1, order)
        minus = quartic_area({**weights, j: Fraction(-1)}, 1, order)
        assert base[:-1] == plus[:-1] == minus[:-1]
        assert (plus[-1]+minus[-1])/2-base[-1] == 4
        weights[j] = -(plus[-1]-minus[-1])/16
    return weights


def tenth_from_deficit(deficit):
    # Extract [s^9](D(s)/s²)^(-5) by formal division.
    base = dict(enumerate(deficit[2:12]))
    power = {0: Fraction(1)}
    for _ in range(5):
        power = mul(power, base, 9)
    reciprocal = [1/power[0]]
    for j in range(1, 10):
        numerator = sum(power.get(k, 0)*reciprocal[j-k] for k in range(1, j+1))
        reciprocal.append(-numerator/power[0])
    return reciprocal[9]/10


def main():
    weights = optimum_quartic_jet()
    assert list(weights.values()) == [Fraction(1, 4), Fraction(105, 128),
                                     Fraction(777, 2048), Fraction(-19923, 131072),
                                     Fraction(-367713, 2097152)]
    deficit = quartic_area(weights, 1, 11)
    assert deficit[11] == Fraction(-23337483902829, 35184372088832)
    tenth = tenth_from_deficit(deficit)
    assert tenth == Fraction(22728008227, 16307453952)

    # With s=t⁴ the three fractional powers are t^17, t^18 and t^19.
    path = {4*i: value for i, value in weights.items()}
    baseline = quartic_area(path, 4, 46)
    assert baseline[::4] == deficit
    for power in (17, 18, 19):
        for shift in map(Fraction, ("-2", "-1/2", "1/3", "3/2")):
            moved = quartic_area({**path, power: shift}, 4, 46)
            first_cost = 8+2*power
            assert baseline[:first_cost] == moved[:first_cost]
            assert moved[first_cost]-baseline[first_cost] == 4*shift**2
    penalty = 4/(2*deficit[2]**6)
    assert penalty == Fraction(8192, 729)
    print(f"Quartic D coefficients s²–s¹¹: {deficit[2:]}")
    print(f"Quartic X4: {tenth}")
    print(f"12 fractional paths verified; critical penalty: {penalty} * shift²")


if __name__ == "__main__":
    main()
