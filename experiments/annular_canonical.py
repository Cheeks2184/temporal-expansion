"""Canonical scalar with redistributed dust, in present critical density units."""
from math import expm1, log1p
from experiments.annular_ricci import CALIBRATIONS


def match(m, y):
    if not 0 < m < 1 or not 0 < y < 1:
        raise ValueError("requires rolling matter and positive dust")
    d = 1-y
    dust = m+(1-m)*d**2
    limit = (y*d**(2/3)/(-expm1((5/3)*log1p(-y))))**(1/6)
    return dust, limit


def kinetic(a, m, y):
    # Scalar enthalpy required by exact equality of total H and its derivative.
    match(m, y)  # Validate before evaluating the explicit dust increment.
    s = y+(1-y)*a**6
    return (1-m)*(1-y)*a**6/s**1.5 - ((1-m)*(1-y)**2)/a**3


if __name__ == "__main__":
    for name, (_, point) in CALIBRATIONS.items():
        dust, limit = match(*point)
        print(name, dust, limit, 1/limit-1, kinetic(.5,*point), kinetic(1,*point))
