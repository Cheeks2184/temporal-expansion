"""Finite-window bounds for a coherent site-quadrature readout, in units c=1."""
from dataclasses import dataclass
from math import cos, pi

from experiments.lattice_beat import center_carrier


@dataclass(frozen=True)
class Readout:
    ratio_interval: tuple[float, float]
    amplitude_floor: float
    max_phase_increment: float


def readout(lower, upper, beta, spacing, bandwidth, crossings, phase_error):
    """Half bandwidth is in inverse length, phase error in radians per beat sample."""
    if not 0 < lower < upper or not 0 < beta < 1 or spacing <= 0:
        raise ValueError("Require ordered positive gaps and moving site crossings")
    if bandwidth < 0 or phase_error < 0 or not isinstance(crossings, int) or crossings < 1:
        raise ValueError("Require nonnegative errors and a positive number of crossings")
    step = spacing/beta
    duration = crossings*step
    detunings = [bandwidth**2/(2*m) for m in (lower, upper)]
    cone_angle = max(detunings)*duration
    if cone_angle >= pi/2:
        raise ValueError("Window too long to certify a nonzero center amplitude")
    floor = cos(cone_angle)
    moving = center_carrier(upper, beta, spacing) - center_carrier(lower, beta, spacing)
    rest = upper-lower
    bias = sum(detunings) + 2*phase_error/duration
    increment = (max(abs(moving), rest) + sum(detunings)/floor)*step + 2*phase_error
    if increment >= pi or bias >= min(moving, rest):
        raise ValueError("Unwrapping or a positive denominator is uncertified")
    return Readout(((moving-bias)/(rest+bias), (moving+bias)/(rest-bias)),
                   floor, increment)


if __name__ == "__main__":
    for gap in (1, 2):
        result = readout(gap, gap+1, 0.6, 0.1, 0.01, 36000, 0.1)
        print(f"gaps {gap},{gap+1}: {result}")
