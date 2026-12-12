"""Correlated Gaussian volume exceedance in a finite linear cb band."""
from pathlib import Path
import sys

import numpy as np
from scipy.special import ndtr

from experiments.acoustic_class_transfer import Z, linear_inputs

L = 1000.
DC = 3/20*(12*np.pi)**(2/3)


def lattice():
    # Full signed shell degeneracies, including the negative partners.
    u = np.arange(-32,33)**2
    j, count = np.unique(u[:,None,None]+u[None,:,None]+u[None,None,:], return_counts=True)
    k = 2*np.pi*np.sqrt(j)/L
    keep = (.05 <= k) & (k <= .20)
    return k[keep], count[keep]


def evaluate(binary, model, fine):
    kh, count = lattice()
    full, _, _, pars = linear_inputs(binary, model, fine, kh)
    k = kh*pars['H0']/100
    primordial = pars['A_s']*(k/.05)**(pars['n_s']-1)
    for i in (0,-1):
        power = (2*np.pi**2/(L*kh)**3)*primordial*full[i,0]**2
        variance = count@power
        effective = variance**2/(count@power**2)
        t = DC/np.sqrt(variance)
        p = ndtr(-t)
        residual = p*(1-p)-np.exp(-t*t)/(2*np.pi)
        lower = p**2/(p**2+residual/effective)
        print(model, fine, Z[i], count.sum(), np.sqrt(variance), effective, p, lower, flush=True)
        yield np.sqrt(variance), effective, lower


if __name__ == '__main__':
    for name in ('induced','vacuum'):
        coarse, fine = (np.array(list(evaluate(Path(sys.argv[1]).resolve(),name,f)))
                        for f in (False,True))
        change = abs(coarse[:,:2]/fine[:,:2]-1).max()
        print('refinement',change)
        assert change < .001
