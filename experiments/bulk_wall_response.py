"""Replay local source and clock identities for the planar wall, without fitted data."""
from decimal import Decimal, localcontext


def required_wall_mass(radius):
    # Fix the transition radius, target Hubble normalization and cell units to one.
    return radius**4 / (1 + radius**6).sqrt()


def reconstructed_bulk_energy(displacement):
    # Differentiate the wall mass in areal radius, independently of the closed
    # electric-energy formula. Suppress the common positive Einstein prefactor.
    radius = displacement ** (-Decimal(1) / 3)
    step = radius * Decimal('1e-17')
    return (required_wall_mass(radius + step) - required_wall_mass(radius - step)) / (
        2 * step * radius**3
    )


def first_and_second(function, point):
    step = point * Decimal('1e-11')
    left, center, right = function(point - step), function(point), function(point + step)
    return (right - left) / (2 * step), (right - 2 * center + left) / step**2


def replay():
    with localcontext() as context:
        context.prec = 85
        for z in map(Decimal, ('0.2', '0.5', '0.6', '0.75', '2')):
            x = z.sqrt()
            _, curvature = first_and_second(reconstructed_bulk_energy, x)
            expected = 15 * x * (1 - 2*z) / ((1 + z)**3 * (1 + z).sqrt())

            # The same wall mass must be inverted along b ~ 1/r^2 for magnetic flux.
            b = z ** (Decimal(1) / 3)
            slope, stiffness = first_and_second(
                lambda field: reconstructed_bulk_energy(field * field.sqrt()), b
            )
            speed_squared = b * stiffness / slope
            expected_speed = (1 + 56*z - 80*z*z) / (2*(1 + z)*(1 + 10*z))
            if max(abs(curvature - expected), abs(speed_squared - expected_speed)) > Decimal('1e-18'):
                raise ArithmeticError('The electric or magnetic mass reconstruction failed')
            print(f'z={z}  electric curvature={curvature:.9f}  magnetic v²={speed_squared:.9f}')

        # Test the open and closed line elements on the same moving trajectory
        # in an orthonormal electric plane, before any boundary-time conversion.
        for speed in map(Decimal, ('-0.6', '0', '0.9')):
            gamma = 1 / (1 - speed**2).sqrt()
            time, radial = gamma, gamma*speed
            electric = Decimal('0.8')
            open_interval = (1-electric**2) * (-time**2 + radial**2)
            displacement = electric / (1-electric**2).sqrt()
            if abs(-open_interval * (1 + displacement**2) - 1) > Decimal('1e-80'):
                raise ArithmeticError('Open-clock proper-time ratio changed under a radial boost')
        print('Three radial boosts recovered the normalized open clock.')


if __name__ == '__main__':
    replay()
