"""Finite-band scalar momentum budgets at x=.6, in eV units."""
from math import exp, pi, sqrt
import numpy as np

from experiments.boss_primary_growth import inputs
from experiments.cold_crossing_risk import L, lattice


def check():
    kh, count = lattice()
    h = inputs('induced')['H0']/100
    x, b, d, rho = .6, 1e-10, 2e-8, 2.72e-11
    speed = sqrt(.178)*d*b*b
    hi = 9*sqrt(pi*pi*10.75/90)*(6e6)**2/2.4e27
    box = b*x*L/(h*6.39493e-30)
    volume = box**3
    k = kh*L/box
    power = hi**2/(2*(kh*L)**3)
    irreducible = 1/(4*volume**2*power)
    for factor in (0,1):
        drift = -factor*k*k/hi
        velocity = irreducible+drift**2*power
        # Cholesky representation avoids subtracting almost equal products.
        np.testing.assert_allclose(4*volume**2*power*irreducible,1,rtol=1e-14)
        norm2 = exp(.1)*count.sum()*(count@velocity)
        bound = x**3*exp(.078)*1.001/(sqrt(rho)*speed)
        risk = bound**2*norm2/.001**2
        print(factor,'k/H range',k.min()/hi,k.max()/hi,'velocity rms',sqrt(count@velocity),
              'U norm rms ceiling',bound*sqrt(norm2),'risk',risk)
        assert np.isfinite(risk) and risk<.001


if __name__ == '__main__':
    check()
