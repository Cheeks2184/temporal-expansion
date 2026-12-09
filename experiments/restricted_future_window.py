"""Future hierarchy on a flat illustrative dust plus restricted rolling background."""

from math import pi, sqrt


def diagnostics(a, hubble_today, matter_fraction, y_today, planck_mass):
    """Return q, E₂/H and |d ln E₂/d ln a| in natural matter-frame units."""
    transition_ratio = (1 - y_today) / y_today
    x = transition_ratio * a**6
    plateau_fraction = (1 - matter_fraction) / sqrt(y_today)
    dark_fraction = plateau_fraction / sqrt(1 + x)
    dust_fraction = matter_fraction / a**3
    hubble_squared_ratio = dust_fraction + dark_fraction
    deceleration = (dust_fraction + dark_fraction * (x - 2) / (1 + x)) / (
        2 * hubble_squared_ratio
    )
    plateau_density = 3 * planck_mass**2 * hubble_today**2 * plateau_fraction
    energy = (30 * pi * plateau_density)**0.25 / (1 + x)**0.75
    hubble = hubble_today * sqrt(hubble_squared_ratio)
    return deceleration, energy / hubble, 4.5 * x / (1 + x)


def crossing(function, low, high):
    """Bisect a sign change on a logarithmic scale."""
    low_value = function(low)
    if low_value * function(high) >= 0:
        raise ValueError("The proposed interval must bracket a crossing.")
    for _ in range(80):
        middle = sqrt(low * high)
        if function(middle) * low_value > 0:
            low = middle
        else:
            high = middle
    return sqrt(low * high)


if __name__ == "__main__":
    # Rounded, explicitly illustrative background. H0 and M are energies in eV.
    parameters = (1.44e-33, 0.31, 0.85, 2.435e27)
    acceleration_end = crossing(lambda a: diagnostics(a, *parameters)[0], 1, 3)
    hierarchy_end = crossing(lambda a: diagnostics(a, *parameters)[1] - 1, 1e8, 1e12)
    for a in (1, acceleration_end, hierarchy_end):
        q, ratio, rate = diagnostics(a, *parameters)
        print(f"a={a:.9g}  q={q:.9g}  E2/H={ratio:.9g}  |dlnE2/dlna|={rate:.9g}")
