"""Distance infimum with a nonnegative scalar potential and fixed rescaling."""
from math import sqrt

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

from experiments.annular_canonical import CALIBRATIONS, match


def boundary(point, order):
    m, y = point
    dust, _ = match(*point)
    initial = 1-dust

    def target(z):
        return (dust/m)*(1-m)/sqrt(y+(1-y)/(1+z)**6)

    if order:
        nodes, weights = np.polynomial.legendre.leggauss(order)

    def integral(fn, lo, hi):
        if order:
            return (hi-lo)/2*sum(w*fn(lo+(hi-lo)*(x+1)/2)
                                  for x, w in zip(nodes, weights))
        return quad(fn, lo, hi, epsabs=1e-14, epsrel=1e-12)[0]

    end = brentq(lambda z: initial*(1+z)**6-target(z), 0, .295, xtol=1e-14)

    def deficit(b):
        cap = target(b)
        switch = min(b, (cap/initial)**(1/6)-1)

        def integrand(z):
            u = 1+z
            rho = min(initial*u**6, cap)
            return 1/sqrt(dust*u**3+rho)-1/sqrt(dust*u**3+target(z))

        return integral(integrand, 0, switch)+integral(integrand, switch, b)

    limit = brentq(deficit, end, .295, xtol=1e-14)
    return end, limit, deficit(.295), deficit(.01)


if __name__ == "__main__":
    for name, (_, point) in CALIBRATIONS.items():
        rows = [boundary(point, n) for n in (0, 32, 64)]
        for row in rows:
            print(name, *row)
        np.testing.assert_allclose(rows[1:], [rows[0]]*2, rtol=0, atol=1e-7)
