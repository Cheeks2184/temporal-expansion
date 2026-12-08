"""Compare a single vacuum tension with external laboratory fields, in SI."""
import json
from math import pi, sqrt
from pathlib import Path


def main():
    path = Path(__file__).resolve().parents[1] / "data" / "determinant-tension.json"
    data = json.loads(path.read_text())
    constants = data["constants"]
    c = constants["c_m_s"]
    eps = constants["epsilon0_F_m"]
    cosmo = data["cosmology"]

    def vacuum_density(hubble, fraction):
        rate = 1000 * hubble / constants["Mpc_m"]
        return fraction * 3 * rate**2 * c**2 / (8 * pi * constants["G_SI"])

    cap = vacuum_density(cosmo["envelope_H0"], cosmo["envelope_Omega_Lambda"])
    central = vacuum_density(cosmo["H0_km_s_Mpc"], 1 - cosmo["Omega_m"])
    field_cap = sqrt(cap / eps)
    ptb = data["ptb"]
    gap_field = ptb["nominal_gap_voltage_V"] / (ptb["gap_nm"] * 1e-9)

    # Both field vectors matter. The scalar bound can be vacuous even when
    # an independently calibrated parallel component rules out the model.
    acme = data["acme"]
    electric = 100 * min(acme["external_E_V_per_cm"])
    magnetic = 1e-7 * max(acme["operating_B_mG"])
    guarded_e = electric / 2
    guarded_b = 10 * magnetic
    scalar_raw = eps * (electric**2 - (c * magnetic)**2)
    scalar_guard = eps * (guarded_e**2 - (c * guarded_b)**2)
    for name, value in {
        "cosmological envelope J/m3": cap,
        "Planck central field V/m": sqrt(central / eps),
        "envelope field V/m": field_cap,
        "PTB gap field V/m": gap_field,
        "PTB electrostatic density J/m3": eps * gap_field**2,
        "PTB electrostatic ratio": eps * gap_field**2 / cap,
        "PTB necessary path-transverse B mT": 1e3 * sqrt(gap_field**2 - field_cap**2) / c,
        "ACME nominal scalar ratio": scalar_raw / cap,
        "ACME guarded scalar RHS J/m3": scalar_guard,
        "ACME guarded aligned ratio": eps * guarded_e**2 / cap,
        "ACME minimum abs(cos theta) for 100-fold guard": 10 * field_cap / guarded_e,
    }.items():
        print(f"{name}: {value:.10g}")

    assert scalar_raw > 100 * cap and scalar_guard < 0
    assert 0 < 10 * field_cap / guarded_e < 1


if __name__ == "__main__":
    main()
