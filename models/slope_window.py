"""Time weighting of a free-intercept, inverse-variance linear slope."""

from dataclasses import dataclass
from math import fsum, isfinite


@dataclass(frozen=True)
class SlopeWindow:
    # Each coefficient multiplies the signal *value* at the given epoch.
    coefficients: tuple[tuple[float, float], ...]

    @classmethod
    def from_epochs(cls, times, errors):
        rows = list(zip(times, errors, strict=True))
        if not rows or any(not isfinite(t) or not isfinite(e) or e <= 0 for t, e in rows):
            raise ValueError("finite epochs and positive standard errors required")
        origin = min(t for t, _ in rows)
        weights = [1 / e**2 for _, e in rows]
        mean = fsum(w * (t - origin) for w, (t, _) in zip(weights, rows)) / fsum(weights)
        centered = [(t - origin) - mean for t, _ in rows]
        info = fsum(w * x**2 for w, x in zip(weights, centered))
        if info == 0:
            raise ValueError("distinct epochs required")
        return cls(tuple((t, w * x / info) for (t, _), w, x in zip(rows, weights, centered)))

    def cdf(self, t):
        """Integral up to t of the piecewise constant derivative weighting."""
        return -fsum(weight * (t - ti) for ti, weight in self.coefficients if ti <= t)


def window_distance(first, second):
    """Integral of the absolute difference of derivative-window CDFs, in time units."""
    knots = sorted({t for window in (first, second) for t, _ in window.coefficients})
    gaps = [first.cdf(t) - second.cdf(t) for t in knots]
    areas = []
    for i, (left, right) in enumerate(zip(gaps, gaps[1:])):
        width = knots[i + 1] - knots[i]
        if left * right < 0:
            # Divide at the zero crossing to integrate both triangles exactly.
            areas.append(width * (left**2 + right**2) / (2 * (abs(left) + abs(right))))
        else:
            areas.append(width * (abs(left) + abs(right)) / 2)
    return fsum(areas)
