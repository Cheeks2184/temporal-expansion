"""Proper-time Ricci curvature response on the common plateau of two finite tori."""
from math import exp, fsum, isclose, pi, sqrt

from experiments.plane_winding_compression import response


def profile(phase):
    # Smooth signed bumps have disjoint supports and cancel in the spatial mean.
    x = phase % (2*pi)
    width = pi/4
    for center, sign in ((pi/2, 1), (3*pi/2, -1)):
        t = (x-center)/width
        if abs(t) < 1:
            gap = 1-t*t
            value = sign*exp(-1/gap)
            slope = -2*t/gap**2
            curvature = slope**2 - 2/gap**2 - 8*t*t/gap**3
            return value, value*slope/width, value*curvature/width**2
    return 0., 0., 0.


def plateau_curvature(count):
    one, gradient, denominator, rate = response(1, count, profile)
    two, _, other_denominator, other_rate = response(2, count, profile)
    assert isclose(other_denominator, denominator) and isclose(rate, other_rate)
    delta_rate_dot = (one-two)/denominator
    assert isclose(delta_rate_dot, -3*gradient/denominator, rel_tol=1e-10)
    densities = [1+.12*profile(2*pi*i/count)[0] for i in range(count)]
    multiplier = -2*count/fsum(s+1/s for s in densities)
    pressure = multiplier/sqrt(2)
    # In sample units M=1 and N^2=2 on the common plateau.
    return delta_rate_dot, -3*pressure*delta_rate_dot


if __name__ == "__main__":
    for count in (4096, 8192, 16384):
        print(count, "delta k-dot, delta proper Ricci second derivative",
              plateau_curvature(count))
