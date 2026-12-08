"""Best attainable full DESI score if every non-transverse coordinate is free."""
from collections import Counter

import numpy as np
from scipy.linalg import cholesky, solve_triangular

from experiments.everpresent_log import anchor, distance_rows, histories
from experiments.mixed_bao import DistanceFit


def bound():
    fit = DistanceFit()
    _, vacuum, _ = fit.fit("vacuum")
    keep = fit.kind == "DM_over_rs"
    # Marginalize the data distribution over omitted rows. Slicing the inverse
    # covariance would condition on known omitted residuals and overstate reach.
    covariance = fit.chol @ fit.chol.T
    lower = cholesky(covariance[np.ix_(keep, keep)], lower=True)
    observed = solve_triangular(lower, (fit.chol @ fit.measured)[keep], lower=True)
    minima = [np.inf, np.inf]
    paired = Counter()
    for first in range(100000, 104096, 256):
        states = []
        for refined in (False, True):
            z, h, alive = histories(range(first, first+256), refined)
            rows = distance_rows(z, h[:, alive], fit)[keep]
            shape = solve_triangular(lower, rows, lower=True)
            scale = np.maximum(0., (observed @ shape) / np.sum(shape**2, axis=0))
            score = np.sum((observed[:, None] - shape*scale)**2, axis=0)
            minima[refined] = min(minima[refined], score.min(initial=np.inf))
            state = alive.astype(int)
            state[alive] += score <= vacuum + 6
            states.append(state)
        paired.update(zip(*states))
    print("Transverse lower bound; minimum coarse/fine", *minima)
    print("rows coarse, columns refined; ordered crash, over ceiling, within ceiling")
    for i in range(3):
        print([paired[i, j] for j in range(3)])


if __name__ == '__main__':
    if not anchor():
        raise SystemExit("Release gates failed")
    bound()
