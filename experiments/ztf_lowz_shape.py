"""Distance-shape reach using only the registered redshift range and sample count."""

import json
from math import log, log10, sqrt

from experiments.restricted_chronometer_reach import neutrino_error
from experiments.restricted_redshift_drift import FITS, expansion_rate

Z_MAX = 0.06
COUNT = 994


def average_enclosures(point, y, cells):
    """Bound the normalized distance/z by monotone rectangle sums, including z=0."""
    previous = 1.0
    left_sum = right_sum = 0.0
    for i in range(cells):
        current = 100 * point[0] / expansion_rate(point, y, Z_MAX * (i + 1) / cells)
        assert current <= previous
        # A mean of a decreasing function decreases with its upper limit.
        upper = left_sum / i if i else 1.0
        right_sum += current
        lower = right_sum / (i + 1)
        yield lower - 1e-10, upper + 1e-10
        left_sum += previous
        previous = current


def reach(cells):
    models = json.loads(FITS.read_text())["sets"]["nominal"]["models"]
    vacuum, induced = (models[key]["params"] for key in ("vacuum", "induced"))
    low = high = 0.0
    for (vl, vu), (il, iu) in zip(average_enclosures(vacuum, 1.0, cells),
                                   average_enclosures(induced, induced[6], cells)):
        low = min(low, 5 * log10(il / vu))
        high = max(high, 5 * log10(iu / vl))
    # Monotone H >= H0. A fractional change of H by at most eps changes the
    # log of a positive distance integral by at most -log(1-eps).
    errors = [neutrino_error(p, Z_MAX) / (100 * p[0]) for p in (vacuum, induced)]
    thermal = sum(-5 * log(1 - e) / log(10) for e in errors)
    width = high - low + 2 * thermal
    print(f"cells={cells} magnitude envelope [{low:.9f}, {high:.9f}]")
    print(f"thermal per contrast {thermal:.9g}, padded range {width:.9f} mag")
    print(f"six-unit critical floor {sqrt(COUNT / 24) * width:.7f} mag")
    for noise in (0.08, 0.10):
        print(f"floor {noise:.2f} expected separation <= {COUNT * (width / (2 * noise))**2:.6f}")


if __name__ == "__main__":
    for intervals in (1024, 4096):
        reach(intervals)
