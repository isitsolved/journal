#!/usr/bin/env python3
"""Float64 challenge to Phase 88 via complex contour inversion and polygon inradii."""

import argparse
import json

import numpy as np
from scipy.optimize import linprog


def chebyshev_radius(normals, offsets):
    constraints = np.column_stack((normals.real, normals.imag, np.ones(len(normals))))
    result = linprog(
        [0, 0, -1], A_ub=constraints, b_ub=offsets,
        bounds=[(None, None), (None, None), (0, None)], method="highs",
        options={"primal_feasibility_tolerance": 1e-10,
                 "dual_feasibility_tolerance": 1e-10},
    )
    if not result.success:
        raise ArithmeticError(result.message)
    return float(result.x[2])


def contour(coefficients, w):
    n = len(coefficients) - 1
    derivative = np.polyder(coefficients)
    target = w**n
    z = w.copy()
    for _ in range(12):
        z -= (np.polyval(coefficients, z) - target) / np.polyval(derivative, z)
    residual = float(np.max(abs(np.polyval(coefficients, z) - target)))
    if residual > 2e-13:
        raise ArithmeticError(f"Contour inversion residual {residual}")
    slope = np.polyval(derivative, z)
    outward = n * target / slope
    normal_turn = n * (1 - target * np.polyval(np.polyder(derivative), z) / slope**2)
    if np.min(normal_turn.real) <= 0:
        raise ArithmeticError("Sampled contour is not strictly convex")
    return z, outward, residual


def analyze(direction, epsilon, w):
    p = epsilon * direction
    p[0] = 1
    z, outward, residual = contour(p, w)
    edges = np.roll(z, -1) - z
    inner_normals = -1j * edges / abs(edges)
    outer_normals = outward / abs(outward)
    inner = chebyshev_radius(inner_normals, (inner_normals.conj() * z).real)
    outer = chebyshev_radius(outer_normals, (outer_normals.conj() * z).real)
    if inner > outer + 1e-9:
        raise ArithmeticError("Inradius bounds reversed")
    # Green's identity via the complex parametric contour rather than a radial integral.
    deficit = float(-np.mean((z.conj() * outward).real - 1))
    if deficit <= 0:
        raise ArithmeticError("Nonpositive area deficit")
    n = len(direction) - 1
    quadratic = np.dot(np.arange(1, n), abs(direction[2:])**2) / n**2
    return {
        "residual": residual,
        "area_deficit": deficit,
        "area_relative_error": abs(deficit / (epsilon**2 * quadratic) - 1),
        "radius_width": max(0, outer - inner),
        "ratio_lower": float((1 - outer) / np.sqrt(deficit)),
        "ratio_upper": float((1 - inner) / np.sqrt(deficit)),
        # The sampled distance is itself an upper bound on the centered inradius.
        "free_center_gain_lower": float(inner - np.min(abs(z))),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--angles", type=int, default=4096)
    parser.add_argument("--random", type=int, default=8, dest="random_count")
    args = parser.parse_args()
    if args.angles < 1024 or args.random_count < 0:
        parser.error("Use at least 1024 angles and a nonnegative random count")
    w = np.exp(2j * np.pi * np.arange(args.angles) / args.angles)
    rng = np.random.default_rng(882026)
    rows = []
    for n in (2, 3, 4, 8, 16, 32):
        modes = np.arange(2, n + 1, 2)
        sharp = np.zeros(n + 1, dtype=complex)
        sharp[modes] = 1 / (modes - 1)
        constant = float(np.sqrt(sharp.real.sum()))
        directions = [("sharp", sharp)]
        if n >= 3:
            skew = np.zeros_like(sharp)
            skew[2:4] = [1, 0.8j]
            directions.append(("skew", skew))
            for i in range(args.random_count):
                random = np.zeros_like(sharp)
                random[2:] = rng.normal(size=n - 1) + 1j * rng.normal(size=n - 1)
                directions.append((f"random-{i}", random))
        for name, direction in directions:
            direction = direction / np.sum(abs(direction))
            for epsilon in (1e-2, 1e-3, 1e-4):
                result = analyze(direction, epsilon, w)
                rows.append(dict(n=n, name=name, epsilon=epsilon, constant=constant, **result))
    print(json.dumps({"angles": args.angles, "cases": rows}, indent=2))


if __name__ == "__main__":
    main()
