"""Upper characteristic-displacement bounds including periodic neutrino gravity."""
import argparse
import csv
from math import exp, factorial
from pathlib import Path

import numpy as np

from experiments.neutrino_plane_force import expansion, weyl_curve


def interval_response(n_of_t, duration, rho, spline, amplitude, intervals):
    # On each interval upper-bound both nonnegative ODE coefficients. Include
    # all stationary points of the prescribed cubic to bound its absolute value.
    dt = duration/intervals
    ngrid = n_of_t(np.linspace(0, duration, intervals+1))
    stationary = spline.derivative().roots(extrapolate=False)
    displacement = velocity = remainder = remainder_rate = 0.
    for left, right in zip(ngrid, ngrid[1:]):
        extrema = stationary[(stationary > left) & (stationary < right)]
        amax = exp(right)
        applied = amplitude*amax**2*max(abs(spline(np.r_[left, right, extrema])))
        gravity = 3*rho*.8**3*amax  # twice the 1D Poisson coefficient
        x = gravity*dt**2
        assert 0 <= x < .01
        # For these positive series, after n=4 successive term ratios are
        # at most x/[(j+9)(j+10)]; include a geometric upper bound on the tail.
        def phi(j):
            partial = sum(x**n/factorial(2*n+j) for n in range(5))
            return partial + x**5/factorial(10+j)/(1-x/((j+9)*(j+10)))
        p1, p2, p3, p4 = (phi(j) for j in range(1, 5))
        first = dt*displacement*p1 + dt**2*velocity*p2 + applied*dt**3*p3
        second = dt**2*displacement*p2 + dt**3*velocity*p3 + applied*dt**4*p4
        remainder += dt*remainder_rate + (applied+gravity)*second
        remainder_rate += (applied+gravity)*first
        displacement += dt*velocity + applied*dt**2/2 + gravity*second
        velocity += applied*dt + gravity*first
    return displacement, remainder


def main(binary, output):
    all_rows = []
    for model in ("vacuum", "lapse"):
        n_of_t, duration, _, rho = expansion(binary, model)
        for k in (.02, .1):
            spline, normalization = weyl_curve(model, k)
            for amplitude in (.1, .2):
                factor = 1.5*.8**2*rho/(amplitude*normalization)
                previous = None
                for intervals in (64, 256, 1024):
                    b, c = interval_response(n_of_t, duration, rho, spline, amplitude, intervals)
                    limits = np.array([factor*(2*j*c+j*j*b*b) for j in (1, 2)])
                    if previous is not None:
                        assert np.all(limits <= previous*(1+1e-12))
                    if intervals == 64:
                        coarse = limits
                    previous = limits
                print(model, k, amplitude, "displacement, remainder", b, c,
                      "coarse bounds", coarse, "fine bounds", limits)
                all_rows.append(dict(model=model, k_per_Mpc=k, amplitude=amplitude,
                                     displacement=b, remainder=c, bound_1=limits[0],
                                     bound_2=limits[1], coarse_1=coarse[0], coarse_2=coarse[1]))
    with output.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(all_rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(all_rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    main(args.binary.resolve(), args.output)
