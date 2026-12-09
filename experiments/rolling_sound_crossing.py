"""Linear radiation response at a rolling dark sound-speed crossing (note 296)."""

import cmath
import math

SOUND = 1 / math.sqrt(3)


def background(scale):
    """Conformal Hubble rate and Einstein couplings in crossing-time units."""
    speed_squared = 1 / (1 + 2 * scale**6)
    dark_density = math.sqrt(3 * speed_squared)
    radiation_density = scale**-4
    hubble = scale * math.sqrt((dark_density + radiation_density) / 2)
    gravity_dark = 0.75 * scale**2 * dark_density * (1 - speed_squared)
    gravity_radiation = scale**2 * radiation_density
    return speed_squared, hubble, gravity_dark, gravity_radiation


def advance(rhs, state, step):
    """One classical RK4 step, with a real background and complex mode pair."""
    def displaced(slope, interval):
        return tuple(value + interval * rate for value, rate in zip(state, slope))

    first = rhs(state)
    second = rhs(displaced(first, step / 2))
    third = rhs(displaced(second, step / 2))
    fourth = rhs(displaced(third, step))
    return tuple(
        value + step * (a + 2*b + 2*c + d) / 6
        for value, a, b, c, d in zip(state, first, second, third, fourth)
    )


def crossing(wavenumber, steps):
    k = wavenumber
    width = k**(-2/5)

    def expansion(state):
        scale, = state
        return (scale * background(scale)[1],)

    # Integrate backward from the specified crossing to locate the launch slice.
    initial = (1.0,)
    for _ in range(steps // 2):
        initial = advance(expansion, initial, -2 * width / steps)
    scale, = initial
    speed = math.sqrt(background(scale)[0])
    state = (scale, 1.0, 1j * speed, 0j, 0j)

    def equations(state):
        scale, u, v, z, w = state
        c2, hubble, dark, radiation = background(scale)
        potential = -(dark*u + radiation*(z + 3*hubble*w/k)) / (k*k + 3*radiation)
        return (
            scale * hubble,
            -k*v - 9*hubble*c2*u + 3*radiation*(w-v)/k,
            k*c2*u - hubble*v + k*potential,
            -k*w,
            k*(SOUND*SOUND*z + 2*potential),
        )

    for _ in range(steps):
        state = advance(equations, state, 2 * width / steps)
    _, _, _, z, w = state
    forward_amplitude = abs(z - 1j*w/SOUND) / 2

    # Simpson quadrature retains the actual endpoints of the chirped driving wave.
    chirp = 2 * SOUND
    spacing = 2 * width / steps
    integral = 0j
    for index in range(steps + 1):
        time = -width + index * spacing
        weight = 1 if index in (0, steps) else 4 if index % 2 else 2
        integral += weight * cmath.exp(0.5j * k * chirp * time**2)
    estimate = 0.5 * abs(integral * spacing / 3) / (k * SOUND)
    return forward_amplitude, estimate


def main():
    for k in (512, 2048, 8192):
        # Fixed phase increment bounds RK4 dispersion for all three carriers.
        steps = 2 * math.ceil(24 * k**(3/5))
        coarse, _ = crossing(k, steps)
        fine, estimate = crossing(k, 2 * steps)
        print(f"k={k} steps={2*steps} exact={fine:.11g} Fresnel={estimate:.11g} "
              f"resolution={abs(fine-coarse)/fine:.3g} "
              f"estimate_error={abs(estimate-fine)/fine:.4g}")


if __name__ == "__main__":
    main()
