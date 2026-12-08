"""Reported molecular and atomic clock slopes at fixed atomic structure."""
import json
from math import sqrt

from experiments.optical_microwave import SOURCE
from experiments.ptb_clock import DATA


def report():
    inp = json.loads((DATA / "proton-clocks.json").read_text())
    optical, mixed = SOURCE["optical_ratio"], SOURCE["mixed_ratio"]
    hydrogen, krb, ion = inp["hydrogen"], inp["krb"], inp["h2plus"]
    # Fix the extra alpha sensitivity of each numerator in Rydberg units to zero.
    # E3/Cs removes the physical Cs response only for a common affine history.
    weight = -mixed["E3_alpha_sensitivity"] / optical["alpha_sensitivity"]
    reference = mixed["rate"] + weight * optical["rate"]
    h_mass = 1/(1+hydrogen["proton_electron_mass_ratio_rounded"])
    krb_mass = -krb["mass_sensitivity_electron_over_proton"]
    h_rate = (hydrogen["rate"]-reference) / h_mass
    h_sigma = (hydrogen["error"] + mixed["standard_error"]
               + abs(weight)*optical["standard_error"]) / h_mass
    ion_mass = abs(ion["mass_sensitivity_proton_over_electron"])
    return {
        "H_mass_rate_per_year": h_rate,
        "H_correlation_conservative_95_percent": [h_rate-1.96*h_sigma, h_rate+1.96*h_sigma],
        "KRb_reduced_mass_rate_per_year": (krb["rate"]-reference)/krb_mass,
        "KRb_statistical_scale_per_year": krb["stat_error"]/krb_mass,
        "KRb_systematic_scale_per_year": krb["systematic_error"]/krb_mass,
        "H2plus_later_minus_earlier_kHz": ion["later_khz"] - 1000*ion["earlier_mhz"],
        "H2plus_earlier_mass_fractional_scale": 1000*ion["earlier_error_mhz"]/(ion_mass*ion["later_khz"]),
        "H2plus_one_year_equal_epoch_fractional_target": ion_mass*1e-16/sqrt(2),
    }


if __name__ == "__main__":
    print(json.dumps(report(), indent=2))
