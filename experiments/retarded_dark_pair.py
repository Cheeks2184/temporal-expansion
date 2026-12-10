"""Finite-time scalar exchange for note 404, in units of g²/E²."""

from cmath import exp
from math import sin, sqrt


def average_carrier(frequency, duration):
    """Mean of exp(i frequency z) over 0 <= z <= duration."""
    half_phase = frequency * duration / 2
    if half_phase == 0:
        return 1.0
    return exp(1j * half_phase) * sin(half_phase) / half_phase


def channel(drive, natural, duration):
    """Project the driven and two freely launched carriers at the output."""
    denominator = natural**2 - drive**2
    upper = (1 + drive / natural) * average_carrier(drive - natural, duration)
    lower = (1 - drive / natural) * average_carrier(drive + natural, duration)
    return (1 - (upper + lower) / 2) / denominator


def quartet(duration):
    if duration <= 0:
        raise ValueError("ET must be positive")
    return channel(2, sqrt(2), duration) + 2 * channel(0, 1, duration)


if __name__ == "__main__":
    for duration in (10, 50, 100):
        measured = quartet(duration)
        bound = (4 + 3 / sqrt(2)) / duration
        print(f"ET={duration}: coefficient={measured:.8f}, "
              f"|coefficient - 3/2|={abs(measured - 1.5):.8f}, bound={bound:.8f}")
