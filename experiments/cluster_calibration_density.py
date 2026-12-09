"""Precompute the bounded lens-mass measure for repeated calibration integrals."""
import argparse
from dataclasses import dataclass
import math
from pathlib import Path

import numpy as np
from scipy.special import ndtr

from .cluster_mass_integral import HIGH, LOW, invert_ratio, probability_integral
from .cluster_reference_likelihood import AUXILIARY, catalog, trained_background


@dataclass
class CalibrationDensity:
    knots: np.ndarray
    left_values: np.ndarray
    right_values: np.ndarray

    @classmethod
    def from_lens(cls, lens, spacing):
        """Use the two distinct one-sided density limits at every draw boundary."""
        if not math.isfinite(spacing) or spacing <= 0:
            raise ValueError('A positive finite grid spacing is required')
        low = lens.aperture_log_ratio(lens.scale_radius(LOW))
        high = lens.aperture_log_ratio(lens.scale_radius(HIGH))
        intervals = math.ceil((high.max() - low.min())/spacing)
        grid = np.linspace(low.min(), high.max(), intervals + 1)
        knots = np.unique(np.concatenate((grid, low, high)))
        before = np.empty_like(knots)
        after = np.empty_like(knots)
        norm = len(low)*(HIGH - LOW)
        for i, knot in enumerate(knots):
            radius, jacobian = invert_ratio(lens, np.clip(knot, low, high), (low, high))
            weight = np.exp(-lens.shear_chi2(radius)/2)/jacobian
            before[i] = weight[(low < knot) & (knot <= high)].sum()/norm
            after[i] = weight[(low <= knot) & (knot < high)].sum()/norm
        return cls(knots, after[:-1], before[1:])

    def integral(self, log_calibration, scatter):
        """Integrate each linear piece analytically against the native Gaussian."""
        if not math.isfinite(scatter) or scatter <= 0:
            raise ValueError('A positive finite scatter is required')
        z = (self.knots - log_calibration)/scatter
        left, right = z[:-1], z[1:]
        # Reflect the positive tail to avoid subtracting two nearly unit CDFs.
        probability = np.where(left >= 0, ndtr(-left) - ndtr(-right),
                               ndtr(right) - ndtr(left))
        pdf = np.exp(-0.5*z*z)/math.sqrt(2*math.pi)
        # This is the integrated weight of the right endpoint. Clipping enforces
        # the analytic bounds for intervals indistinguishable at machine precision.
        right_weight = np.clip((pdf[:-1] - pdf[1:] - left*probability)
                               * scatter/np.diff(self.knots), 0., probability)
        return math.sqrt(2*math.pi)*np.sum(
            self.left_values*(probability - right_weight) + self.right_values*right_weight)


def controls(release, spacing, background=AUXILIARY):
    maximum = 0.
    count = 0
    for name, _, _, lens in catalog(release, background):
        if lens is None:
            continue
        density = CalibrationDensity.from_lens(lens, spacing)
        for scatter in (0.0001, 0.17, 1.):
            for offset in (-0.2, 0., 0.2):
                direct = probability_integral(lens, scatter, 24, offset)
                approx = density.integral(lens.log_calibration(0.) + offset, scatter)
                delta = math.log(approx/direct)
                if not math.isfinite(delta):
                    raise ArithmeticError(f'Nonfinite calibration control for {name}')
                maximum = max(maximum, abs(delta))
                count += 1
                print(f'{name} scatter={scatter} offset={offset:+.1f} log_error={delta:.9g}',
                      flush=True)
    print(f'{count} controls, maximum absolute log error {maximum:.9g}')
    if count != 108 or maximum > 0.001:
        raise ValueError('The auxiliary lens calibration accuracy criterion was missed')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('release', type=Path)
    parser.add_argument('--spacing', type=float, default=0.001)
    parser.add_argument('--endpoint', choices=('vacuum', 'induced'),
                        help='Use a trained geometry for every paired mass and shear draw')
    args = parser.parse_args()
    controls(args.release, args.spacing, trained_background(args.endpoint) if args.endpoint else AUXILIARY)
