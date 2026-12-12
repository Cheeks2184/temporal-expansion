"""Retrospective common-amplitude feasibility, preserving within-bin covariance."""
from pathlib import Path
import sys
import json

import h5py
import numpy as np
from scipy.stats import chi2

from experiments.desi_dr1_shape import metadata, geometry, theory


def interval(pred, obs, cov, order):
    # Put growth last, so all the other whitened coordinates are b-independent.
    lower = np.linalg.cholesky(cov[np.ix_(order, order)])
    residual = np.linalg.solve(lower, (pred-obs)[order])
    full, last = chi2.isf(.05/12, [len(order), 1])
    budget = min(last, full-residual[:-1]@residual[:-1])
    if budget < 0:
        return np.array([np.inf, -np.inf])
    assert pred[2] > 0
    ends = 1 + (np.array([-1, 1])*np.sqrt(budget)-residual[-1])*lower[-1,-1]/pred[2]
    for b in ends:
        shifted = pred.copy()
        shifted[2] *= b
        error = (shifted-obs)[order]
        norm = error@np.linalg.solve(cov[np.ix_(order, order)], error)
        if b == 0:
            assert norm <= full+1e-10 and norm-residual[:-1]@residual[:-1] <= last+1e-10
            continue
        np.testing.assert_allclose(max(norm/full, (norm-residual[:-1]@residual[:-1])/last),
                                   1, atol=1e-10, rtol=0)
    ends[0] = max(0, ends[0])
    return ends


def analyse(rows, grid):
    # Intersections of the two earlier surveys, table 584, total then cb.
    previous = np.array([[[1.09918,1.21759],[1.09440,1.21242]],
                         [[1.08374,1.18507],[1.07904,1.18005]]])
    for order in ([0,1,3,2], [0,1,2]):
        results = []
        for j, (z, path) in enumerate(rows):
            with h5py.File(path) as f:
                obs = np.array([f['observable/shapefit/'+k+'/value'][0]
                                for k in ('qiso','qap','df','dm')])
                cov = f['covariance/value'][:]
            results.append([[interval(p,obs,cov,order) for p in models] for models in grid[:,:,j]])
        bounds = np.array(results)
        move = np.max(np.abs(bounds-bounds[:,1:2]))
        print('order, max movement', order, move)
        assert move < .001
        for m in range(2):
            lo, hi = bounds[:,:,m,0].max(0), bounds[:,:,m,1].min(0)
            print('model, rows, binding, intersection',m,bounds[:,1,m],
                  bounds[:,1,m,0].argmax(),bounds[:,1,m,1].argmin(),lo,hi)
            for decision in (lo<=hi,(lo<=1.10)&(1.10<=hi)):
                assert np.all(decision==decision[1])
            for left,right in previous[m]:
                overlap = np.array([np.minimum(hi,right+eps)-np.maximum(lo,left-eps)
                                    for eps in (-.0001,.0001)])
                print('earlier, overlap widths',left,right,overlap)
                if not np.all((overlap>=0)==(overlap[0,1]>=0)):
                    print("UNRESOLVED under registered rounding stress")


if __name__ == '__main__':
    path = Path(sys.argv[3])
    rows = metadata(Path(sys.argv[2]))+[(geometry(path)[0],path)]
    archive = Path(__file__).resolve().parents[1]/'data/desi-dr1-amplitude.json'
    if sys.argv[1] == '--archive':
        grid = np.array(json.loads(archive.read_text()))
    else:
        grid = theory(Path(sys.argv[1]).resolve(), [z for z,_ in rows])
    np.set_printoptions(precision=12)
    print('grid',grid.tolist())
    analyse(rows, grid)
