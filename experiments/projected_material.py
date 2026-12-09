"""Replay the finite bright-gap spectrum and the exact-fluid potential transfer."""

from math import cosh, exp, log, sqrt


def low_energy(x, penalty, upper):
    """Bracket the two low roots using the uncoupled projected energies (m=1)."""
    q = 1 + x * x
    c = 1 / sqrt(q)
    t_squared = x * x / q
    bright_energy = penalty * q
    assert bright_energy > c
    if x == 0:
        return c if upper else -c
    lo, hi = (0, c) if upper else (-1.0, -c)
    for _ in range(60):
        energy = (lo + hi) / 2
        residual = (energy**2 - c**2) * (energy - bright_energy) - t_squared * energy
        if (residual > 0) == upper:
            lo = energy
        else:
            hi = energy
    return (lo + hi) / 2


DURATION = log(2) / 6


def conformal_rate(y):
    """Return the conformal Hubble rate relative to its value at x=1."""
    x = exp(-3 * y)
    density_ratio = sqrt(2) * x / sqrt(1 + x * x)
    return exp(y) * sqrt(density_ratio)


def evolve_potential(steps):
    """Fourth-order Runge–Kutta in log scale factor with a fixed comoving k."""
    k = 60 * conformal_rate(DURATION)
    step = DURATION / steps
    potential, slope = 1.0, 0.0

    def acceleration(y, value, derivative):
        x_squared = exp(-6 * y)
        w = -x_squared / (1 + x_squared)
        friction = (5 + 15 * w) / 2
        source = -3 * w * (k / conformal_rate(y))**2 - 6 * w
        return source * value - friction * derivative

    for i in range(steps):
        y = i * step
        v1 = slope
        a1 = acceleration(y, potential, v1)
        v2 = slope + step * a1 / 2
        a2 = acceleration(y + step / 2, potential + step * v1 / 2, v2)
        v3 = slope + step * a2 / 2
        a3 = acceleration(y + step / 2, potential + step * v2 / 2, v3)
        v4 = slope + step * a3
        a4 = acceleration(y + step, potential + step * v3, v4)
        potential += step * (v1 + 2 * v2 + 2 * v3 + v4) / 6
        slope += step * (a1 + 2 * a2 + 2 * a3 + a4) / 6
    return potential


if __name__ == "__main__":
    # A finite penalty shifts both levels in the same direction at first order.
    for x in (0.25, 1.0, 2.0):
        q = 1 + x * x
        c = 1 / sqrt(q)
        for penalty in (100.0, 1000.0):
            upper = low_energy(x, penalty, True)
            lower = low_energy(x, penalty, False)
            shift = penalty * ((upper + lower) / 2)
            expected = -x * x / (2 * q * q)
            assert abs(shift - expected) < 2 / penalty**2
            assert abs(upper - lower - 2 * c) < 2 / penalty**2
            print(f"x={x:g}, Γ/m={penalty:g}, scaled mean shift={shift:.9f}")
    coarse = evolve_potential(256)
    fine = evolve_potential(512)
    lower_bound = cosh(60 * DURATION)
    assert fine > lower_bound and abs(coarse - fine) / fine < 2e-7
    density_gain = fine / conformal_rate(DURATION)**2
    print(f"potential {coarse:.6f}, {fine:.6f}; lower bound {lower_bound:.6f}")
    print(f"comoving density gain {density_gain:.6f}")
