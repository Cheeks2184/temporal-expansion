"""Propagate mock-sized coordinate displacements, without adding covariance."""
from itertools import product
from pathlib import Path
import json
import sys

import h5py
import numpy as np
from scipy.stats import chi2

from experiments.desi_dr1_amplitude import interval, metadata, geometry

# Gsponer et al. Table 4, with columns reordered into geometry, growth, slope.
SCALES = np.array([[.15,.06,.08,.21],[.08,.05,.02,.23],[.13,.07,.13,.18],
                   [.15,.07,.08,.45],[.08,.07,.12,.31],[.05,.10,.07,.27]])


def corners(obs,cov,scale):
    iso,ap = obs[:2]
    powers = np.array([2/3,-1/3])
    pair = iso*ap**powers
    jac = np.eye(4)
    jac[:2,:2] = np.column_stack([pair/iso,powers*pair/ap])
    shifts = np.array(list(product([-1,1],repeat=4)))*scale*np.sqrt(np.diag(jac@cov@jac.T))
    affine = obs+np.linalg.solve(jac,shifts.T).T
    exact = affine.copy()
    para,perp = (pair+shifts[:,:2]).T
    assert min(para.min(),perp.min())>0
    exact[:,0] = (para*perp**2)**(1/3)
    exact[:,1] = para/perp
    return np.stack([affine,exact])


def run(folder,path):
    rows = metadata(folder)+[(geometry(path)[0],path)]
    root = Path(__file__).resolve().parents[1]/'data'
    grid = np.array(json.loads((root/'desi-dr1-amplitude.json').read_text()))
    scores = np.empty((2,3,2,6,16,2))
    limits = np.empty((*scores.shape,2))
    for j,(_,file) in enumerate(rows):
        with h5py.File(file) as f:
            cov = f['covariance/value'][:]
            obs = np.array([f['observable/shapefit/'+k+'/value'][0]
                            for k in ('qiso','qap','df','dm')])
        for a,views in enumerate(corners(obs,cov,SCALES[j])):
            for s,view in enumerate(views):
                white = (grid[:,:,j]-view)@np.linalg.inv(np.linalg.cholesky(cov)).T
                scores[a,:,:,j,s] = np.stack([(white**2).sum(-1),white[...,3]**2],axis=-1)
                for g,m in product(range(3),range(2)):
                    for k,order in enumerate(([0,1,3,2],[0,1,2])):
                        limits[a,g,m,j,s,k] = interval(grid[g,m,j],view,cov,order)
    assert np.isfinite(limits).all()
    lo = limits[...,0].max(axis=(3,4))
    hi = limits[...,1].min(axis=(3,4))
    print('worst scores by map,model,test',scores.max(axis=(1,3,4)))
    print('lower,upper by map,grid,model,test',lo,hi)
    print('binding upper bins',limits[...,1].min(axis=4).argmin(axis=3))
    cuts = chi2.isf(.05/12,[4,1])
    flip = np.count_nonzero((scores[0]<=cuts)!=(scores[1]<=cuts))
    grid_change = abs(limits-limits[:,1:2]).max()
    map_change = abs(limits[0]-limits[1]).max()
    print('flips, grid and map movement',flip,grid_change,map_change)
    print('intersection movement',max(abs(lo[0]-lo[1]).max(),abs(hi[0]-hi[1]).max()))
    assert grid_change < .001 and map_change < .002 and flip == 0


if __name__ == '__main__':
    np.set_printoptions(precision=9)
    run(*map(Path,sys.argv[1:]))
