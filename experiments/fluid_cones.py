"""Local characteristics in Einstein proper time, in units c = hbar = 1."""
from dataclasses import dataclass
from math import sqrt


@dataclass(frozen=True)
class FluidPoint:
    kinetic: float
    gradient: float
    deceleration: float
    speeds: tuple[float, float, float, float]


def fluid_point(coupling, velocity, density, pressure, sound_squared):
    """Material density and pressure enter before variation of the Einstein lapse."""
    b_squared = 1 - coupling * velocity**2
    if b_squared <= 0 or density <= 0 or pressure < 0 or not 0 <= sound_squared <= 1:
        raise ValueError("Require a regular material metric and physical fluid state")
    b = sqrt(b_squared)
    kinetic = 1 + coupling * density / b**3
    gradient = 1 - coupling * pressure / b
    if min(kinetic, gradient) <= 0:
        raise ValueError("Scalar kinetic and gradient terms must both be positive")
    rho = velocity**2 / 2 + density / b
    total_pressure = velocity**2 / 2 + b * pressure
    q_einstein = (rho + 3 * total_pressure) / (2 * rho)
    q_material = q_einstein + 3 * coupling * velocity**2 / b_squared * gradient / kinetic
    return FluidPoint(kinetic, gradient, q_material,
                      (1.0, b, sqrt(gradient / kinetic), b * sqrt(sound_squared)))


def compressed_state(offset):
    """Fixed k=1, fixed affine EOS, with different scalar charges at each offset."""
    if not 0 <= offset < 0.75:
        raise ValueError("Offset outside the positive-density family")
    s = 0.75 - offset
    density = (1 - s) / s**1.5
    surface_density = 0.25 / 0.75**1.5
    pressure = 0.8 * (density - surface_density)
    return fluid_point(-1, sqrt((1 - s) / s), density, pressure, 0.8)


if __name__ == "__main__":
    for d in (0.01, 0.001, 0.0001, 0):
        point = compressed_state(d)
        spread = max(point.speeds) / min(point.speeds)
        print(f"d={d:g}  q_m={point.deceleration:.9f}  four-wave spread={spread:.9f}")
