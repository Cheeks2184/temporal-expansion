"""Within-block growth scores with a marginal score and distance audit."""
from pathlib import Path
import sys

import numpy as np

from experiments.growth_common_null import inputs, DR16
from experiments.growth_paired_loss import component, score


def growth(pred, obs, cov, other):
    order = [*other, 2]
    # Whiten growth last to remove the response predicted by this block's
    # geometry and, if retained, shape. Keep the two fixed means distinct.
    root = np.linalg.cholesky(cov[np.ix_(order, order)])
    r, v = np.linalg.solve(root, (pred-obs)[:, order].T)[-1]
    loss, distance = (r-v)*(r+v)/2, abs(r-v)
    joint, total = component(pred, obs, cov, sorted(order))
    marginal, rest = component(pred, obs, cov, other)
    np.testing.assert_allclose([loss+marginal, distance**2+rest**2],
                               [joint, total**2], rtol=0, atol=1e-11)
    return loss, distance


def run(*paths):
    _, blocks, grid, obs, cov = inputs(*paths)
    old = growth(np.array(DR16), obs, cov, [0, 1])
    for margin in (.5, .125):
        print('DR16', margin, score([old], margin)[0])
        for other in ([0, 1, 3], [0, 1]):
            parts = [[growth(p, *block, other) for p, block in
                      zip(pred.transpose(1, 0, 2), blocks, strict=True)]
                     for pred in grid]
            for extra in ([], [old]):
                results = [score(row+extra, margin) for row in parts]
                checks = np.array([row[4:] for row, _ in results])
                passed = np.c_[checks[:, :2] < margin, checks[:, 2:] >= .8]
                movement = np.ptp(checks, axis=0).max()
                print(len(other), 6+len(extra), margin, results[1], 'movement', movement)
                assert np.all(passed == passed[1]) and movement < .002


if __name__ == '__main__':
    np.set_printoptions(precision=9)
    run(*map(Path, sys.argv[1:]))
