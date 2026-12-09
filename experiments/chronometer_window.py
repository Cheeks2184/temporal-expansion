"""Bound a fixed pair of inverse-age-slope predictions over positive stack designs."""

import json
from math import sqrt
from pathlib import Path


def compare():
    data = Path(__file__).resolve().parents[1] / "data"
    models = json.loads((data / "primary-fits.json").read_text())["sets"]["nominal"]["models"]
    vacuum = models["vacuum"]["params"]
    lapse = models["lapse"]["params"]
    h_v, h_l = vacuum[0], lapse[0]
    matter_v, matter_l = sum(vacuum[1:3]), sum(lapse[1:3])
    y0, kappa = lapse[6:8]
    dark_upper = h_l**2 - matter_l
    diff_h = h_v**2 - h_l**2
    diff_m = matter_v - matter_l
    assert min(diff_h, diff_m) > 0 and 0 < y0 < 1 and kappa > 0

    def dark_growth(z):
        return (y0 + (1 - y0) * (1 + z) ** (-3 * kappa)) ** (-1 / kappa)

    # Shared thermal components can only grow into the past. These bounds
    # keep their contribution on both sides of the flat-background identity.
    all_lower = min(h_l / h_v, sqrt(matter_l / matter_v), 1.0)
    excess = dark_upper * (y0 ** (-1 / kappa) - 1) - diff_h
    all_upper = sqrt(1 + max(0, excess) / h_v**2)

    z_lo, z_hi = 0.36, 0.80
    thermal_cap = 0.001
    t_lo, t_hi = (1 + z_lo) ** 3 - 1, (1 + z_hi) ** 3 - 1
    diff_min = (dark_upper - thermal_cap) * (dark_growth(z_lo) - 1) - diff_h - diff_m * t_hi
    diff_max = dark_upper * (dark_growth(z_hi) - 1) - diff_h - diff_m * t_lo
    vacuum_min = h_v**2 + matter_v * t_lo
    vacuum_max = h_v**2 + matter_v * t_hi + thermal_cap * ((1 + z_hi) ** 4 - 1)
    # Both differences are positive here. The denominator ordering depends on this sign.
    assert 0 < diff_min <= diff_max
    return {
        "all_positive_redshifts_ratio": [all_lower, all_upper],
        "published_support": [z_lo, z_hi],
        "published_support_ratio": [sqrt(1 + diff_min / vacuum_max), sqrt(1 + diff_max / vacuum_min)],
    }


if __name__ == "__main__":
    print(json.dumps(compare(), indent=2, allow_nan=False))
