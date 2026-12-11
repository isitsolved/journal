#!/usr/bin/env python3
"""Independent rational audit by formal Newton iteration of the exterior map."""

from fractions import Fraction


def mul(left, right, order):
    result = {}
    for (i, k), a in left.items():
        for (j, l), b in right.items():
            if i + j <= order:
                index = i + j, k + l
                result[index] = result.get(index, 0) + a*b
    return {key: value for key, value in result.items() if value}


def add_scaled(store, series, factor):
    for key, value in series.items():
        store[key] = store.get(key, 0) + factor*value


def reciprocal(series, order):
    constant = series[0, 0]
    negative_delta = {key: -value/constant for key, value in series.items()
                      if key != (0, 0) and value}
    power = {(0, 0): 1/constant}
    result = power.copy()
    while power:
        power = mul(power, negative_delta, order)
        add_scaled(result, power, 1)
    return result


def area(n, jets, order, stride=1):
    """Expand the deficit using a separate implicit solve for f(w)/w."""
    q = {(stride, 0): Fraction(n)}
    for j in range(2, n+1):
        q[j*stride, 0] = -q[(j-1)*stride, 0]*(n-j+1)/j
    a = {}
    for k in jets[0]:
        scale = {(0, 0): Fraction(1)}
        for j in range(1, order//stride+1):
            scale[j*stride, 0] = scale[(j-1)*stride, 0]*(n-k+j-1)/j
        weights = {(j, k): values[k] for j, values in jets.items()}
        a[k] = mul(mul(q, scale, order-1), weights, order-1)

    # Newton on xi^n + sum a_k(s)*w^(-k)*xi^(n-k) - 1 = 0.
    # An error vanishing through degree d vanishes through 2d+1 after a lift.
    one = {(0, 0): Fraction(1)}
    xi = one.copy()
    precision = stride-1
    while precision < order-1:
        precision = min(2*precision+1, order-1)
        powers = [one]
        for _ in range(n):
            powers.append(mul(powers[-1], xi, precision))
        residual = powers[n].copy()
        residual[0, 0] -= 1
        derivative = {key: n*value for key, value in powers[n-1].items()}
        for k, coefficients in a.items():
            add_scaled(residual, mul(coefficients, powers[n-k], precision), 1)
            if k < n:
                add_scaled(derivative, mul(coefficients, powers[n-k-1], precision), n-k)
        add_scaled(xi, mul(residual, reciprocal(derivative, precision), precision), -1)

    modes = {}
    for (i, k), value in xi.items():
        if k and value:
            modes.setdefault(k, {})[i, 0] = value
    deficit = [Fraction(0)]*(order+1)
    for k, mode in modes.items():
        for (i, _), value in mul(mode, mode, order).items():
            deficit[i] += (k-1)*value
    return deficit


def norm(v):
    return sum((k-1)*value**2 for k, value in v.items())


def derive(n, jets):
    x = jets[0]
    power = len(jets)
    order = 2*power+2
    gradient = dict.fromkeys(x, Fraction(0))
    baseline = area(n, jets, order)
    for k in tuple(x)[1:]:
        drift = dict.fromkeys(x, Fraction(0))
        drift[2], drift[k] = Fraction(-1), Fraction(1)
        plus = area(n, {**jets, power: drift}, order)
        minus = area(n, {**jets, power: {j: -v for j, v in drift.items()}}, order)
        assert baseline[:-1] == plus[:-1] == minus[:-1]
        assert (plus[-1]+minus[-1])/2-baseline[-1] == norm(drift)
        gradient[k] = (plus[-1]-minus[-1])/2
    mean = sum(x[k]*v for k, v in gradient.items())
    return {k: (mean-v)/(2*(k-1)) for k, v in gradient.items()}


def fixed_point_reversion(deficit):
    """Compute s(t) by formal iteration of s=t*(D(s)/(A*s²))^(-1/2)."""
    a = deficit[2]
    series = {(1, 0): Fraction(1)}
    for limit in range(2, 8):
        increment = {}
        power = {(0, 0): Fraction(1)}
        for coefficient in deficit[3:limit+2]:
            power = mul(series, power, limit-1)
            add_scaled(increment, power, coefficient/a)
        result = {(0, 0): Fraction(1)}
        power = result.copy()
        binomial = Fraction(1)
        for j in range(1, limit):
            power = mul(power, increment, limit-1)
            binomial *= (Fraction(1, 2)-j)/j
            add_scaled(result, power, binomial)
        series = {(i+1, k): v for (i, k), v in result.items()}
    return series[7, 0]/a**3  # Coefficient in sqrt(D)^7 divided by K.


def probes(n, jets):
    """Check moving-direction samples and the exponents on either side of s³."""
    modes = list(jets[0])[1:]
    path = {4*i: values for i, values in jets.items()}
    baseline = area(n, path, 34, stride=4)
    for power in (11, 12, 13):
        for index in range(4):
            direction = {k: Fraction((index+1)*(-1)**(j+index), j+2)
                         for j, k in enumerate(modes)}
            direction[2] = -sum(direction.values())
            moved = {k: direction[k]+path.get(power, {}).get(k, 0) for k in direction}
            result = area(n, {**path, power: moved}, 34, stride=4)
            first_cost = 8+2*power
            assert result[:first_cost] == baseline[:first_cost]
            assert result[first_cost]-baseline[first_cost] == norm(direction)


def main():
    expected = {
        2: Fraction(313, 1024),
        3: Fraction(4, 9),
        4: Fraction(927929, 3538944),
        5: Fraction(1795777, 2488320),
        6: Fraction(1310582424100930021, 4201728928660886400),
        8: Fraction(156515231137738726665683863, 532892053475841540096000000),
        12: Fraction(27214195892748393836843836318851750144554068303,
                     1320308196420343468785500055635590604477438361600),
    }
    for n, value in expected.items():
        weights = {k: Fraction(1, k-1) for k in range(2, n+1, 2)}
        jets = {0: {k: v/sum(weights.values()) for k, v in weights.items()}}
        for j in range(1, 3):
            jets[j] = derive(n, jets)
        before = area(n, jets, 8)
        jets[3] = derive(n, jets)
        after = area(n, jets, 8)
        assert before[:-1] == after[:-1]
        assert before[-1]-after[-1] == norm(jets[3])
        seventh = fixed_point_reversion(after)
        previous = fixed_point_reversion(before)
        gain = seventh - previous
        assert seventh == value
        assert gain == norm(jets[3])/(2*after[2]**4)
        if n == 4:
            assert jets[3][4] == Fraction(-19923, 131072)
            assert before[-1] == Fraction(71201505, 268435456)
            assert after[-1] == Fraction(742298151, 4294967296)
            assert gain == Fraction(44102881, 301989888)
            print(f"Quartic: previous J={before[-1]}, optimal J={after[-1]}, "
                  f"u4={jets[3][4]}, gain/K={gain}", flush=True)
        if n in (4, 6, 8):
            probes(n, jets)
        print(f"n={n}: seventh/K={seventh}", flush=True)


if __name__ == "__main__":
    main()
