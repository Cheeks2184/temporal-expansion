"""Exact signed Fourier sums and finite-time total variation comparison."""
from math import pi, sqrt
import numpy as np


def bounds():
    d, a, start = 2e-8, 1e-10, 3e-11
    rho, r, hr = 2.72e-11, .178, 1.38e-35
    h, inv_mpc = .6716280741178966, 6.39493e-30
    length = 1000/(h*inv_mpc)
    hi = 9*sqrt(pi*pi*10.75/90)*(6e6)**2/2.4e27
    step = 1/400
    n = np.mgrid[-32:33,-32:33,-32:33].reshape(3,-1).T
    k = np.linalg.norm(n,axis=1)*2*pi
    keep = (k>=50)&(k<=200)
    assert keep.sum()==132940
    weights = (hi/(2*pi))**2*2*pi*pi/k[keep]**3
    diff = 2*np.sin(pi*n[keep,0]*step)/(step*length*a)
    power = weights*diff**2
    rms = sqrt(power.sum())
    variance = (1-2/pi)*np.sum((power/power.sum())**2)
    scale = sqrt(rho*r)/hr
    initial = sqrt(1.2)*2*sqrt(rho*r)*d*start**3/(.8*.99999*a)
    motion = 2*11*scale*d*a**4/(step*length*a)
    limit = (initial+motion)/rms
    gap = sqrt(2/pi)-limit
    assert gap>0
    failure = variance/(variance+gap**2)
    tail = len(weights)*weights.sum()/(6*scale*d**5)**2
    radius = .198*scale*d**5/(300*hr/start**2)
    return rms, variance, initial/rms, motion/rms, failure, tail, radius


if __name__ == '__main__':
    values = bounds()
    print(values)
    assert values[4]+values[5] < .01 and values[6] > 1
