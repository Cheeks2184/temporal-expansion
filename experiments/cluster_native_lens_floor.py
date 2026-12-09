"""Check per-draw log-mass quadrature at the registered minimum lens scatter."""
import argparse
import io
import math
from pathlib import Path
import subprocess

import numpy as np

from .cluster_mass_integral import probability_integral, rule
from .cluster_native_lens_integral import CONTROLS
from .cluster_reference_likelihood import catalog, released_mass_centers, trained_background
from .restricted_redshift_drift import OMEGA_NU, OMEGA_RAD

OFFSETS = (-.2, 0., .2)
FLOOR = .0001


def native_draw_queries(native, release, background, control, names, include_floor):
    h, baryons, cdm = background.params[:3]
    rows = [(h, baryons + cdm + OMEGA_NU, OMEGA_RAD, background.y0,
             background.baryon_fraction, background.helium_fraction),
            control, released_mass_centers(release)]
    if include_floor:
        for offset in OFFSETS:
            for order in (48, 96):
                nodes, weights = rule(order)
                rows.append((offset, FLOOR, order, *np.column_stack((nodes, weights)).ravel()))
    result = subprocess.run(
        [str(native.resolve()), str((release/'data/fgas.dat').resolve()),
         '--trained-background', '--lens-draw-queries'], check=True, capture_output=True,
        text=True, input=''.join(' '.join(map(str, row))+'\n' for row in rows))
    lines = result.stdout.splitlines()
    if lines[0].split() != names or len(lines) != 13 + (6 if include_floor else 0):
        raise ArithmeticError('Invalid native draw output')
    original = np.loadtxt(io.StringIO('\n'.join(lines[1:13])))
    if original.shape != (12, 2) or not np.isfinite(original).all():
        raise ArithmeticError('Invalid paired native center response')
    error = np.max(abs(original[:, 1] - original[:, 0]))
    integrals = None
    if include_floor:
        integrals = np.loadtxt(io.StringIO('\n'.join(lines[13:])))
        if integrals.shape != (6, 12) or not np.isfinite(integrals).all():
            raise ArithmeticError('Invalid narrow-scatter integral')
    return error, integrals


def controls(release, native):
    failures = []
    for endpoint in ('vacuum', 'induced'):
        bg = trained_background(endpoint)
        lenses = {name: lens for name, _, _, lens in catalog(release, bg) if lens is not None}
        for point, control in enumerate(CONTROLS):
            center_error, integrals = native_draw_queries(native, release, bg, control,
                                                        list(lenses), point == 0)
            print(f'{endpoint} point={point} mass-center error={center_error:.10g}', flush=True)
            if center_error >= 1e-6:
                failures.append((endpoint, point, 'centers', center_error))
            if integrals is None:
                continue
            for offset, (coarse, fine) in zip(OFFSETS, integrals.reshape(3, 2, 12)):
                reference = [math.log(probability_integral(lens, FLOOR, 48, offset))
                             for lens in lenses.values()]
                errors = []
                for other in (coarse, reference):
                    diff = fine-other
                    errors.extend((float(np.max(abs(diff))), abs(float(diff.sum()))))
                print(f'{endpoint} offset={offset:+.1f} logsum={fine.sum():.12f} '
                      f'refinement(max,sum)={errors[:2]} comparison(max,sum)={errors[2:]}',
                      flush=True)
                if not np.isfinite(errors).all() or max(errors) >= 1e-6:
                    failures.append((endpoint, offset, 'integrals', errors))
    if failures:
        raise ArithmeticError(f'Failed native per-draw controls: {failures}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('release', type=Path)
    parser.add_argument('native', type=Path)
    args = parser.parse_args()
    controls(args.release, args.native)
