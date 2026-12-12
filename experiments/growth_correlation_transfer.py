"""Cross-survey covariance needed to erase the conditional ELG contrast."""
import json
from pathlib import Path
import sys

import h5py
import numpy as np
from scipy.stats import norm

from experiments.growth_common_null import DR16, estimate, metadata, release


def projection(cov, order):
    cov = cov[np.ix_(order, order)]
    sd = np.sqrt(np.diag(cov))
    corr = cov / np.outer(sd, sd)
    # Unit-variance final residual in the standardized raw coordinates.
    w = np.linalg.inv(np.linalg.cholesky(corr))[-1]
    np.testing.assert_allclose(w @ corr @ w, 1.)
    return corr, w, np.arccos((corr @ w)[-1])


def run(gal, old):
    _, path = metadata(gal)[4]
    with h5py.File(path) as f:
        obs = np.array([f['observable/shapefit/'+name+'/value'][0]
                        for name in ('qiso', 'qap', 'df', 'dm')])
        cov = f['covariance/value'][:]
    grid = Path(__file__).resolve().parents[1] / 'data/desi-dr1-amplitude.json'
    pred = np.array(json.loads(grid.read_text()))[1, :, 4]
    _, center, matrix = release(old)
    three = [0, 1, 2]
    d, v, beta = projection(matrix, three)
    for order in ([0, 1, 3, 2], three):
        c, w, alpha = projection(cov, order)
        minimum = np.cos(min(np.pi, np.pi/2 + alpha + beta))
        leverage = np.linalg.norm(w, 1) * np.linalg.norm(v, 1)
        print(order, 'angles, minimum, leverage', alpha, beta, minimum, leverage)
        for model in range(2):
            b, s = estimate(pred[model], obs, cov, order)
            a, t = estimate(np.array(DR16[model]), center, matrix, three)
            target = (s*s+t*t-((a-b)/norm.isf(.025/21))**2)/(2*s*t)
            assert minimum < target < 0
            floor = -target / leverage
            block = -floor * np.sign(np.outer(w, v))
            eig = np.linalg.eigvalsh(np.block([[c, block], [block.T, d]]))[0]
            assert eig > 1e-6 and abs(w @ block @ v - target) < 1e-12
            print(model, target, floor, eig, 'forced rejection', np.array([.01,.05,.10]) < floor)


if __name__ == '__main__':
    run(*map(Path, sys.argv[1:]))
