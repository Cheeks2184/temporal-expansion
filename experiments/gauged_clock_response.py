"""Vary the cell action and the transverse Lagrangian independently of the wave reduction."""

from fractions import Fraction
from math import isclose, sqrt


def shifted(point, index, delta):
    result = list(point)
    result[index] += delta
    return result


def first_derivative(function, point, index, step=1e-5):
    return (function(*shifted(point, index, step)) -
            function(*shifted(point, index, -step))) / (2 * step)


def second_derivative(function, point, first, second, step=1e-4):
    values = []
    for sign in (1, -1):
        offset = shifted(point, first, sign * step)
        values.append(first_derivative(function, offset, second, step))
    return (values[0] - values[1]) / (2 * step)


def check_cell():
    # Winding and canonical phase momentum have different source and stress variations.
    length, volume_scale, winding, multiplier, eta, charge = 1.1, 0.9, 1.3, -0.7, 0.23, 2
    lapse, volume, connection = 1.2, 1.7, 0.08
    s = winding / volume
    z = 1 / sqrt(length**2 + (volume_scale * s)**2)
    clock_velocity = lapse * z + charge * connection

    def action(n_lapse, proper_volume, phase_velocity, potential):
        time_component = phase_velocity - charge * potential
        norm = time_component / n_lapse
        measure = sqrt(1 - (length * norm)**2) / volume_scale
        return (n_lapse * proper_volume * multiplier * measure
                + (eta - multiplier) * winding * time_component)

    point = [lapse, volume, clock_velocity, connection]
    current = -multiplier / (volume_scale**2 * s * z**2)
    energy, pressure = z * current, multiplier * z * s
    canonical = volume * (current + eta * s)
    expected = [-volume * energy, lapse * pressure, canonical, -charge * canonical]
    differences = [abs(first_derivative(action, point, i) - target)
                   for i, target in enumerate(expected)]
    assert max(differences) < 1e-7
    print(f"cell variation maximum absolute residual {max(differences):.3g}")


def check_transverse(extra_inertia):
    # Choose the transition and units z=rho=q=e=s=h_m=1, hence ell²=b²=1/2.
    # Differentiate the unreduced action in A, label velocity and compensator velocity.
    h = 0.25
    def lagrangian(potential, velocity, compensator_velocity):
        x = -1 + potential**2
        clock = -0.5 * sqrt(2 + x) + 0.5 * (1 - potential * velocity)
        projected = x + (1 - potential * velocity)**2 / (1 - velocity**2)
        dust = -sqrt(1 - compensator_velocity**2) + potential * compensator_velocity
        relative = ((1 - velocity * compensator_velocity)
                    / sqrt((1 - velocity**2) * (1 - compensator_velocity**2)) - 1)
        return clock + h * projected / 2 + dust + extra_inertia * relative

    point = [0.0, 0.0, 0.0]
    matrix = [[second_derivative(lagrangian, point, i, j) for j in range(3)]
              for i in range(3)]
    _, b, c = matrix[0]
    h11, h12, h22 = matrix[1][1], matrix[1][2], matrix[2][2]
    determinant = h11 * h22 - h12**2
    pole_squared = ((h22 * b*b - 2 * h12*b*c + h11 * c*c) / determinant
                    - matrix[0][0])
    expected = 3.5 if extra_inertia == 0 else 5/6
    assert isclose(pole_squared, expected, abs_tol=2e-6)
    print(f"entrainment={extra_inertia:g}, total squared gap={pole_squared:.8f}")



def longitudinal_determinant(rate):
    """Use the three coordinates of the reduced quadratic action for the k=10 witness."""
    a = stiffness = Fraction(1, 2)
    inertia = Fraction(1, 4)
    electric = 100
    # Here R and the compensator inertia are one. The matrix is
    # T r² + (S - S-transpose) r - V for L=(vTv + 2vSx + xVx)/2.
    mixing = (-electric * a + a + inertia) * rate
    label_stiffness = stiffness * a + electric * a*a - 2 * a*a
    pp = electric * rate**2 + stiffness - inertia
    xx = inertia * rate**2 - label_stiffness
    mm = rate**2
    return (pp * (xx * mm - a*a)
            - mixing * (-mixing * mm + a * rate)
            - rate * (mixing * a - xx * rate))


def check_longitudinal():
    left = longitudinal_determinant(1)
    right = longitudinal_determinant(2)
    assert left == Fraction(-247, 8) and right == Fraction(12595, 16)
    lo, hi = 1.0, 2.0
    for _ in range(45):
        rate = (lo + hi) / 2
        if longitudinal_determinant(rate) < 0:
            lo = rate
        else:
            hi = rate
    print(f"longitudinal determinant endpoints {left}, {right}; growing rate/k {(lo+hi)/2:.8f}")


if __name__ == "__main__":
    check_cell()
    for strength in (0, 1):
        check_transverse(strength)
    check_longitudinal()
