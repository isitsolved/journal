#!/usr/bin/env python3
"""Independent ninth-term audit by fixed-point iteration of the exterior map."""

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
        add_scaled(result, power, coefficient)
    return result


def area(n, jets, order, stride=1):
    """Expand the deficit of a simplex path with s=t**stride."""
    assert sum(jets[0].values()) == 1
    assert all(sum(jet.values()) == 0 for i, jet in jets.items() if i)
    limit = order-stride
    q = {(stride, 0): Fraction(n)}
    for j in range(2, n+1):
        q[j*stride, 0] = -q[(j-1)*stride, 0]*(n-j+1)/j
    coefficients = {}
    for k in jets[0]:
        scale = {(0, 0): Fraction(1)}
        for j in range(1, limit//stride+1):
            scale[j*stride, 0] = scale[(j-1)*stride, 0]*(n-k+j-1)/j
        weights = {(j, k): values[k] for j, values in jets.items() if values[k]}
        coefficients[k] = mul(mul(q, scale, limit), weights, limit)

    # xi=f(w)/w solves xi=(1+sum a_k(s)*w^(-k)*xi^(-k))^(-1/n).
    # All a_k start at order stride, so each pass lifts precision by stride.
    xi_delta = {}
    precision = 0
    while precision < limit:
        precision = min(precision+stride, limit)
        combined = {}
        for k, ak in coefficients.items():
            inverse_power = binomial_series(xi_delta, Fraction(-k), precision-stride)
            add_scaled(combined, mul(ak, inverse_power, precision), 1)
        xi_delta = binomial_series(combined, Fraction(-1, n), precision)
        del xi_delta[0, 0]

    modes = {}
    for (i, k), value in xi_delta.items():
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


def ninth_from_deficit(deficit):
    """Read the ninth coefficient divided by K by sequential formal divisions."""
    a = deficit[2]
    base = {(j, 0): value/a for j, value in enumerate(deficit[2:11]) if value}
    power = {(0, 0): Fraction(1)}
    for _ in range(9):
        power = mul(power, base, 8)
    inverse = [Fraction(1)]
    for j in range(1, 9):
        total = sum(power.get((i, 0), 0)*inverse[j-i] for i in range(1, j+1))
        inverse.append(-total)
    root = [Fraction(1)]
    for j in range(1, 9):
        total = sum(root[i]*root[j-i] for i in range(1, j))
        root.append((inverse[j]-total)/2)
    return root[8]/(9*a**4)


def probes(n, jets):
    modes = list(jets[0])[1:]
    path = {4*i: values for i, values in jets.items()}
    baseline = area(n, path, 42, stride=4)
    for power in (15, 16, 17):
        for index in range(4):
            direction = {k: Fraction((index+1)*(-1)**(j+index), j+2)
                         for j, k in enumerate(modes)}
            direction[2] = -sum(direction.values())
            moved = {k: v+path.get(power, {}).get(k, 0) for k, v in direction.items()}
            result = area(n, {**path, power: moved}, 42, stride=4)
            first_cost = 8+2*power
            assert result[:first_cost] == baseline[:first_cost]
            assert result[first_cost]-baseline[first_cost] == norm(direction)


def main():
    expected = {
        2: Fraction(18955, 32768),
        3: Fraction(-89, 648),
        4: Fraction(7979933359, 12230590464),
        5: Fraction(-2179678409, 2149908480),
        6: Fraction(6552981092540937719060467591, 8281834611752754782265600000),
        8: Fraction(99967495927706538718431643787420431,
                    156881237817436712357314166784000000),
        12: Fraction(-81988730291731593633325277297892115984884052999312054367984612325251,
                     47666470006133555832245892949589882230769405466977343969322598400000),
    }
    for n, value in expected.items():
        weights = {k: Fraction(1, k-1) for k in range(2, n+1, 2)}
        jets = {0: {k: v/sum(weights.values()) for k, v in weights.items()}}
        for j in range(1, 4):
            jets[j] = derive(n, jets)
        before = area(n, jets, 10)
        jets[4] = derive(n, jets)
        after = area(n, jets, 10)
        assert before[:-1] == after[:-1]
        assert before[-1]-after[-1] == norm(jets[4])
        ninth = ninth_from_deficit(after)
        previous = ninth_from_deficit(before)
        gain = ninth-previous
        assert ninth == value
        assert gain == norm(jets[4])/(2*after[2]**5)
        if n == 4:
            assert jets[4][4] == Fraction(-367713, 2097152)
            assert before[-1] == Fraction(1572158978427, 2199023255552)
            assert after[-1] == Fraction(1301733277689, 2199023255552)
            assert previous == Fraction(615792918845, 1565515579392)
            assert gain == Fraction(556431483, 2147483648)
            print(f"Quartic: previous M={before[-1]}, optimal M={after[-1]}, "
                  f"v4={jets[4][4]}, gain/K={gain}", flush=True)
        if n in (4, 6):
            probes(n, jets)
        print(f"n={n}: ninth/K={ninth}", flush=True)


if __name__ == "__main__":
    main()
