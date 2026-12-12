"""Retrospective within-bin residual amplitudes, unknown cross-block noise."""
from pathlib import Path
import json
import sys

import h5py
import numpy as np
from scipy.stats import norm

from experiments.desi_dr1_shape import metadata, geometry
from experiments.eboss_qso_transfer import release

# Note 649 fine cb density derivative, in the released DR16 order.
DR16 = ([29.961490, 12.895540, .37030309], [30.005116, 12.910741, .37656896])


def estimate(pred, obs, cov, order):
    lower = np.linalg.cholesky(cov[np.ix_(order, order)])
    width = lower[-1, -1] / pred[2]
    return 1 - np.linalg.solve(lower, (pred-obs)[order])[-1] * width, width


def contrast(values):
    b, s = np.array(values).T
    i, j = np.triu_indices(len(b), 1)
    z = abs(b[i]-b[j]) / (s[i]+s[j])
    best = z.max()
    np.testing.assert_allclose(max(b-best*s), min(b+best*s), atol=1e-12, rtol=0)
    cutoff = norm.isf(.025 / len(z))
    rho = (s[:-1]**2+s[-1]**2-((b[:-1]-b[-1])/cutoff)**2)/(2*s[:-1]*s[-1])
    return best, (i[z.argmax()], j[z.argmax()]), best > cutoff, rho


def inputs(gal, qso, old):
    paths = metadata(gal) + [(geometry(qso)[0], qso)]
    _, obs, cov = release(old)
    root = Path(__file__).resolve().parents[1]
    grid = np.array(json.loads((root/'data/desi-dr1-amplitude.json').read_text()))
    blocks = []
    for _, path in paths:
        with h5py.File(path) as f:
            centers = [f['observable/shapefit/'+key+'/value'][0]
                       for key in ('qiso', 'qap', 'df', 'dm')]
            blocks.append((np.array(centers), f['covariance/value'][:]))
    assert len(blocks) == 6
    return [z for z, _ in paths], blocks, grid, obs, cov


def run(gal, qso, old):
    redshifts, blocks, grid, obs, cov = inputs(gal, qso, old)
    print('z', redshifts, 'cutoff', norm.isf(.025/21))
    for m in range(2):
        prior = estimate(np.array(DR16[m]), obs, cov, [0, 1, 2])
        for order in ([0, 1, 3, 2], [0, 1, 2]):
            results = []
            for i, predictions in enumerate(grid[:, m]):
                values = [estimate(p, *block, order)
                          for p, block in zip(predictions, blocks, strict=True)] + [prior]
                result = contrast(values)
                results.append(result)
                if i == 1:
                    print(m, order, np.array(values).T, result)
            movement = np.ptp([r[0] for r in results])
            print('movement', movement)
            assert movement < .001 and len({r[2] for r in results}) == 1


if __name__ == '__main__':
    np.set_printoptions(precision=9)
    run(*map(Path, sys.argv[1:]))
