"""Homogeneous disformal dust and a finite-redshift timing inequality."""
import json
from math import expm1, log1p

from experiments.disformal import JULIAN_YEAR_S, SOURCE
from experiments.propagation import LIGHT_M_S, MPC_M


def sustained_ceiling_light_seconds(z, lag_max):
    if z <= 0 or lag_max < 0:
        raise ValueError("A positive cosmological redshift and nonnegative source lag are required")
    span = log1p(z)
    half = span / 2
    # At tiny redshift the subtraction of the mean speed from one loses digits.
    if half < 1e-3:
        deficit = half * (1/2 - half/6 + half**2/24 - half**3/120)
    else:
        deficit = 1 + expm1(-half) / half
    return lag_max * (span + 1 / deficit)


def rolling_zero_charge(r):
    """Return K and the material deceleration parameter on the rolling branch."""
    if not 0 < r < 1:
        raise ValueError("The rolling branch needs a regular interior point")
    return (1 - r) * (1 + r), -1 - 3*r*r/(1 + r*r)


if __name__ == "__main__":
    data = json.loads(SOURCE.read_text())["inputs"]
    z = data["host_flow_corrected_redshift"]
    lag = data["assumed_max_source_lag_s"]
    print(f"Burst angular-distance ceiling: {sustained_ceiling_light_seconds(z, lag):.2f} light-seconds")
    followup = sustained_ceiling_light_seconds(z, lag + JULIAN_YEAR_S)
    host = data["sbf_luminosity_distance_mpc"] / (1 + z)**2
    print(f"Follow-up ceiling: {followup/JULIAN_YEAR_S:.2f} light-years")
    print(f"Conditional host / follow-up ceiling: {host * MPC_M / LIGHT_M_S / followup:.4g}")
