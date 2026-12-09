"""Marginalize gas depletion and the optional overall normalization at fixed geometry."""
import argparse
from dataclasses import dataclass
import math
import subprocess
from pathlib import Path

import numpy as np
from scipy.special import log_ndtr, logsumexp

from .cluster_reference_likelihood import (catalog, gas_log_likelihood, geometry,
                                           released_mass_centers, trained_background)
from .restricted_redshift_drift import OMEGA_NU, OMEGA_RAD


def log_difference(upper, lower):
    """Log of a positive difference of two quantities given their logarithms."""
    return upper + math.log(-math.expm1(lower - upper))


def log_moment(left, right, mean, sigma, power):
    """Bounded integral of exp(power*s) times a unit-height Gaussian in s."""
    shifted = mean + power*sigma**2
    low, high = (left - shifted)/sigma, (right - shifted)/sigma
    if low >= 0:
        low, high = -high, -low
    mass = log_difference(log_ndtr(high), log_ndtr(low))
    return (math.log(math.sqrt(2*math.pi)*sigma) + mass
            + power*mean + 0.5*(power*sigma)**2)


def marginal_loglike(residual, variance, depletion, width):
    """Integrate the common gas offset under uniform U0 and uniform ln A."""
    lower, upper = depletion
    if not 0 < lower < upper or width < 0:
        raise ValueError('Invalid normalization prior')
    lo, hi = math.log(lower), math.log(upper)
    precision = 1/variance
    sigma = 1/math.sqrt(precision.sum())
    mean = -np.average(residual, weights=precision)
    peak = -0.5*np.sum((residual + mean)**2*precision + np.log(variance))
    if width == 0:
        return peak + log_moment(lo, hi, mean, sigma, 1) - math.log(upper - lower)

    # At fixed s = ln U0 + ln A, the prior density is proportional to the
    # length in U0 between exp(max(lo,s-width)) and exp(min(hi,s+width)).
    breaks = sorted(set([lo - width, hi - width, lo + width, hi + width]))
    pieces = []
    for left, right in zip(breaks, breaks[1:]):
        middle = (left + right)/2
        if middle + width <= hi:
            top = width + log_moment(left, right, mean, sigma, 1)
        else:
            top = hi + log_moment(left, right, mean, sigma, 0)
        if middle - width >= lo:
            bottom = -width + log_moment(left, right, mean, sigma, 1)
        else:
            bottom = lo + log_moment(left, right, mean, sigma, 0)
        pieces.append(log_difference(top, bottom))
    return peak + logsumexp(pieces) - math.log((upper - lower)*2*width)


@dataclass
class GasGeometry:
    redshift: np.ndarray
    aperture: np.ndarray
    conversion: np.ndarray
    scaled_mass: np.ndarray
    fraction_error: np.ndarray
    mass_error: np.ndarray
    correlation: np.ndarray
    baryon_fraction: float

    @classmethod
    def from_catalog(cls, entries, background):
        rows = []
        for _, z, gas, _ in entries:
            _, _, mtot, mgas, aperture = geometry(z, gas, background)
            rows.append((z, aperture, mgas/(mtot*gas.fraction), gas.mass/(mtot*3e14),
                         gas.fraction_error, gas.mass_error, gas.correlation))
        return cls(*np.asarray(rows).T, background.baryon_fraction)

    def floor_bound(self, lowest_depletion):
        # The release has zero cold fraction. Minimize the hot fraction at
        # each redshift over the full evolution and radial-slope intervals.
        minimum_profile = np.minimum(1., self.aperture**0.9)
        return min(lowest_depletion*(1 - 0.05*self.redshift)
                   *self.baryon_fraction*minimum_profile)

    def terms(self, mass_slope, calibration_evolution, calibration=0.95,
              depletion_evolution=0., radial_slope=0.390, total_mass_slope=1.065,
              gas_scatter=0.05):
        # The multiplicative form is valid once the prior-wide floor test passes.
        pred = (self.baryon_fraction*(1 + depletion_evolution*self.redshift)
                * self.aperture**radial_slope * calibration
                * (1 + calibration_evolution*self.redshift)*self.conversion
                * (self.scaled_mass/self.aperture**total_mass_slope)**mass_slope)
        variance = (gas_scatter**2 + self.fraction_error**2 + (mass_slope*self.mass_error)**2
                    - 2*mass_slope*self.correlation*self.fraction_error*self.mass_error)
        return np.log(pred), variance


def direct_loglike(residual, variance, depletion, width):
    """Independent product quadrature in the original two prior coordinates."""
    nodes, weights = np.polynomial.legendre.leggauss(160)
    lo, hi = depletion
    u = (lo+hi)/2 + (hi-lo)*nodes/2
    log_a = width*nodes if width else np.array([0.])
    weight_a = weights/2 if width else np.ones(1)
    values = []
    for abundance, weight in zip(u, weights/2):
        logs = residual[:, None] + math.log(abundance) + log_a
        log_terms = -0.5*np.sum(logs**2/variance[:, None] + np.log(variance[:, None]), axis=0)
        values.append(math.log(weight) + logsumexp(log_terms, b=weight_a))
    return logsumexp(values)


def controls(release):
    for endpoint in ('induced', 'vacuum'):
        background = trained_background(endpoint)
        entries = list(catalog(release, background))
        gas = GasGeometry.from_catalog(entries, background)
        bound = gas.floor_bound(0.71)
        if not bound > 0.001:
            raise ValueError(f'Native abundance floor can activate at {endpoint}')
        maximum = 0.
        for slope, evolution in ((0., 0.), (0.15, 0.02)):
            residual, variance = gas.terms(slope, evolution)
            center = -0.5*np.sum((residual + math.log(0.848))**2/variance + np.log(variance))
            reference = sum(gas_log_likelihood(z, datum, slope, evolution, background)
                            for _, z, datum, _ in entries)
            if not abs(center-reference) < 1e-8:
                raise ValueError('Vectorized gas kernel differs from the fixed-point reference')
            for depletion in ((0.763, 0.932), (0.71, 0.87)):
                for width in (0., math.log(2), math.log(2)/2):
                    value = marginal_loglike(residual, variance, depletion, width)
                    direct = direct_loglike(residual, variance, depletion, width)
                    error = abs(value-direct)
                    if not math.isfinite(error):
                        raise ArithmeticError('Nonfinite gas integral')
                    maximum = max(maximum, error)
        print(f'{endpoint}: floor lower bound={bound:.8f}, 12 integrals, max log error={maximum:.9g}')
        if maximum > 0.001:
            raise ValueError('Gas normalization control exceeds the registered tolerance')


def all_nuisance_control(release, native):
    """Compare both likelihoods with all ten shared coordinates displaced."""
    masses = released_mass_centers(release)
    for endpoint in ('vacuum', 'induced'):
        background = trained_background(endpoint)
        entries = list(catalog(release, background))
        gas_geometry = GasGeometry.from_catalog(entries, background)
        residual, variance = gas_geometry.terms(
            mass_slope=-0.12, calibration_evolution=0.03, calibration=1.04,
            depletion_evolution=-0.025, radial_slope=0.43, total_mass_slope=1.11,
            gas_scatter=0.08)
        gas = -0.5*np.sum((residual + math.log(0.848))**2/variance + np.log(variance))
        lenses = [lens for _, _, _, lens in entries if lens is not None]
        shear = sum(lens.log_likelihood(mass, 0.03, 0.23, calibration=1.04,
                                        lens_systematic=1.02, lens_evolution=-0.04)
                    for mass, lens in zip(masses, lenses, strict=True))
        expected = {(1, 0, 1.): gas, (0, 1, 1.): shear,
                    (1, 1, 1.): gas + shear, (1, 1, 0.8): gas + shear}

        h, baryons, cdm = background.params[:3]
        inputs = (h, baryons + cdm + OMEGA_NU, OMEGA_RAD, background.y0,
                  background.baryon_fraction, background.helium_fraction)
        result = subprocess.run(
            [str(native.resolve()), str((release/'data/fgas.dat').resolve()),
             '--release-centers', '--trained-background', '--all-nuisance-control'],
            input=' '.join(map(str, inputs)), text=True, check=True, capture_output=True)
        errors = []
        for line in result.stdout.splitlines():
            values = line.split()
            if values and values[0] == '2':
                _, fractions, calibration, beta, value = values
                key = (int(fractions), int(calibration), float(beta))
                errors.append(abs(expected.pop(key) - float(value)))
        if expected or any(not math.isfinite(error) or error > 1e-6 for error in errors):
            raise ArithmeticError(f'Incomplete or inconsistent native control at {endpoint}')
        print(f'{endpoint}: gas={gas:.12f} lens={shear:.12f} joint={gas+shear:.12f} '
              f'maximum native difference={max(errors):.3g}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('release', type=Path)
    parser.add_argument('--native-control', type=Path,
                        help='Compare the registered ten-parameter point with this native executable')
    args = parser.parse_args()
    if args.native_control:
        all_nuisance_control(args.release, args.native_control)
    else:
        controls(args.release)
