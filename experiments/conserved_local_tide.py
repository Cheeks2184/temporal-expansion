"""Short-time tide relative to the measured dust-comoving density of a weak source."""

from math import sqrt

from experiments.restricted_eg import CALIBRATIONS


def background(a, matter, y):
    dust = matter / a**3
    denominator = y + (1 - y) * a**6
    dark = (1 - matter) / sqrt(denominator)
    speed_sq = y / denominator
    dark_enthalpy = dark * (1 - y) * a**6 / denominator
    return dust, dark_enthalpy, speed_sq, a * sqrt(dust + dark)


def conformal_rhs(values, matter, y, k):
    a, potential, delta_m, u_m, d, u = values
    dust, enthalpy, speed, hubble = background(a, matter, y)
    phi_rate = -hubble * potential + 1.5 * a**2 * (dust * u_m + enthalpy * u)
    # c_a^2=3w for the restricted background, distinct from c_s^2=-w.
    rest_d = d + 3 * hubble * u
    density_rate = -k**2 * u + 3 * phi_rate - 12 * hubble * speed * rest_d
    velocity_rate = -hubble * u + speed * rest_d + potential
    return (a * hubble, phi_rate, -k**2 * u_m + 3 * phi_rate,
            -hubble * u_m + potential, density_rate, velocity_rate)


def integrate(matter, y, k, duration, steps):
    # H0=1, present critical density=1, k in H0 units with light speed one.
    # u=theta/k^2; d is the longitudinal-gauge dark contrast divided by 1+w.
    amplitude = 1e-4
    state = (1.0, -1.5 * matter * amplitude / k**2, amplitude, 0.0, 0.0, 0.0)

    def rhs(values):
        # Convert the common conformal fluid equations to matter proper time.
        return tuple(value / values[0] for value in conformal_rhs(values, matter, y, k))

    def shift(values, rate, interval):
        return tuple(x + interval * dx for x, dx in zip(values, rate))

    dt = duration / steps
    for _ in range(steps):
        first = rhs(state)
        second = rhs(shift(state, first, dt / 2))
        third = rhs(shift(state, second, dt / 2))
        fourth = rhs(shift(state, third, dt))
        state = tuple(x + dt * (i + 2*j + 2*l + m) / 6
                      for x, i, j, l, m in zip(state, first, second, third, fourth))
    a, potential, delta_m, u_m, d, u = state
    dust, enthalpy, _, hubble = background(a, matter, y)
    source = dust * (delta_m + 3 * hubble * u_m)
    poisson_dust = -1.5 * a**2 * source / k**2
    metric_excess = (potential - poisson_dust) / poisson_dust
    dark_excess = enthalpy * (d + 3 * hubble * u) / source
    return metric_excess, dark_excess


def main():
    vacuum, rolling = CALIBRATIONS["shared"]
    matter, y = rolling
    expected = 0.75 * (1 - matter) * (1 - y)
    print(f"Quadratic coefficient in H0 units: {expected:.10f}")
    for k in (10, 50, 100):
        for duration in (0.0002, 0.0001, 0.00005):
            coarse, _ = integrate(*rolling, k, duration, 8)
            fine, density = integrate(*rolling, k, duration, 16)
            control, _ = integrate(*vacuum, k, duration, 16)
            response = fine / duration**2
            print(f"k={k} t={duration:.5g}: metric {response:.9f}, "
                  f"density {density / duration**2:.9f}, vacuum excess {control:.3g}")
            if abs(coarse / fine - 1) >= 1e-4 or abs(density / fine - 1) >= 1e-4:
                raise ArithmeticError("Refinement or Poisson constraint failed")
            if abs(control) >= 1e-10:
                raise ArithmeticError("Vacuum constraint failed")
            if duration == 0.00005 and abs(response / expected - 1) >= 0.002:
                raise ArithmeticError("Short-time coefficient failed")


if __name__ == "__main__":
    main()
