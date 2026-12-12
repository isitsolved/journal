from math import prod, gcd

def minimum(A, c, d):
    P = prod(A)
    cost = {1: 0}
    for b in range(c-d, c+d+1):
        if gcd(b, P) == 1:
            continue
        for g, k in list(cost.items()):
            h = gcd(P, g*b)
            cost[h] = min(cost.get(h, k+1), k+1)
    return cost[P], len(cost)

A7 = [r*t for r in (23,29,31) for t in (37,41)] + [41]
A8 = [r*t for r in (37,41,43,47) for t in (59,61)]
assert minimum(A7, 1474249423, 635) == (9, 540)
assert minimum(A8, 44136077372, 1433) == (11, 2025)
