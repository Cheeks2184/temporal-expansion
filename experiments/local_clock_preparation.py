"""Synthetic static-winding and driven local-density checks for notes 421–422."""

from math import hypot, pi, sin, sqrt


def static_check():
    # Unit A, b, proper box volume and minimum lapse; use a midpoint grid.
    lapse_sq = [1 + 0.01 * sin(pi * (i + 0.5) / 4096) ** 2 for i in range(4096)]

    def winding(rate):
        return sum(sqrt(n2 - rate**2) for n2 in lapse_sq) / (len(lapse_sq) * rate)

    threshold = winding(1.0)
    if abs(threshold - 0.2 / pi) > 2e-9 or not 0.05 < threshold < 0.08:
        raise ArithmeticError("Static minimum-winding check failed")
    lo, hi = 0.5, 1.0
    for _ in range(60):
        rate = (lo + hi) / 2
        if winding(rate) > 0.08:
            lo = rate
        else:
            hi = rate
    if abs(winding(rate) - 0.08) > 1e-12:
        raise ArithmeticError("Regular clock failed its winding constraint")
    print(f"Minimum winding {threshold:.10f}, rate at winding 0.08: {rate:.10f}")


def forced_check(speed, duration):
    # Integrate conservation of energy and momentum for unit potential amplitude,
    # unit physical wavenumber and density in units of background enthalpy.
    # v is the coefficient of the velocity divergence; the static density is -1/c².
    steps = 2048
    dt = duration / steps

    def rhs(t, density, velocity_divergence):
        return -velocity_divergence + 3 / duration, t / duration + speed**2 * density

    density = velocity = 0.0
    for i in range(steps):
        t = i * dt
        a, b = rhs(t, density, velocity)
        c, d = rhs(t + dt / 2, density + dt * a / 2, velocity + dt * b / 2)
        e, f = rhs(t + dt / 2, density + dt * c / 2, velocity + dt * d / 2)
        g, h = rhs(t + dt, density + dt * e, velocity + dt * f)
        density += dt * (a + 2*c + 2*e + g) / 6
        velocity += dt * (b + 2*d + 2*f + h) / 6
    # After turn-off of the growth rate, the continuing solution has D'=-div(v).
    amplitude = hypot(1 + speed**2 * density, speed * velocity)
    phase = speed * duration / 2
    predicted = (1 + 3 * speed**2) * abs(sin(phase) / phase)
    if abs(amplitude - predicted) > 1e-9:
        raise ArithmeticError("Post-ramp density amplitude failed")
    print(f"c={speed:g}, ckT={2*phase:.8f}, relative residual {amplitude:.10f}")


if __name__ == "__main__":
    static_check()
    for speed in (0.3, 0.8):
        for phase_length in (0.05, 2.0, 2 * pi, 7.5):
            forced_check(speed, phase_length / speed)
