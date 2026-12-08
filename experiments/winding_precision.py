"""Two primitive winding families near coasting; all times are log proper time."""
from math import cos, expm1, log1p, pi, remainder, sin, sqrt

BETA = 0.02
ALPHA = (sqrt(5) - 1) / 2


def return_errors(n, y, turns=1):
    # Solve directly for log epoch *difference* from coasting. Subtracting
    # two long reception times would lose the small translation residual.
    ell = turns * 2 * pi * ALPHA
    shift = remainder(n * ell, 2 * pi)
    phase = remainder(n * y, 2 * pi)
    amplitude = BETA / n**3

    def ripple(u):
        return sin(2 * u) / 2 - sin(u)

    def log_g(u):
        return log1p(amplitude * (cos(2 * u) - cos(u)))

    d = 0.
    for _ in range(12):
        d = amplitude / n * (ripple(phase) - ripple(phase + shift + n * d))
    offset = phase + shift + n * d
    log_duration = log1p(expm1(d) / -expm1(-ell))
    log_redshift = d + log_g(phase) - log_g(offset)
    return log_duration, log_redshift


def bounds(n):
    amplitude = BETA / n**3
    low = 1 - 2 * amplitude
    r = abs(remainder(n * ALPHA, 1))
    ell = 2 * pi * ALPHA
    d = 4 * pi * amplitude * r / (n * low)
    time = d / -expm1(d - ell)
    frequency = d + (6 * pi * amplitude * r + 3 * n * amplitude * d) / low
    return time, frequency


def verify():
    for n in (5, 13, 34, 55, 89):
        t_bound, z_bound = bounds(n)
        for j in range(97):
            timing, shift = return_errors(n, 2 * pi * j / (97 * n))
            assert abs(timing) <= t_bound and abs(shift) <= z_bound
        print(n, "duration and redshift log bounds", t_bound, z_bound,
              "acceleration gap", 3 * BETA / n)
    assert abs(return_errors(55, 0., 61)[1]) > 10 * bounds(55)[1]


if __name__ == "__main__":
    verify()
