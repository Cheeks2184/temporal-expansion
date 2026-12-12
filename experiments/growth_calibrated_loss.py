"""Compare growth predictive densities over every common three-point prior."""
import csv
from itertools import combinations, product
from pathlib import Path
import sys

import numpy as np

from experiments.clock_planck_mixture import calibration
from experiments.growth_common_null import inputs, DR16


def residual(pred, obs, cov, order):
    lower = np.linalg.cholesky(cov[np.ix_(order, order)])
    shifted = np.repeat(pred[:, None, :], 3, axis=1)
    shifted[:, :, 2] *= np.exp([-.01, 0, .01])
    return np.linalg.solve(lower, (shifted-obs)[:, :, order].reshape(6, -1).T)[-1].reshape(2, 3)


def bounds(training, residuals):
    # Columns are linear forms in the prior. The numerator is the vacuum
    # predictive density times the common denominators, the denominator rolling.
    t = np.exp(-.5*(training-training.min(axis=1, keepdims=True)))
    like = np.exp(-.5*residuals**2)
    r, v = t*like.prod(axis=0)
    forms = np.column_stack((v, t[0], r, t[1]))
    named = []
    for prior in ([1, 4, 1], [1, 1, 1]):
        weights = t*prior
        weights /= weights.sum(axis=1, keepdims=True)
        correct = np.log((weights*like.prod(axis=0)).sum(axis=1))
        separate = np.log((weights*like).sum(axis=2)).sum(axis=0)
        named.extend([correct[1]-correct[0], np.diff(separate-correct)[0]])

    # Fix one predictive density. Extremizers of the other can be taken
    # on the edges. Enclose each ratio by its positive Bernstein coefficients.
    low, high, samples = [], [], []
    for i, j in combinations(range(3), 2):
        a, b, c, d = np.linspace(forms[i], forms[j], 4097).T
        ratio = np.log((a*b)/(c*d))
        cross = np.log((a[:-1]*b[1:]+a[1:]*b[:-1]) /
                       (c[:-1]*d[1:]+c[1:]*d[:-1]))
        samples.extend([ratio.min(), ratio.max()])
        low.append(min(ratio.min(), cross.min()))
        high.append(max(ratio.max(), cross.max()))
    assert max(min(samples)-min(low), max(high)-max(samples)) < .0001
    return [min(low), min(samples), max(samples), max(high), *named]


def run(*paths):
    _, blocks, grid, obs, cov = inputs(*paths)
    with (Path(__file__).resolve().parents[1]/'data/growth-primary-refinement.csv').open() as stream:
        rows = list(csv.DictReader(stream))
    assert [(r['model'], float(r['delta_tau'])) for r in rows] == list(
        product(('induced', 'vacuum'), (-.01, 0., .01)))
    new = np.array([sum(float(r[k]) for k in ('plik', 'lowT', 'lowE')) for r in rows]).reshape(2, 3)
    old = residual(np.array(DR16), obs, cov, [0, 1, 2])
    passed = True
    for order in ([0, 1, 3, 2], [0, 1, 2]):
        results = []
        for pred, training in product(grid[1:], (calibration()[1], new)):
            data = [residual(p, *block, order) for p, block in
                    zip(pred.transpose(1, 0, 2), blocks, strict=True)]
            results.append([bounds(training, np.array(group))
                            for group in ([old], data, data+[old])])
        for name, group in zip(('DR16', 'DR1', 'both'), np.array(results).transpose(1, 0, 2), strict=True):
            limits = group[:, :4]
            stable = all(np.all((limits < cut) == (limits[0, [0, 0, 3, 3]] < cut))
                         for cut in (0., .5))
            move = np.ptp(limits, axis=0).max()
            print(len(order), name, group[-1], 'movement', move, 'stable', stable)
            passed &= stable and move < .002
    assert passed


if __name__ == '__main__':
    np.set_printoptions(precision=9)
    run(*map(Path, sys.argv[1:]))
