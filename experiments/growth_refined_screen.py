"""Cross fine DR1 filters with the two highest primary resolutions."""
import csv
from itertools import product
from pathlib import Path
import sys

import numpy as np

from experiments.clock_planck_mixture import calibration
from experiments.growth_calibration_screen import probabilities
from experiments.growth_common_null import inputs, estimate, DR16


def run(*paths):
    _, blocks, grid, obs, cov = inputs(*paths)
    root = Path(__file__).resolve().parents[1]/'data'
    with (root/'growth-primary-refinement.csv').open() as stream:
        rows = list(csv.DictReader(stream))
    keys = list(product(('induced','vacuum'),(-.01,0.,.01)))
    assert [(r['model'],float(r['delta_tau'])) for r in rows] == keys
    scores = np.array([[float(r[k]) for k in ('plik','lowT','lowE')]
                       for r in rows]).reshape(2,3,3)
    new = scores.sum(axis=2)
    fine = calibration()[1]
    print('primary penalty change', (new-fine)-(new-fine)[:,1:2])
    for m in range(2):
        old = estimate(np.array(DR16[m]),obs,cov,[0,1,2])
        for order in ([0,1,3,2],[0,1,2]):
            out = []
            for preds,training in product(grid[1:], (fine,new)):
                b,s = np.array([estimate(p,*block,order) for p,block in
                                zip(preds[m],blocks,strict=True)]+[old]).T
                out.append(probabilities(b,s,training[m]))
            movement = np.ptp(out,axis=0).max(axis=1)
            print(m,len(order),'movement',movement,'precision',movement<.001,
                  'DR16',out[-1][:,-1],'minimum DR1',np.min(np.array(out)[:,:,:-1]))
            for n in (7,14):
                assert np.all((np.array(out)<.05/n)==(out[0]<.05/n))


if __name__ == '__main__':
    run(*map(Path,sys.argv[1:]))
