"""Winding-time and redshift bounds for a family with fixed tidal acceleration."""
from math import cos, log1p, sin

EPSILON = 1/50


def bounds(mode):
    if not isinstance(mode, int) or mode < 1:
        raise ValueError("Require a positive integer mode")
    ripple = 2*EPSILON/mode**2
    epoch = 3*EPSILON/mode**3
    return epoch - log1p(-ripple), epoch + log1p(ripple) - log1p(-ripple)


def state(mode, y):
    phase = mode*y
    g = 1+EPSILON*(cos(2*phase)-cos(phase))/mode**2
    dg = EPSILON*(sin(phase)-2*sin(2*phase))/mode
    ddg = EPSILON*(cos(phase)-4*cos(2*phase))
    j = 1-dg/g
    dj = (dg/g)**2-ddg/g
    conformal = y + EPSILON*(sin(2*phase)/2 - sin(phase))/mode**3
    return conformal, g, j, dj-j, dj-j+j*j


if __name__ == "__main__":
    for mode in (1, 10, 100, 1000):
        elapsed, redshift = bounds(mode)
        *_, acceleration = state(mode, 0)
        print(f"n={mode:4d}   elapsed log bound {elapsed:.6g}   "
              f"redshift log bound {redshift:.6g}   t0² acceleration gap {acceleration:.5f}")
