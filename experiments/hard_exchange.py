"""Exact dimensionless quartet arithmetic for note 403 (E = M_P = 1)."""
from fractions import Fraction


def direct_exchange(invariants):
    """Compare trace-reversed contraction with the crossed Mandelstam form."""
    s, t, u = map(Fraction, invariants)
    if s + t + u or not all((s, t, u)):
        raise ValueError("Three nonzero massless invariants with zero sum are required")
    total = Fraction(0)
    for pole, first, second in ((s, t, u), (t, u, s), (u, s, t)):
        contracted = (first**2 + second**2 - pole**2) / 2
        if contracted != -first * second:
            raise ArithmeticError("Trace-reversed contraction failed")
        total += contracted / pole
    return abs(total)


def radiation_particular(first, second, frequency_sign):
    """Density in units of Q1 Q2(*)/M_P², for two equal-length incident vectors."""
    energy_squared = sum(component**2 for component in first)
    if sum(component**2 for component in second) != energy_squared:
        raise ValueError("This quartet has equal incident energies")
    if frequency_sign not in (-1, 1):
        raise ValueError("Pair must be a difference or a sum")
    momentum_squared = sum((p + frequency_sign * q)**2 for p, q in zip(first, second, strict=True))
    frequency_squared = (1 + frequency_sign)**2 * energy_squared
    denominator = frequency_squared - Fraction(momentum_squared, 3)
    if not denominator:
        raise ValueError("The particular solution is resonantly driven")
    # D + S = 2 qdot²; the cross term has opposite signs for sum and beat pairs.
    source = -4 * frequency_sign * energy_squared
    return -2 * source / (3 * denominator)


if __name__ == "__main__":
    exchange = direct_exchange((2, -1, -1))
    print("Direct kinetic exchange in units of E²/M_P²:", exchange)
    print("Ratio coefficient against 216 H⁴/F:", exchange / 216)
    k1, k2, k3 = (1, 0, 1), (-1, 0, 1), (0, 1, 1)
    for left, right, sign in ((k1, k2, 1), (k1, k3, -1), (k2, k3, -1)):
        print("Particular radiation density coefficient:", radiation_particular(left, right, sign))
