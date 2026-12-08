"""Material-frame acceleration and an exact arrival-order distance ceiling."""
import json
from math import expm1, log1p, sqrt
from pathlib import Path

from experiments.propagation import LIGHT_M_S, MPC_M

SOURCE = Path(__file__).resolve().parents[1] / "data" / "ngc4993.json"
JULIAN_YEAR_S = 365.25 * 86400


def speed_ratio(s):
    if s >= 1:
        raise ValueError("The material time direction must be timelike")
    return 1 / sqrt(1 - s)


def stiff_kernel(z, hubble_e):
    """First-order delay per unit D times present scalar velocity squared."""
    if z < 0 or hubble_e <= 0:
        raise ValueError("Expected a past source on an expanding branch")
    return expm1(4 * log1p(z)) / (8 * hubble_e)


def acceleration_ceiling_light_seconds(lag_max):
    if lag_max < 0:
        raise ValueError("Expected a nonnegative upper limit on the photon emission lag")
    return lag_max / (sqrt(3) - 1)


if __name__ == "__main__":
    data = json.loads(SOURCE.read_text())["inputs"]
    lag = data["assumed_max_source_lag_s"]
    redshift = data["host_heliocentric_redshift"]
    distance = data["sbf_luminosity_distance_mpc"] / (1 + redshift)**2
    followup_limit = acceleration_ceiling_light_seconds(lag + JULIAN_YEAR_S)
    print(f"Burst distance ceiling: {acceleration_ceiling_light_seconds(lag):.4f} light-seconds")
    print(f"One-year follow-up ceiling: {followup_limit / JULIAN_YEAR_S:.4f} light-years")
    print(f"Conditional host angular distance: {distance:.3f} Mpc")
    print(f"Host distance / follow-up ceiling: {distance * MPC_M / LIGHT_M_S / followup_limit:.4g}")
