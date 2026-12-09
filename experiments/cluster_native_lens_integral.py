"""Compare the native lens mixture in log mass with per-draw probability quadrature."""
import argparse
import io
import math
from pathlib import Path
import subprocess

import numpy as np
from scipy.special import logsumexp

from .cluster_mass_integral import LOW, HIGH, probability_integral, rule
from .cluster_reference_likelihood import catalog, trained_background
from .restricted_redshift_drift import OMEGA_NU, OMEGA_RAD

# Calibration, redshift evolution, scatter, and both lens systematics.
CONTROLS = ((.95, 0., .17, .96, -.09), (1.04, .03, .23, 1.02, -.04))


def mass_rule(order, panels=16):
    """Composite Gauss rule with weights normalized for a uniform log-mass prior."""
    nodes, weights = rule(order)
    positions = np.arange(panels)[:, None] + (1 + nodes)/2
    return LOW + (HIGH-LOW)*positions.ravel()/panels, np.tile(weights/(2*panels), panels)


def native_integrals(native, release, background, control, names):
    h, baryons, cdm = background.params[:3]
    geometry = (h, baryons + cdm + OMEGA_NU, OMEGA_RAD, background.y0,
                background.baryon_fraction, background.helium_fraction)
    rules = [mass_rule(n) for n in (12, 24)]
    masses = np.concatenate([nodes for nodes, _ in rules])
    request = [' '.join(map(str, row)) for row in (geometry, control)]
    result = subprocess.run(
        [str(native.resolve()), str((release/'data/fgas.dat').resolve()),
         '--trained-background', '--lens-queries'], check=True, capture_output=True, text=True,
        input='\n'.join([*request, *map(str, masses)]) + '\n')
    header, body = result.stdout.split('\n', 1)
    logs = np.loadtxt(io.StringIO(body))
    # A native zero likelihood may underflow to -inf in the tails; its weight is zero.
    if (header.split() != names or logs.shape != (len(masses), 12)
            or np.isnan(logs).any() or np.isposinf(logs).any()):
        raise ArithmeticError('Invalid native lens mass response')
    pieces = np.split(logs, [len(rules[0][0])])
    return [logsumexp(values, b=weights[:, None], axis=0)
            for values, (_, weights) in zip(pieces, rules)]


def controls(release, native, reference_order):
    failures = []
    for endpoint in ('vacuum', 'induced'):
        background = trained_background(endpoint)
        lenses = {name: lens for name, _, _, lens in catalog(release, background)
                  if lens is not None}
        for index, control in enumerate(CONTROLS):
            coarse, fine = native_integrals(native, release, background, control, list(lenses))
            calibration, evolution, scatter, systematic, trend = control
            reference = []
            for lens in lenses.values():
                offset = lens.log_calibration(evolution, calibration, systematic, trend)
                offset -= lens.log_calibration(0.)
                reference.append(math.log(probability_integral(lens, scatter, reference_order, offset)))
            # The sum is the log of the product only with all shared coordinates fixed.
            errors = []
            for check in (coarse, reference):
                difference = fine - check
                errors.extend((np.max(np.abs(difference)), abs(difference.sum())))
            print(f'{endpoint} point={index} sum={fine.sum():.12f} '
                  f'refinement(max,sum)={errors[:2]} comparison(max,sum)={errors[2:]}',
                  flush=True)
            if not np.isfinite(errors).all() or max(errors) >= 1e-6:
                failures.append((endpoint, index, errors))
    if failures:
        raise ArithmeticError(f'Native lens controls outside registered tolerance: {failures}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('release', type=Path)
    parser.add_argument('native', type=Path)
    parser.add_argument('--reference-order', type=int, choices=(24, 48), default=48)
    args = parser.parse_args()
    controls(args.release, args.native, args.reference_order)
