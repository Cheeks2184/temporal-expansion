"""Conditional twelve-lens mass integration at the auxiliary reference cosmology."""
import argparse
from functools import lru_cache
import math
from pathlib import Path
from statistics import NormalDist

import numpy as np

from .cluster_reference_likelihood import catalog, nfw_mass

LOW, HIGH = 30., 39.
NORMAL = NormalDist()
# Use the lower normal tail on both halves. erfc avoids subtracting a CDF from one.
lower_tail = np.vectorize(lambda z: 0.5*math.erfc(-z/math.sqrt(2)), otypes=[float])
quantile = np.vectorize(NORMAL.inv_cdf, otypes=[float])


@lru_cache(maxsize=None)
def rule(order):
    return np.polynomial.legendre.leggauss(order)


def direct_integral(lens, scatter, order):
    """Ordinary log-mass quadrature of the original mixture for moderate scatter."""
    nodes, weights = rule(order)
    terms = [w*math.exp(lens.log_likelihood((LOW+HIGH+(HIGH-LOW)*x)/2, 0., scatter))
             for x, w in zip(nodes, weights)]
    return sum(terms)/2


def invert_ratio(lens, target, ends):
    # Each draw has its own monotone NFW aperture response. Newton iteration
    # starts from the endpoint secant and checks the physical boundaries.
    t_low, t_high = ends
    mass = LOW + (HIGH-LOW)*(target-t_low)/(t_high-t_low)
    for _ in range(10):
        rs = lens.scale_radius(mass)
        x = lens.aperture/rs
        slope = 0.33333*(3 - (x/(1+x))**2/nfw_mass(x))
        error = lens.aperture_log_ratio(rs) - target
        if np.max(np.abs(error)) < 1e-12:
            return rs, slope
        mass = np.clip(mass-error/slope, LOW, HIGH)
    raise ArithmeticError('Aperture ratio inversion failed')


def probability_integral(lens, scatter, order, calibration_offset=0.):
    nodes, weights = rule(order)
    cal = lens.log_calibration(0.) + calibration_offset
    ends = (lens.aperture_log_ratio(lens.scale_radius(LOW)),
            lens.aperture_log_ratio(lens.scale_radius(HIGH)))
    lo, hi = ((endpoint-cal)/scatter for endpoint in ends)
    total = 0.
    for sign in (-1, 1):
        # Reflect positive residuals so all quantiles use the accurate lower tail.
        left, right = (lo, hi) if sign == 1 else (-hi, -lo)
        for minimum, maximum in zip((-10., -6., -3., -1.), (-6., -3., -1., 0.)):
            lower = np.clip(left, minimum, maximum)
            upper = np.clip(right, minimum, maximum)
            p_low, p_high = lower_tail(lower), lower_tail(upper)
            half_width = (p_high-p_low)/2
            if not np.any(half_width):
                continue
            for node, weight in zip(nodes, weights):
                z = sign*quantile(p_low + (1+node)*half_width)
                # Zero-width draws do not contribute. Give their solver a valid target.
                target = np.clip(cal + scatter*z, *ends)
                rs, jac = invert_ratio(lens, target, ends)
                total += weight*np.mean(half_width*np.exp(-lens.shear_chi2(rs)/2)/jac)
    # Native scatter convention omits 1/sqrt(2 pi). Normalize the log-mass prior.
    return math.sqrt(2*math.pi)*total/(HIGH-LOW)


def main(release):
    lenses = [(name, lens) for name, _, _, lens in catalog(release) if lens is not None]
    if len(lenses) != 12:
        raise ValueError('Expected twelve calibrated lenses')
    for scatter in (0.17, 0.0001):
        values = []
        for name, lens in lenses:
            low, high = [math.log(probability_integral(lens, scatter, n)) for n in (12, 24)]
            direct = (math.log(direct_integral(lens, scatter, 192))
                      if scatter == 0.17 else None)
            values.append((low, high, direct))
            print(f'{name} scatter={scatter} transformed={high:.10f} '
                  f'change={high-low:.3g}' +
                  (f' direct={direct:.10f}' if direct is not None else ''))
        print('sum log lens integrals', *(sum(column) for column in zip(*values)
                                            if column[0] is not None))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('release', type=Path)
    main(parser.parse_args().release)
