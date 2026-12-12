"""Upper bounds on spatial Hermite moments by positive Fourier aliasing."""
from math import factorial
from pathlib import Path
import sys

import numpy as np
from scipy.special import eval_hermitenorm, ndtr

from experiments.acoustic_class_transfer import linear_inputs
from experiments.cold_crossing_risk import DC, L, lattice


def moments(n, kh, weights):
    # Store only the first octant and exploit coordinate reflection.
    indices = np.rint(n*np.fft.fftfreq(n)).astype(int)
    shell = np.rint((kh*L/(2*np.pi))**2).astype(int)
    table = np.zeros(3*(n//2)**2+1)
    table[shell] = weights
    u = indices**2
    grid = table[u[:,None,None]+u[None,:,None]+u[None,None,:n//2+1]]
    corr = np.fft.irfftn(grid, axes=(0,1,2), norm='forward')
    assert abs(corr[0,0,0]-1) < 1e-12
    r = corr[:n//2+1,:n//2+1,:n//2+1].copy()
    multi = np.full(len(r),2.)
    multi[[0,-1]] = 1
    term = multi[:,None,None]*multi[None,:,None]*multi[None,None,:]/n**3
    result = [1.]
    for j in range(1,33):
        term *= r
        result.append(term.sum())
    return np.array(result)


def bound(t, m, order):
    p = ndtr(-t)
    coeff = np.array([np.exp(-t*t)/(2*np.pi)*eval_hermitenorm(j-1,t)**2/factorial(j)
                      for j in range(1,order)])
    tail = p*(1-p)-coeff.sum()
    assert tail >= 0 and order%2 == 0
    variance = coeff[1:]@m[2:order] + tail*m[order]
    return p*p/(p*p+variance)


def check(binary, name, fine):
    kh, count = lattice()
    full, _, _, pars = linear_inputs(binary, name, fine, kh)
    k = kh*pars['H0']/100
    w = 2*np.pi**2/(L*kh)**3*pars['A_s']*(k/.05)**(pars['n_s']-1)*full[0,0]**2
    sigma = np.sqrt(count@w)
    w /= sigma**2
    m, ref = (moments(n,kh,w) for n in (128,160))
    for a in (m,ref):
        assert abs(a[1]) < 1e-14 and abs(a[2]-count@w**2)<1e-14
        assert np.all(a[2:]>=0)
    # No nonzero multiple of either mesh fits in four input vectors.
    np.testing.assert_allclose(m[:5],ref[:5],rtol=0,atol=1e-14)
    result = np.array([[bound(DC/sigma,a,n) for n in (16,32)] for a in (m,ref)])
    print(name, fine, sigma, ref[2:6], result, flush=True)
    assert abs(result[0]-result[1]).max() < .002
    return result


if __name__ == '__main__':
    for model in ('induced','vacuum'):
        a,b = (check(Path(sys.argv[1]).resolve(),model,f) for f in (False,True))
        np.testing.assert_array_equal(a>.95,b>.95)
