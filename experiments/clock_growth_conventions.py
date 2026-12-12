"""DR16 proxy at the DR1 training convention. No joint survey likelihood."""
from pathlib import Path
import sys
import numpy as np

from experiments.desi_dr1_qso import distances
from experiments.desi_dr1_shapefit import transfer_grid, physics
from experiments.eboss_qso_transfer import release
from experiments.eboss_wigglez_amplitude import interval


# From the three 643 grids, ordered standard coarse, standard fine, denser filter.
UPPER = np.array([[[1.100007864428,1.100007638653,1.100000318972],
                   [1.094349121919,1.094348906016,1.094348906016]],
                  [[1.096194009766,1.096193827287,1.096186908150],
                   [1.091283509804,1.091283287819,1.091283287819]]])


def endpoints(binary, root):
    z, obs, cov = release(root)
    for index, name in enumerate(('induced','vacuum')):
        checks = []
        for fine in (False, True):
            volume, ratio, _ = distances(binary, name, z, fine)
            transverse = volume/(z*ratio)**(1/3)
            step = .005 if fine else .01
            zs = (1+z)*np.exp(np.array([-step,0,step]))-1
            rows = transfer_grid(binary, physics(name), fine, zs)
            rates = [(rows[0][1]-rows[2][1])/(2*step),rows[1][2]]
            results = []
            for rate in rates:
                p = np.array([transverse,transverse*ratio,rate])
                edges = interval(p,obs,cov,1,7.815,3.842)
                print(name,fine,'prediction, b',p,edges,flush=True)
                results.append(edges)
            checks.append(results)
        movement = np.max(np.abs(np.subtract(*checks)))
        gaps = UPPER[index][None,None,:,:]-np.array(checks)[:,:,0,None,None]
        print('max movement',movement,'gap min and max, rows derivative/velocity, columns full/marginal',
              gaps.min(axis=(0,3)),gaps.max(axis=(0,3)))
        assert movement < .0001


if __name__ == '__main__':
    np.set_printoptions(precision=10)
    endpoints(Path(sys.argv[1]).resolve(),Path(sys.argv[2]))
