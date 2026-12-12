"""Retrospective DESI shape comparison for the local scalar copy."""
from math import expm1, sqrt

import numpy as np
from scipy.integrate import solve_ivp
from scipy.stats import chi2

from experiments.annular_canonical import CALIBRATIONS, kinetic, match
from experiments.mixed_bao import DistanceFit, hubble_distance


def positive(x, epsilon):
    if x >= epsilon:
        return x
    gap = epsilon-x
    return epsilon + gap*expm1(-epsilon/gap)


def continued(z, point, tol):
    dust, _ = match(*point)
    epsilon = kinetic(1, *point)/10

    def rhs(redshift, state):
        a = 1/(1+redshift)
        enthalpy = positive(kinetic(a, *point), epsilon)
        if enthalpy <= 0:
            raise ArithmeticError("lost positivity")
        return 3*a*enthalpy, 1/sqrt(dust/a**3+state[0])

    sol = solve_ivp(rhs, (0, max(z)), [1-dust, 0], method="DOP853",
                    dense_output=True, atol=tol/100, rtol=tol)
    if not sol.success:
        raise RuntimeError(sol.message)
    rho, transverse = sol.sol(z)
    return 1/np.sqrt(dust*(1+z)**3+rho), transverse


def compare(order, tol):
    fit = DistanceFit(order)

    def baseline(point):
        def radial(z):
            return hubble_distance(z, "lapse", [*point, 2])
        return radial(fit.z), fit.z*(radial(fit.nodes) @ fit.weights)

    for name, (vacuum, rolling) in CALIBRATIONS.items():
        original = baseline(rolling)
        target = fit.score_distances(*original)[1]*fit.whiten_distances(*original)
        for model, pair in (("rolling", original), ("vacuum", baseline(vacuum)),
                            ("scalar", continued(fit.z, rolling, tol))):
            score, ruler = fit.score_distances(*pair)
            shape = fit.whiten_distances(*pair)
            projection = (shape @ target)/(shape @ shape)
            if projection <= 0:
                raise ValueError("nonpositive template normalization")
            separation = np.linalg.norm(target-projection*shape)
            print(name, model, score, ruler, separation)
            yield score, ruler, separation


if __name__ == "__main__":
    print("warning threshold", chi2.ppf(.95, 12))
    coarse = list(compare(48, 1e-9))
    fine = list(compare(96, 1e-11))
    np.testing.assert_allclose(coarse, fine, rtol=0, atol=1e-5)
