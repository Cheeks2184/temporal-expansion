"""Fit a constant fractional drift with calibrated Gaussian campaign errors."""

from dataclasses import dataclass
from math import fsum, isfinite, sqrt


@dataclass(frozen=True)
class Drift:
    rate: float
    uncertainty: float
    chi2: float
    chi2_constant: float
    dof: int


def fit_drift(times, offsets, errors):
    """Fit an intercept and slope. Times are years and offsets are fractional."""
    rows = list(zip(times, offsets, errors, strict=True))
    if len(rows) < 3 or any(
        not all(map(isfinite, row)) or row[2] <= 0 for row in rows
    ):
        raise ValueError("need at least three finite observations with positive errors")
    weights = [1 / err**2 for _, _, err in rows]
    total = fsum(weights)
    center_t = fsum(w * t for w, (t, _, _) in zip(weights, rows)) / total
    center_y = fsum(w * y for w, (_, y, _) in zip(weights, rows)) / total
    # Profiling the intercept eliminates any constant calibration offset.
    centered = [(t - center_t, y - center_y, e) for t, y, e in rows]
    information = fsum((t / e) ** 2 for t, _, e in centered)
    if information == 0:
        raise ValueError("the observation times must span a nonzero interval")
    rate = fsum(t * y / e**2 for t, y, e in centered) / information
    chi2 = fsum(((y - rate * t) / e) ** 2 for t, y, e in centered)
    constant = fsum((y / e) ** 2 for _, y, e in centered)
    return Drift(rate, 1 / sqrt(information), chi2, constant, len(rows) - 2)
