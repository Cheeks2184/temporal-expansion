"""Retrospective cross-laboratory test of a specified alpha-only response."""

import json
from math import hypot

from experiments.ptb_clock import DATA, analyze, campaigns

PTB_DELTA_K = -6.95  # Lange et al., text adjoining Table II.


def report():
    source = json.loads((DATA / "rosenband-2008.json").read_text())
    trained = analyze(campaigns())
    alpha_rate = trained.rate / PTB_DELTA_K
    alpha_error = trained.uncertainty / abs(PTB_DELTA_K)
    delta_k = source["K_Al"] - source["K_Hg"]
    mean_ratio = source["ratio_Al_over_Hg"]
    observed = source["absolute_ratio_slope_per_year"] / mean_ratio
    error = source["absolute_ratio_slope_standard_error"] / mean_ratio
    predicted = delta_k * alpha_rate
    propagated = abs(delta_k) * alpha_error
    return {
        "alpha_rate_per_year": alpha_rate, "alpha_standard_error": alpha_error,
        "predicted_Al_Hg_log_rate_per_year": predicted,
        "prediction_standard_error": propagated,
        "observed_Al_Hg_log_rate_per_year": observed,
        "observation_standard_error": error,
        "transfer_standardized_residual": (observed - predicted) / hypot(error, propagated),
        "zero_drift_standardized_residual": observed / error,
    }


if __name__ == "__main__":
    print(json.dumps(report(), indent=2))
