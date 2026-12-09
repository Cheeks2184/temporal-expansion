"""Compare the available Born–Infeld binding energy with the hydrogen 1S–2S line."""

import json
from math import gamma, pi, sqrt
from pathlib import Path


def compare():
    data_dir = Path(__file__).resolve().parents[1] / "data"
    line = json.loads((data_dir / "hydrogen-tension.json").read_text())
    field = json.loads((data_dir / "determinant-tension.json").read_text())
    permittivity = field["constants"]["epsilon0_F_m"]
    tension = line["tension_ceiling_J_m3"]
    charge = line["elementary_charge_C_exact"]
    planck = line["planck_J_s_exact"]
    field_limit = sqrt(tension / permittivity)
    core_radius = sqrt(charge / (4 * pi * permittivity * field_limit))

    # Integral of sqrt(1+y^4)-y^2 from zero to infinity in the field Hamiltonian.
    energy_integral = gamma(0.25) ** 2 / (6 * sqrt(pi))
    self_energy = 4 * pi * tension * core_radius**3 * energy_integral
    observed = planck * line["frequency_Hz"]
    energy_ratio = observed / (2 * self_energy)

    # With stable bending and subluminal electric waves, the limiting field can
    # be as large as sqrt(2) times the determinant scale. Bound the entire pair.
    causal_field_limit = sqrt(2) * field_limit
    causal_radius = sqrt(charge / (4 * pi * permittivity * causal_field_limit))
    causal_gap = (8 / 3) * charge * causal_field_limit * causal_radius

    # The self energy varies as tension^(1/4), while charge normalization stays fixed.
    return {
        "field_limit_V_m": field_limit,
        "core_radius_m": core_radius,
        "max_bound_gap_eV": 2 * self_energy / charge,
        "observed_gap_eV": observed / charge,
        "observed_uncertainty_eV": planck * line["uncertainty_Hz"] / charge,
        "observed_to_max_gap": energy_ratio,
        "necessary_tension_J_m3": tension * energy_ratio**4,
        "guarded_tension_over_ceiling": (energy_ratio / 2) ** 4,
        "causal_brane_max_gap_eV": causal_gap / charge,
        "causal_brane_guarded_tension_over_ceiling": (observed / (2 * causal_gap)) ** 4,
    }


if __name__ == "__main__":
    print(json.dumps(compare(), indent=2, allow_nan=False))
