"""Retrospective growth tails with discrete primary calibration uncertainty."""
from pathlib import Path
import sys

import numpy as np
from scipy.special import ndtr, softmax

from experiments.clock_planck_mixture import calibration
from experiments.growth_common_null import DR16, estimate, inputs


def probabilities(b, s, primary):
    # Each calibration is common to all bins. Only marginal tails enter the
    # family bound, so no noise independence across bins is required.
    means = np.exp([-.01, 0., .01])
    z = (b[:, None]-means)/s[:, None]
    priors = np.array([[1., 4., 1.], [1., 1., 1.]])
    weights = softmax(np.log(priors)-primary/2, axis=1)
    tails = 2*np.minimum(weights@ndtr(z).T, weights@ndtr(-z).T)
    nearest = np.clip(b, means[0], means[-1])
    return np.vstack((tails, 2*ndtr(-abs(b-nearest)/s)))


def run(*paths):
    _, blocks, grid, obs, cov = inputs(*paths)
    failed = []
    for m in range(2):
        old = estimate(np.array(DR16[m]), obs, cov, [0, 1, 2])
        for order in ([0, 1, 3, 2], [0, 1, 2]):
            out = []
            for preds, training in zip(grid, calibration()[[0, 1, 1]], strict=True):
                rows = [estimate(p, *block, order) for p, block in
                        zip(preds[m], blocks, strict=True)]
                b, s = np.array(rows+[old]).T
                out.append(probabilities(b, s, training[m]))
            base, fine, doubled = out
            fixed = probabilities(b, s, calibration()[0, m])
            print("training-only movement at doubled filter", abs(doubled-fixed).max(axis=1))
            movement = np.ptp(out, axis=0).max()
            print(m, len(order), 'DR1 minima', fine[:, :-1].min(axis=1),
                  'DR16', fine[:, -1], 'movement', movement)
            for n in (7, 14):
                print(n, 'flagged counts', (fine < .05/n).sum(axis=1))
                assert np.array_equal(base < .05/n, fine < .05/n)
                assert np.array_equal(doubled < .05/n, fine < .05/n)
            print("ranges by treatment", np.ptp(out, axis=0).max(axis=1))
            if movement >= .001:
                failed.append((m, len(order)))
    print("Registered precision misses", failed)


if __name__ == '__main__':
    run(*map(Path, sys.argv[1:]))
