"""Check normalized gas priors using the pinned native cluster library."""
import argparse
from functools import lru_cache
import math
from pathlib import Path
import subprocess

import numpy as np
from scipy.special import logsumexp

from .cluster_gas_normalization import GasGeometry, marginal_loglike
from .cluster_reference_likelihood import catalog, trained_background
from .cluster_shared_integral import DEPLETIONS, WIDTHS
from .restricted_redshift_drift import OMEGA_NU, OMEGA_RAD

PIVOT = 0.848
STEP = 0.125
CONTROLS = (
    dict(depletion_evolution=0., gas_scatter=0.05, radial_slope=0.390,
         total_mass_slope=1.065, mass_slope=0., calibration=0.95, calibration_evolution=0.),
    dict(depletion_evolution=-0.025, gas_scatter=0.08, radial_slope=0.43,
         total_mass_slope=1.11, mass_slope=-0.12, calibration=1.04, calibration_evolution=0.03),
)


def native_values(native, release, background, nuisance, points):
    """Load the geometry once for a batch of native gas-only evaluations."""
    hubble, baryons, cdm = background.params[:3]
    rows = [(hubble, baryons + cdm + OMEGA_NU, OMEGA_RAD, background.y0,
             background.baryon_fraction, background.helium_fraction)]
    keys = ('depletion_evolution', 'gas_scatter', 'radial_slope', 'total_mass_slope',
            'mass_slope', 'calibration', 'calibration_evolution')
    shared = tuple(nuisance[key] for key in keys)
    rows.extend((u, amplitude, *shared) for u, amplitude in points)
    result = subprocess.run(
        [str(native.resolve()), str((release/'data/fgas.dat').resolve()),
         '--trained-background', '--gas-queries'], check=True, capture_output=True, text=True,
        input=''.join(' '.join(map(str, row)) + '\n' for row in rows))
    values = np.array([float(line) for line in result.stdout.splitlines()])
    if values.shape != (len(points),) or not np.isfinite(values).all():
        raise ArithmeticError('Incomplete native gas response')
    return values


@lru_cache(maxsize=None)
def quadrature(order):
    nodes, weights = np.polynomial.legendre.leggauss(order)
    return nodes, weights/2


def log_integral(coefficients, depletion, width, order):
    # Direct quadrature in the two original prior coordinates. Each weight
    # already includes its uniform prior normalization after rescaling.
    nodes, weights = quadrature(order)
    low, high = depletion
    abundance = (high+low + (high-low)*nodes)/2
    ln_amplitude = width*nodes if width else np.zeros(1)
    amplitude_weights = weights if width else np.ones(1)
    offset = np.log(abundance[:, None]/PIVOT) + ln_amplitude
    logs = np.polynomial.polynomial.polyval(offset, coefficients)
    return float(logsumexp(logs, b=weights[:, None]*amplitude_weights))


def controls(release, native):
    for endpoint in ('vacuum', 'induced'):
        background = trained_background(endpoint)
        gas = GasGeometry.from_catalog(list(catalog(release, background)), background)
        if gas.floor_bound(min(low for low, _ in DEPLETIONS)) <= 0.001:
            raise ArithmeticError('The gas floor invalidates the common-offset response')
        for i, nuisance in enumerate(CONTROLS):
            points = [(PIVOT, math.exp(x)) for x in (-STEP, 0., STEP)]
            for low, high in DEPLETIONS:
                for width in WIDTHS:
                    points.extend([(low, math.exp(-width)), (high, math.exp(width))])
            values = native_values(native, release, background, nuisance, points)
            left, center, right = values[:3]
            coefficients = (center, (right-left)/(2*STEP), (left+right-2*center)/(2*STEP**2))
            if coefficients[2] >= 0:
                raise ArithmeticError('Expected a strictly concave gas log likelihood')
            offsets = [math.log(u*a/PIVOT) for u, a in points[3:]]
            native_error = max(abs(np.polynomial.polynomial.polyval(offsets, coefficients)
                                   - values[3:]))
            residual, variance = gas.terms(**nuisance)
            refinement = comparison = 0.
            for depletion in DEPLETIONS:
                for width in WIDTHS:
                    first = log_integral(coefficients, depletion, width, 160)
                    second = log_integral(coefficients, depletion, width, 320)
                    reference = marginal_loglike(residual, variance, depletion, width)
                    if not all(map(math.isfinite, (first, second, reference))):
                        raise ArithmeticError('Nonfinite integrated gas likelihood')
                    refinement = max(refinement, abs(second-first))
                    comparison = max(comparison, abs(second-reference))
            errors = (native_error, refinement, comparison)
            if not np.isfinite(errors).all() or max(errors) >= 1e-6:
                raise ArithmeticError(f'{endpoint} point {i} failed gas control: {errors}')
            print(f'{endpoint} point={i} native={native_error:.10g} '
                  f'refinement={refinement:.10g} reference={comparison:.10g}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('release', type=Path)
    parser.add_argument('native', type=Path)
    args = parser.parse_args()
    controls(args.release, args.native)
