"""Power of a paired ACT mean loss limit, with no observed sky."""
from pathlib import Path
from statistics import NormalDist
import sys

import numpy as np

from experiments.act_resolution import load_geometry

NORMAL = NormalDist()
Z = NORMAL.inv_cdf(.95)
MARGINS = (.5, .125, .03125)


def limit(vacuum, rolling, truths):
    # Only the coordinate along the difference survives subtraction.
    direction = vacuum - rolling
    size = np.linalg.norm(direction)
    if size == 0:
        return np.array([0., 1., 1., 1.])
    worst = np.max((truths - (vacuum + rolling) / 2) @ direction)
    needed = worst + size * (Z + NORMAL.inv_cdf(.8))
    return np.array([needed] + [NORMAL.cdf((m - worst) / size - Z) for m in MARGINS])


def run(folder):
    _, _, chol = load_geometry(folder)
    table = np.loadtxt(Path(__file__).resolve().parents[1] /
                       'data/act-restricted-resolution.csv', delimiter=',', skiprows=1)
    changes = []
    for n in (4, 10):
        for corrected in (True, False):
            grids = []
            for fine in (0, 1):
                rows = table[table[:, 0] == fine][:n]
                np.testing.assert_array_equal(rows[:, 1], np.arange(1, n + 1))
                predictions = np.linalg.solve(chol[:n, :n], rows[:, 2:6]).T
                if corrected:
                    predictions *= np.sqrt((790 - n) / 791)
                results = []
                for i in (0, 2):
                    v, r = predictions[i:i+2]
                    results.append(limit(v, r, v[None]))
                    for e in (0., .01, .02):
                        sky = np.vstack([(1-e)*predictions, (1+e)*predictions])
                        results.append(limit(v, r, sky))
                grids.append(np.array(results))
            print(n, corrected, grids[1])
            changes.append(abs(grids[0] - grids[1]).max())
            np.testing.assert_array_equal(grids[0][:, 1:] >= .8, grids[1][:, 1:] >= .8)
    print('maximum movement', max(changes))
    assert max(changes) < .01


if __name__ == '__main__':
    run(Path(sys.argv[1]))
