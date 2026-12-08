"""Sharp single-component density and radial expansion envelopes in flat GR."""
from math import hypot, sqrt

from experiments.lapse_volume import logistic_family, sound_speed_squared


def density_ceiling(z, y0, subluminal):
    """Maximum rho(z)/rho0 at y0=-w0 for positive redshift."""
    if not (0 < y0 < 1 and z >= 0):
        raise ValueError("requires 0 < -w0 < 1 and z >= 0")
    volume = (1 + z)**3
    if not subluminal:
        # Limit as the coefficient of the scalar kinetic term approaches zero.
        return volume / (1 - y0 + y0 * volume)
    initial_v = y0 / sqrt(1 - y0**2)
    v = initial_v * volume
    y = v / hypot(1, v)
    return (1 + y0) / y0 * y / (1 + y)


def maximum_radial_ratio(z1, z2, y0, subluminal):
    # Equality dynamics maximizes the density integral on *the interval*.
    return sqrt(density_ceiling(z2, y0, subluminal) /
                density_ceiling(z1, y0, subluminal))


if __name__ == "__main__":
    z1, z2 = 0.51, 2.33
    for causal, expected in [(False, 1.22461069), (True, 1.07023768)]:
        ratio = maximum_radial_ratio(z1, z2, 1/3, causal)
        assert abs(ratio - expected) < 1e-8
        print(f"subluminal={causal}, H({z2})/H({z1}) supremum={ratio:.8f}")
    y0 = 0.8
    transition = (y0 / (1 - y0))**(1/6)
    _, _, rho0 = logistic_family(1, transition, 2)
    for z in (0, 0.1, z1, z2, 4):
        w, derivative, rho = logistic_family(1 / (1 + z), transition, 2)
        assert 0 < sound_speed_squared(w, derivative) <= 1
        bound = density_ceiling(z, y0, True)
        assert rho / rho0 <= bound + 1e-12
        print(f"z={z:.2f}, density ceiling={bound:.7f}, logistic={rho/rho0:.7f}")
