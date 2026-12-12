"""Local focusing coefficients at the rounded late-time calibration points."""
from fractions import Fraction as F

from experiments.restricted_eg import CALIBRATIONS


def coefficients(matter, sound_squared):
    # Divide pressure and energy changes by critical density times ΔT τ^4/12.
    m, y = F(str(matter)), F(str(sound_squared))
    dark = (1-m)*(1-y)
    density = m+dark
    pressure = y*dark
    # Timelike and averaged null Ricci, in units with reduced M=1.
    timelike = (density+3*pressure)/2
    null = density+pressure
    assert 3*null/2-timelike == density
    assert timelike-null/2 == pressure
    return density, pressure, pressure/density


if __name__ == "__main__":
    for name, pair in CALIBRATIONS.items():
        for model, point in zip(("vacuum","rolling"),pair):
            print(name, model, *(float(x) for x in coefficients(*point)))
