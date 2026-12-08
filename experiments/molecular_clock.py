"""Retrospective leading-order SF6/optical mass contrast under common affine histories."""

import json
from math import hypot

from experiments.optical_microwave import SOURCE
from experiments.ptb_clock import DATA


def report():
    mol = json.loads((DATA / "sf6-2008.json").read_text())
    opt, mixed = SOURCE["optical_ratio"], SOURCE["mixed_ratio"]
    # Subtract the two Cs-denominated *physical rates*. Their Cs response
    # cancels; their experimental calibration errors remain.
    alpha_per_opt = 1 / opt["alpha_sensitivity"]
    delta_k = mol["molecular_alpha_K_in_Rydberg_units"] - mixed["E3_alpha_sensitivity"]
    alpha_weight = -delta_k * alpha_per_opt
    mass_response = mol["molecular_mass_K_in_Rydberg_units"]
    estimate = (mol["rate"] - mixed["rate"] + alpha_weight * opt["rate"]) / mass_response
    scale = abs(mass_response)
    return {
        "effective_molecular_mass_over_electron_log_rate_per_year": estimate,
        "molecular_statistical_error_contribution_per_year": mol["stat_error"] / scale,
        "molecular_systematic_error_scale_per_year": mol["estimated_systematic_slope_error"] / scale,
        "atomic_error_contribution_uncorrelated_example_per_year": hypot(
            mixed["standard_error"], alpha_weight * opt["standard_error"]
        ) / scale,
    }


if __name__ == "__main__":
    print(json.dumps(report(), indent=2))
