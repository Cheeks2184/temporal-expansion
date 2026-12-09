"""Replay registered off-center lens controls with native per-draw mass tables."""
import argparse
from collections import defaultdict
import io
import math
from pathlib import Path
import subprocess

import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq

from .cluster_mass_integral import HIGH, LOW, rule
from .cluster_native_lens_integral import CONTROLS
from .cluster_reference_likelihood import released_mass_centers, trained_background
from .restricted_redshift_drift import OMEGA_NU, OMEGA_RAD

HOLDOUTS = ((-.137, .0003), (.083, .031), (-.271, .29), (.319, .71))


def native_output(native, release, background, mode, queries):
    h, baryons, cdm = background.params[:3]
    rows = [(h, baryons + cdm + OMEGA_NU, OMEGA_RAD, background.y0,
             background.baryon_fraction, background.helium_fraction), CONTROLS[0], *queries]
    result = subprocess.run(
        [str(native.resolve()), str((release/'data/fgas.dat').resolve()),
         '--trained-background', mode], check=True, capture_output=True, text=True,
        input=''.join(' '.join(map(str, row))+'\n' for row in rows))
    return result.stdout.splitlines()


def native_controls(native, release, background):
    queries = [released_mass_centers(release)]
    for offset, scatter in HOLDOUTS:
        for order in (48, 96):
            nodes_weights = np.column_stack(rule(order)).ravel()
            queries.append((offset, scatter, order, *nodes_weights))
    table = native_output(native, release, background, '--lens-mass-tables', [(256,)])
    names, rows = table[0].split(), np.loadtxt(table[1:])
    # The native draw-query mode returns 12 two-column center checks before the
    # holdouts, so parse its two rectangular blocks separately.
    lines = native_output(native, release, background, '--lens-draw-queries', queries)
    centers = np.loadtxt(io.StringIO('\n'.join(lines[1:13])))
    logs = np.loadtxt(io.StringIO('\n'.join(lines[13:])))
    if (len(names) != 12 or lines[0].split() != names or centers.shape != (12, 2)
            or not np.isfinite(centers).all() or np.max(abs(np.diff(centers))) >= 1e-6
            or logs.shape != (8, 12) or not np.isfinite(logs).all()):
        raise ArithmeticError('Invalid direct native controls')
    return rows, logs.reshape(4, 2, 12)


def table_integrals(rows, stride):
    grid = np.linspace(LOW, HIGH, 257)[::stride]
    nodes, weights = rule(96)
    sums = defaultdict(list)
    for row in rows:
        lens, draw, center = row[:3]
        if lens != int(lens) or not 0 <= lens < 12 or draw != len(sums[lens]):
            raise ArithmeticError('Unexpected native draw index')
        ratio, chi2 = row[3:].reshape(257, 2)[::stride].T
        if (not np.isfinite(row).all() or not np.all(np.diff(ratio) > 0)
                or np.min(chi2) < 0):
            raise ArithmeticError('Invalid native mass or shear response')
        aperture = PchipInterpolator(grid, ratio, extrapolate=False)
        shear = PchipInterpolator(grid, chi2, extrapolate=False)

        def boundary(target):
            if target <= ratio[0]:
                return LOW
            if target >= ratio[-1]:
                return HIGH
            return brentq(lambda m: float(aperture(m))-target, LOW, HIGH, xtol=1e-13)

        integrals = []
        for offset, scatter in HOLDOUTS:
            calibration = center + offset
            left = boundary(calibration - 12*scatter)
            right = boundary(calibration + 12*scatter)
            half = (right-left)/2
            mass = (left+right)/2 + half*nodes
            residual = (aperture(mass)-calibration)/scatter
            value = half * (weights @ np.exp(-.5*(shear(mass)+residual**2)))
            integrals.append(value/((HIGH-LOW)*scatter))
        sums[lens].append(integrals)
    means = np.asarray([np.mean(sums[i], axis=0) for i in range(12)]).T
    if means.shape != (4, 12) or not np.isfinite(means).all() or np.min(means) <= 0:
        raise ArithmeticError('Invalid integrated lens table')
    return np.log(means)


def controls(release, native):
    worst = 0.
    for endpoint in ('vacuum', 'induced'):
        rows, direct = native_controls(native, release, trained_background(endpoint))
        coarse = table_integrals(rows, 2)
        fine = table_integrals(rows, 1)
        for i, holdout in enumerate(HOLDOUTS):
            differences = (direct[i, 1]-direct[i, 0], fine[i]-coarse[i], fine[i]-direct[i, 1])
            errors = [(float(max(abs(d))), abs(float(d.sum()))) for d in differences]
            print(f'{endpoint} {holdout} direct / mesh / agreement (max, sum) {errors}', flush=True)
            worst = max(worst, *(max(pair) for pair in errors))
    if not math.isfinite(worst) or worst >= 1e-4:
        raise ArithmeticError(f'Registered off-center gate failed: {worst}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('release', type=Path)
    parser.add_argument('native', type=Path)
    args = parser.parse_args()
    controls(args.release, args.native)
