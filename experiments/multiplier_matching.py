"""Fixed-charge witness and direct finite-matching minimization for note 416."""

from fractions import Fraction
from math import hypot, sqrt


def minimum(volume, coupling):
    # Choose A=b=W=Q=1; H0' is strictly increasing on the whole physical branch.
    def energy(value):
        return hypot(1 + value, volume * value)

    lo, hi = -1.0, 0.0
    for _ in range(64):
        value = (lo + hi) / 2
        slope = (1 + value + volume**2 * value) / energy(value)
        if slope + 2 * volume * coupling * value > 0:
            hi = value
        else:
            lo = value
    value = (lo + hi) / 2
    return energy(value) / volume + coupling * value**2


if __name__ == "__main__":
    nodes = [Fraction(i, 5) for i in range(1, 5)]
    weights = (3, -8, 7, -2)
    moments = [sum(w * y**n for w, y in zip(weights, nodes)) for n in (0, 1, 3, 4)]
    if moments != [0, 0, 0, Fraction(-70, 625)]:
        raise ArithmeticError("Four-volume witness failed")
    print("Weighted moments", *moments)
    for y in map(float, nodes):
        volume = sqrt(1/y**2 - 1)
        for coupling in (0.001, 0.1, 1):
            shift = minimum(volume, coupling) - y
            ratio = shift / (coupling * y**4)
            if not 0 < ratio < 1:
                raise ArithmeticError("Convex energy bound failed")
            print(f"y={y:g}, g={coupling:g}, exact shift / upper bound={ratio:.9g}")
