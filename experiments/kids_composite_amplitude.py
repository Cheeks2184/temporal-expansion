"""Uniform power for the registered Gaussian five-band composite hypotheses."""

import argparse
from pathlib import Path
from statistics import NormalDist

import numpy as np
from scipy.optimize import lsq_linear

from experiments import kids_split_band_design as split


def discriminate(white):
    signal = 0.1 * white[:, 0]
    nuisance = np.diff(white, axis=1)
    fit = lsq_linear(nuisance, signal, bounds=(-2, 2), method="trf",
                     tol=1e-14, max_iter=300)
    if not fit.success:
        raise ArithmeticError(fit.message)
    null_state = fit.x / 2
    alternative_state = -null_state
    if max(abs(null_state)) > 1 or max(abs(alternative_state)) > 1:
        raise ArithmeticError("Witness outside the physical boxes")
    near_null = nuisance @ null_state
    near_alternate = signal + nuisance @ alternative_state
    delta = near_alternate - near_null
    upper = np.linalg.norm(delta)
    if upper == 0:
        raise ArithmeticError("Intersecting mean sets, no separating direction")
    unit = delta / upper
    # This bound applies to every pair in the two boxes, including unseen ones.
    half_width = np.linalg.norm(nuisance.T @ unit, ord=1)
    lower = float(unit @ signal - 2 * half_width)
    if not -1e-12 <= upper - lower < 1e-7:
        raise ArithmeticError(f"Uncertified projected separation: {lower}, {upper}")
    normal = NormalDist()
    critical = normal.inv_cdf(0.95)
    known = np.linalg.norm(signal)
    return (lower, upper, normal.cdf(lower - critical), normal.cdf(upper - critical),
            null_state, half_width + critical, known, normal.cdf(known - critical))


def run(archive, calibration, roots, norms, output):
    reports = []

    def inspect(name, white):
        report = discriminate(white)
        low, high, power_low, power_high, null, cutoff, known, known_power = report
        print(f"{name}: gap [{low:.10f}, {high:.10f}], "
              f"power [{power_low:.10f}, {power_high:.10f}], cutoff {cutoff:.9f}, "
              f"known {known:.9f} power {known_power:.9f}, null {null}")
        reports.append(report)

    if not split.run(archive, calibration, roots, norms, output, inspect_grid=inspect):
        raise ArithmeticError("Underlying forward calculation failed controls")
    low, high, power_low, power_high = reports[0][:4]
    for grid in reports[1:]:
        for reference, value, threshold, tolerance in zip(
                (low, high, power_low, power_high), grid[:4],
                (1, 1, 0.5, 0.5), (0.05, 0.05, 0.02, 0.02)):
            if (reference >= threshold) != (value >= threshold) or abs(reference - value) >= tolerance:
                raise ArithmeticError("Composite decision or convergence changed across grids")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("archive", "calibration", "roots", "norms", "output"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    run(args.archive, args.calibration, args.roots, args.norms, args.output)
