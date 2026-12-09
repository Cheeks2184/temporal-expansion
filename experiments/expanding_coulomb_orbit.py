"""Einstein and planar Coulomb material transfer in Newtonian gauge, T=v=1."""

from math import exp, log, sqrt


OMEGA_INITIAL = 1 / sqrt(8)
WAVE_NUMBER = OMEGA_INITIAL / 2
INITIAL_ENERGY = 1 / sqrt(2)
# Friedmann's equation calibrates 4πG using the specified initial H/Ω.
FOUR_PI_G = 1.5 * (OMEGA_INITIAL / 200) ** 2 / INITIAL_ENERGY
END_EFOLDS = log(2) / 6


def dot(left, right):
    """Complex numbers store two real Cartesian components in the orbital plane."""
    return (left.conjugate() * right).real


def local_quantities(efolds, state):
    position, momentum, displacement, impulse, potential = state
    radius = abs(position)
    kinetic = sqrt(1 + 1 / radius**2 + abs(momentum) ** 2)
    energy = kinetic - 1 / radius
    hubble = sqrt(2 * FOUR_PI_G * energy / 3)
    speed = momentum / kinetic
    force = (1 / (kinetic * radius**4) - 1 / radius**3) * position
    wave_squared = WAVE_NUMBER**2 * exp(-2 * efolds)
    density = dot(speed, impulse) - dot(force, displacement)
    comoving_density = density + 3 * hubble * dot(momentum, displacement)
    return radius, kinetic, energy, hubble, speed, force, wave_squared, comoving_density


def derivative(efolds, state):
    position, momentum, displacement, impulse, potential = state
    radius, kinetic, _, hubble, speed, force, k2, _ = local_quantities(efolds, state)

    # Differentiate D and the radial force at fixed local normal momentum.
    radial_projection = dot(position, displacement)
    delta_kinetic = (dot(momentum, impulse) - radial_projection / radius**4) / kinetic
    delta_speed = (impulse - speed * delta_kinetic) / kinetic
    force_coefficient = 1 / (kinetic * radius**4) - 1 / radius**3
    delta_coefficient = (
        (3 / radius**5 - 4 / (kinetic * radius**6)) * radial_projection
        - delta_kinetic / (kinetic**2 * radius**4)
    )
    delta_force = force_coefficient * displacement + delta_coefficient * position

    # The momentum constraint advances Φ. The energy constraint is a separate check.
    potential_rate = FOUR_PI_G * dot(momentum, displacement) - hubble * potential
    rates = (
        speed,
        force - 3 * hubble * momentum,
        delta_speed + potential * speed,
        delta_force - kinetic * k2 * displacement - 3 * hubble * impulse
        + potential * force + 3 * potential_rate * momentum,
        potential_rate,
    )
    return tuple(rate / hubble for rate in rates)


def shifted(state, direction, step):
    return tuple(value + step * rate for value, rate in zip(state, direction))


def transfer(steps):
    position = sqrt(2) + 0j
    momentum = 1j / sqrt(2)
    state = (position, momentum, position, 0j, 0.0)
    *_, k2, density = local_quantities(0, state)
    initial_contrast = density / INITIAL_ENERGY
    state = (*state[:-1], -FOUR_PI_G * density / k2)
    step = END_EFOLDS / steps
    constraint_error = angular_error = radial_error = max_omega = 0.0
    min_radius = float("inf")

    for idx in range(steps + 1):
        efolds = idx * step
        position, momentum, _, _, potential = state
        radius, _, energy, _, speed, _, k2, density = local_quantities(efolds, state)
        # Normalize the constraint by the magnitudes of its two sides, with an
        # initial-amplitude floor for any passage through a density node.
        gravity_source = FOUR_PI_G * density
        potential_term = k2 * potential
        scale = max(abs(gravity_source), abs(potential_term), FOUR_PI_G * INITIAL_ENERGY * abs(initial_contrast))
        constraint_error = max(constraint_error, abs(gravity_source + potential_term) / scale)
        angular_density = (position.conjugate() * momentum).imag
        angular_error = max(angular_error, abs(exp(3 * efolds) * angular_density - 1))
        circular_radius = angular_density * sqrt(1 + angular_density**2)
        radial_error = max(radial_error, abs(radius / circular_radius - 1))
        max_omega = max(max_omega, abs((position.conjugate() * speed).imag) / radius**2)
        min_radius = min(min_radius, radius)
        if idx == steps:
            break
        first = derivative(efolds, state)
        second = derivative(efolds + step / 2, shifted(state, first, step / 2))
        third = derivative(efolds + step / 2, shifted(state, second, step / 2))
        fourth = derivative(efolds + step, shifted(state, third, step))
        state = tuple(
            value + step * (a + 2 * b + 2 * c + d) / 6
            for value, a, b, c, d in zip(state, first, second, third, fourth)
        )
    return density / (energy * initial_contrast), constraint_error, angular_error, radial_error, min_radius, max_omega


if __name__ == "__main__":
    for steps in (1024, 2048, 4096):
        gain, constraint, charge, drift, radius, omega = transfer(steps)
        print(f"steps={steps} signed_gain={gain:.9f} constraint={constraint:.3g} "
              f"charge_error={charge:.3g} radial_drift={drift:.6f} "
              f"min_radius={radius:.6f} max_angular_rate={omega:.6f}")
