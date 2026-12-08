"""Secular mass-to-moment contrast and a separate point-epoch leakage diagnostic."""

import json
from math import hypot
from statistics import NormalDist

from experiments.ptb_clock import DATA, archive_lines, campaigns
from models.slope_window import SlopeWindow, window_distance

SOURCE = json.loads((DATA / "ptb-secular.json").read_text())


def report():
    opt, mixed = SOURCE["optical_ratio"], SOURCE["mixed_ratio"]
    k_mixed = mixed["E3_alpha_sensitivity"] - mixed["Cs_alpha_sensitivity"]
    multiplier = k_mixed / opt["alpha_sensitivity"]
    contrast = mixed["rate"] - multiplier * opt["rate"]
    # Cauchy-Schwarz gives sharp extrema over all cross-slope correlations.
    opt_error = abs(multiplier) * opt["standard_error"]
    mixed_error = mixed["standard_error"]
    worst = mixed_error + opt_error
    radius = NormalDist().inv_cdf(0.975) * worst

    opt_rows = campaigns()
    microwave = [line.split("\t") for line in archive_lines(SOURCE["microwave_member"])[1:]]
    # The origin cancels. Both timestamp arrays must use the SAME origin.
    zero_mjd = min(float(row[0]) for row in microwave)
    opt_times = [(row[0] - zero_mjd) / 365.25 for row in opt_rows]
    mixed_times = [(float(row[0]) - zero_mjd) / 365.25 for row in microwave]
    optical_window = SlopeWindow.from_epochs(opt_times, [r[4] for r in opt_rows])
    mixed_window = SlopeWindow.from_epochs(mixed_times, [float(r[2]) for r in microwave])
    distance = window_distance(optical_window, mixed_window)
    return {
        "constant_rate_projection": {
            "optical_slope_multiplier": multiplier,
            "mass_to_Cs_effective_nuclear_factor_log_rate_per_year": contrast,
            "standard_error_range_per_year": [abs(mixed_error - opt_error), worst],
            "uncorrelated_standard_error_per_year": hypot(mixed_error, opt_error),
            "uniform_correlation_gaussian_95_interval_per_year": [contrast - radius, contrast + radius],
        },
        "point_epoch_diagnostic": {
            "optical_rows": len(opt_rows), "microwave_rows": len(microwave),
            "window_distance_years": distance,
            "max_abs_leakage_per_unit_alpha_curvature_years": abs(k_mixed) * distance,
        },
    }


if __name__ == "__main__":
    print(json.dumps(report(), indent=2))
