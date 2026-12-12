"""Analytic space-time probability bound. The spatial covering is never built."""
from itertools import product
from math import exp, fsum, log, pi, sqrt
import numpy as np

from experiments.boss_primary_growth import inputs
from experiments.cold_crossing_risk import L, lattice


def replay():
    p = inputs('induced')
    h = p['H0']/100
    kh, count = lattice()
    variance = count @ (2*pi**2/(L*kh)**3*p['A_s']*(h*kh/.05)**(p['n_s']-1))

    # Cross-check by positive octant with independent coordinate reflection factors.
    total = 0
    terms = []
    for i, j, k in product(range(33), repeat=3):
        radius = sqrt(i*i+j*j+k*k)
        q = radius*2*pi/L
        if .05 <= q <= .2:
            weight = 2**sum(v > 0 for v in (i, j, k))
            total += weight
            terms.append(weight*p['A_s']*(q*h/.05)**(p['n_s']-1)/(4*pi*radius**3))
    assert total == count.sum()
    np.testing.assert_allclose(fsum(terms), variance, atol=0, rtol=1e-10)
    u = kh.max()*h*6.39493e-30*1e-6/1.38e-35
    sigma = sqrt(variance)/(.198*1.5)
    side = 10**9
    assert .05*(1-3*32*pi*total/side) > .045
    failure = side**3 * log(1e4)*86*sigma*sqrt(2)*exp(-.25*(.04/(11*sigma))**2)/.005
    print(total, u, sqrt(variance), 11*sigma, 86*sigma, failure)
    assert u <= .1 and failure <= .01


if __name__ == '__main__':
    replay()
