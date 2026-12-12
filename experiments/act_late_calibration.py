"""Blinded minimax linear contrast. Only ACT windows and covariance are loaded."""
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import minimize

from experiments.act_resolution import load_geometry


def certificate(base, late, width):
    # Two hulls, independent mixtures. The returned bounds are checked directly,
    # so an optimizer status or a small objective change cannot decide the test.
    a, b = [np.vstack([(1-width)*v,(1+width)*v]) for v in (base,late)]
    matrix = np.vstack([-a,b])
    def objective(x):
        gap = x@matrix
        return .5*(gap@gap), matrix@gap
    groups = np.kron(np.eye(2),np.ones((1,len(a))))
    fit = minimize(objective, np.ones(len(matrix))/len(a), jac=True,
                   bounds=[(0.,1.)]*len(matrix), method='SLSQP',
                   constraints={'type':'eq','fun':lambda x: groups@x-1,
                                'jac':lambda x: groups},
                   options={'ftol':1e-13,'maxiter':500})
    weights = np.maximum(fit.x.reshape(2,-1),0)
    weights /= weights.sum(axis=1,keepdims=True)
    gap = weights.ravel()@matrix
    upper = np.linalg.norm(gap)
    lower = 0.
    if upper > 1e-10:
        direction = gap/upper
        lower = max(0.,(b@direction).min()-(a@direction).max())
    assert -1e-11 <= upper-lower < 1e-5, (width,lower,upper,fit.message)
    return lower,upper


def evaluate(base,late):
    results = []
    for w in (0,.01,.02,.05):
        low,high = certificate(base,late,w)
        assert low >= 2 or high < 2
        results.append(low)
    assert results[-1] < 2
    left,right = 0.,.05
    if results[0] < 2:
        return np.array(results+[-1.])
    while right-left > 1e-6:
        mid = (left+right)/2
        lo,hi = certificate(base,late,mid)
        if lo >= 2:
            left = mid
        elif hi < 2:
            right = mid
        else:
            # A bracket on either side can certify an ambiguous midpoint.
            assert certificate(base,late,mid-1e-6)[0] >= 2
            assert certificate(base,late,mid+1e-6)[1] < 2
            left,right = mid-1e-6,mid+1e-6
            break
    print('width bracket',left,right)
    return np.array(results+[left])


def run(folder):
    _,_,chol = load_geometry(folder)
    root = Path(__file__).resolve().parents[1]/'data'
    arrays = [np.loadtxt(root/f'act-{name}.csv',delimiter=',',skiprows=1)
              for name in ('restricted-resolution','late-weyl')]
    for n in (4,10):
        grids = []
        for fine in (0,1):
            spectra = []
            for array in arrays:
                rows = array[array[:,0]==fine][:n]
                np.testing.assert_array_equal(rows[:,1],np.arange(1,n+1))
                spectra.append(np.linalg.solve(chol[:n,:n],rows[:,2:6]).T*np.sqrt((790-n)/791))
            result = evaluate(*spectra)
            print(n,fine,result,'signed spare per side at .01',(result[1]-2)/2)
            grids.append(result)
        assert max(abs(grids[0][:4]-grids[1][:4])) < .05
        np.testing.assert_array_equal(grids[0][:4]>=2,grids[1][:4]>=2)
        assert abs(grids[0][-1]-grids[1][-1]) < .001


if __name__ == '__main__':
    run(Path(sys.argv[1]))
