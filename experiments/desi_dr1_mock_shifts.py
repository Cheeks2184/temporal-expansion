"""Retrospective DR1 sensitivity to one-at-a-time growth-response errors."""
from pathlib import Path
import sys
import json

import h5py
import numpy as np
from scipy.stats import chi2

from experiments.desi_dr1_amplitude import interval, metadata, geometry


def run(folder, path):
    rows = metadata(folder)+[(geometry(path)[0],path)]
    archive = Path(__file__).resolve().parents[1]/'data/desi-dr1-amplitude.json'
    grid = np.array(json.loads(archive.read_text()))
    # Rounded outwards over both 649 grids and both proxy definitions.
    dr16 = np.array([[1.094287,1.094312],[1.078929,1.078954]])
    for model in range(2):
        scores, ranges = [], []
        for j, (_, file) in enumerate(rows):
            with h5py.File(file) as f:
                cov = f['covariance/value'][:]
                obs = np.array([f['observable/shapefit/'+k+'/value'][0]
                                for k in ('qiso','qap','df','dm')])
            for sign in (-1,1):
                trial = obs.copy()
                trial[2] += sign*.2*np.sqrt(cov[2,2])
                pred = grid[:,model,j]
                residual = np.linalg.solve(np.linalg.cholesky(cov),(pred-trial).T).T
                scores.append(np.column_stack([(residual**2).sum(axis=1),residual[:,3]**2]))
                ranges.append([[interval(p,trial,cov,order) for order in ([0,1,3,2],[0,1,2])]
                               for p in pred])
        scores, ranges = map(np.array,(scores,ranges))
        print('model, maxima over bins/signs/grids, 636 pass',model,scores.max((0,1)),
              np.all(scores <= chi2.isf(.05/12,[4,1])))
        lo = ranges[...,0].max(axis=0)
        hi = ranges[...,1].min(axis=0)
        print('lower, upper, upper binding signed row',lo,hi,ranges[...,1].argmin(axis=0))
        print('1 and 1.10',[(lo<=b)&(b<=hi) for b in (1.,1.10)])
        print('worst and best overlap margin',hi.min(axis=0)-dr16[model,1],
              hi.max(axis=0)-dr16[model,0])
        move = abs(ranges-ranges[:,1:2]).max()
        print('max movement',move)
        assert move < .001 and lo.max() < 1 and hi.min() > 1 and hi.max() < 1.39


if __name__ == '__main__':
    np.set_printoptions(precision=10)
    run(*map(Path,sys.argv[1:]))
