"""Check the constant two-cone model using the GW170817 source window.

All delays are observed-frame seconds in the paper's nearby-source approximation.
"""

from math import factorial

LIGHT_M_S = 299_792_458
MPC_M = 3.085677581491367e22


def cone_split(arrival_lag_s, emission_lag_s, distance_mpc):
    """Return (v_gw - c)/c assuming photons move at c along the shared path."""
    flight_time = distance_mpc * MPC_M / LIGHT_M_S
    if flight_time <= 0:
        raise ValueError("distance must be positive")
    excess = (arrival_lag_s - emission_lag_s) / flight_time
    if excess >= 1:
        raise ValueError("the inferred GW flight time must be positive")
    # Solving the delay equation directly avoids subtracting nearly equal speeds.
    return excess / (1 - excess)


def lattice_leading_coefficient(distance):
    """Compute the first possible path coefficient by iterating the Laplacian."""
    if not isinstance(distance, int) or distance < 0:
        raise ValueError("distance must be a nonnegative integer")
    sites = {0: 1}
    for _ in range(distance):
        radius = max(sites) + 1
        sites = {
            n: sites.get(n - 1, 0) - 2 * sites.get(n, 0) + sites.get(n + 1, 0)
            for n in range(-radius, radius + 1)
        }
    return sites[distance], factorial(2 * distance)


if __name__ == "__main__":
    for emitted in (0, 10):
        print(f"Source delay {emitted} s: relative speed {cone_split(1.74, emitted, 26):+.4e}")
    numerator, denominator = lattice_leading_coefficient(12)
    print(f"Site 12 first response coefficient: {numerator}/{denominator}")
