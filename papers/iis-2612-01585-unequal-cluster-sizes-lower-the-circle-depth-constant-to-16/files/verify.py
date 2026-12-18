"""Exact verifier for the 75-point circle-depth construction and its blow-up certificate.

Integer and rational arithmetic only (no floating point). Checks, in order:
  1. the points are distinct integer points;
  2. general position: no three points collinear, no four points cocircular;
  3. the circle depth of every pair (points on the circle count as inside) and the depth profile;
  4. the blow-up certificate with parameter k: every pair has a witness, either
       tangent  (target i, source j): the circle through p_j tangent at p_i to the line through p_i normal to N_i
                has no other point on it and at most k-1 points strictly inside;
       diameter: the closed disk with diameter p_i p_j contains at most k-2 other points.
Then, by the blow-up lemma of the note, Pi(nm) <= km - 1 for every m >= 1.

Usage: python3 verify.py points.json certificate.json
"""
import json
import sys
from fractions import Fraction
from itertools import combinations


def load_points(path):
    pts = json.load(open(path))["points"]
    assert all(isinstance(c, int) for p in pts for c in p), "coordinates must be integers"
    assert len(set(map(tuple, pts))) == len(pts), "points are not distinct"
    return [tuple(p) for p in pts]


def cross(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def pencil_thresholds(P, i, j):
    """Circles through p_i, p_j have centres c(t) = (p_i + p_j)/2 + t * perp(p_j - p_i).
    A point w is inside-or-on c(t) iff alpha_w <= t * beta_w. Returns (collinear inside count, [(alpha/beta, sign)])."""
    (ux, uy), (vx, vy) = P[i], P[j]
    ex, ey = vx - ux, vy - uy
    always, events = 0, []
    for k, (x, y) in enumerate(P):
        if k in (i, j):
            continue
        wx, wy = x - ux, y - uy
        alpha = wx * (wx - ex) + wy * (wy - ey)
        beta = 2 * (ex * wy - ey * wx)
        if beta == 0:
            always += alpha <= 0
        else:
            events.append((Fraction(alpha, beta), 1 if beta > 0 else -1))
    return always, events


def pair_depth(P, i, j):
    """Minimum over the pencil of the number of other points inside or on the circle."""
    always, events = pencil_thresholds(P, i, j)
    ge, le = {}, {}
    for h, s in events:
        (ge if s > 0 else le)[h] = (ge if s > 0 else le).get(h, 0) + 1
    gap = sum(le.values())
    best = gap
    for h in sorted(set(ge) | set(le)):
        at = gap + ge.get(h, 0)
        gap = at - le.get(h, 0)
        best = min(best, at, gap)
    return always + best


def check_general_position(P):
    for a, b, c in combinations(range(len(P)), 3):
        assert cross(P[a], P[b], P[c]) != 0, f"collinear triple {a, b, c}"
    for i, j in combinations(range(len(P)), 2):
        _, events = pencil_thresholds(P, i, j)
        values = [h for h, _ in events]
        assert len(set(values)) == len(values), f"four cocircular points including {i, j}"


def tangent_witness_inside(P, normals, target, source):
    """Number of points strictly inside the circle through p_source tangent at p_target to the line normal to N_target.
    With Z(w) = N.(w - p)/|w - p|^2, w is strictly inside iff Z(w) has the sign of Z(source) and larger absolute value,
    and on the circle iff Z(w) = Z(source)."""
    (x, y), (u, v) = P[target], normals[target]
    def z(w):
        r, s = w
        return Fraction(u * (r - x) + v * (s - y), (r - x) ** 2 + (s - y) ** 2)
    z0 = z(P[source])
    assert z0 != 0, f"p_{source} lies on the tangent line at p_{target}"
    inside = 0
    for k, w in enumerate(P):
        if k in (target, source):
            continue
        zw = z(w)
        assert zw != z0, f"p_{k} lies on the tangent witness circle of ({target}, {source})"
        inside += zw * z0 > 0 and abs(zw) > abs(z0)
    return inside


def diameter_witness_inside_or_on(P, i, j):
    (ux, uy), (vx, vy) = P[i], P[j]
    return sum((x - ux) * (x - vx) + (y - uy) * (y - vy) <= 0 for k, (x, y) in enumerate(P) if k not in (i, j))


def check_certificate(P, cert):
    k, normals, witnesses = cert["k"], cert["normals"], cert["witnesses"]
    assert len(normals) == len(P)
    pairs = {(w[0], w[1]) for w in witnesses}
    assert pairs == set(combinations(range(len(P)), 2)), "witness list must cover every pair exactly once"
    assert len(witnesses) == len(pairs)
    counts = {"tangent": 0, "diameter": 0}
    targets = {}
    for w in witnesses:
        i, j, kind = w[0], w[1], w[2]
        if kind == "tangent":
            target = w[3]
            assert target in (i, j)
            source = j if target == i else i
            assert tangent_witness_inside(P, normals, target, source) <= k - 1, f"tangent witness fails for {w}"
            targets[target] = targets.get(target, 0) + 1
        elif kind == "diameter":
            assert diameter_witness_inside_or_on(P, i, j) <= k - 2, f"diameter witness fails for {w}"
        else:
            raise AssertionError(f"unknown witness kind {kind}")
        counts[kind] += 1
    return k, counts


def check_deepest_arcs(P, cert, D):
    """The hypothesis in the form of Section 5.1 of arXiv 2611.19600: every pair of maximum depth D gets a directed arc
    (source -> target) whose tangent circle strictly encloses exactly D points; each point is the target of at most two
    such arcs, and all circles at one target are tangent to the same line there, so they touch each other at it."""
    targets = {}
    for w in cert["witnesses"]:
        i, j = w[0], w[1]
        if pair_depth(P, i, j) != D:
            continue
        assert w[2] == "tangent", f"pair {i, j} of maximum depth has no tangent witness"
        source = j if w[3] == i else i
        assert tangent_witness_inside(P, cert["normals"], w[3], source) == D
        targets[w[3]] = targets.get(w[3], 0) + 1
    assert max(targets.values()) <= 2
    arcs, twice = sum(targets.values()), sum(v == 2 for v in targets.values())
    return (f"pairs of maximum depth {D}: {arcs} arcs, each enclosing exactly {D} points; {len(targets)} targets, "
            f"{twice} of them targets of two arcs, none of more")


def main(points_path, cert_path):
    P = load_points(points_path)
    n = len(P)
    print(f"points: {n}, distinct integer coordinates, max |coordinate| = {max(abs(c) for p in P for c in p)}")
    check_general_position(P)
    print("general position: no three collinear, no four cocircular")
    profile = {}
    for i, j in combinations(range(n), 2):
        d = pair_depth(P, i, j)
        profile[d] = profile.get(d, 0) + 1
    D = max(profile)
    print(f"pairs: {sum(profile.values())}, maximum circle depth D = {D}")
    print("depth profile (depth: pairs): " + ", ".join(f"{d}: {profile[d]}" for d in sorted(profile)))
    cert = json.load(open(cert_path))
    k, counts = check_certificate(P, cert)
    print(f"certificate with k = {k}: {counts['tangent']} tangent witnesses, {counts['diameter']} diameter witnesses, all valid")
    print(check_deepest_arcs(P, cert, D))
    print(f"(D + 1)/n = {Fraction(D + 1, n)}; k/n = {Fraction(k, n)} = {k / n:.6f} < 3/14 = {3 / 14:.6f}: {Fraction(k, n) < Fraction(3, 14)}")
    print(f"conclusion via the blow-up lemma: Pi({n}m) <= {k}m - 1 for every m >= 1")


if __name__ == "__main__":
    main(*sys.argv[1:3])
