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


if __name__ == "__main__":
    exchange = direct_exchange((2, -1, -1))
    print("Direct kinetic exchange in units of E²/M_P²:", exchange)
    print("Ratio coefficient against 216 H⁴/F:", exchange / 216)
