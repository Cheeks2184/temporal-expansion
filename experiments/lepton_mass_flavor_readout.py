"""A charge-neutral mass-basis redistribution invisible to common-velocity electron readout."""

from math import pi
import numpy as np
from scipy.integrate import quad
from scipy.special import expit, zeta

from experiments.lepton_energy_amplitude import A, cost


def run(xi=.1):
    weights = np.array([.68, .30, .02])
    direction = np.roll(weights, -1) - np.roll(weights, -2)
    r = (1+cost(xi**2))**(-.25)

    def shape(q):
        return .5*(expit(xi-q/r) + expit(-xi-q/r)) - expit(-q)

    def moment(power):
        return quad(lambda q: q**power * shape(q), 0, np.inf, epsabs=1e-14)[0]

    q = np.linspace(0, 65, 513)
    base = expit(-q)
    for amplitude in (-.25, .25):
        occupation = base + amplitude * direction[:, None] * shape(q)
        assert np.all((occupation >= 0) & (occupation <= 1))
        np.testing.assert_allclose(weights @ occupation, base, rtol=1e-14, atol=0.)
        np.testing.assert_allclose(occupation.sum(axis=0), 3*base, rtol=1e-14, atol=0.)
    number, energy = moment(2), moment(3)
    predicted = np.log(2) - 9*A*zeta(3)/8
    print("xi, direction, energy, number, number/xi^2, leading",
          xi, direction, energy, number, number/xi**2, predicted)
    assert abs(energy) < 3e-14 and number > 0
    # Dimensionless density contrast of the three-species sum on this prepared
    # slice for two massless labels and one with m/T0=u. Remove common factors.
    for u in (0., 1., 10., 100.):
        difference = quad(lambda q: q**2 * (u*u/(np.hypot(q, u)+q)) * shape(q),
                          0, np.inf, epsabs=1e-14)[0]
        print("m/T0, delta rho kernel per unit spatial amplitude", u, direction[-1]*difference)
    return abs(number/xi**2 - predicted)


if __name__ == "__main__":
    errors = [run(xi) for xi in (.1, .05, .025)]
    assert all(b < .26*a for a, b in zip(errors, errors[1:]))
