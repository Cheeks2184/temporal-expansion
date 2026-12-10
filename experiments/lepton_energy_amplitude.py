"""A conditional sharp Fourier-amplitude budget for a relativistic lepton pair."""

from math import acos, cos, pi
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import expit


A, B = 30/(7*pi**2), 15/(7*pi**4)
CAP, BUDGET = 0.1**2, 1e-4


def cost(x):
    return x*(A+B*x)


def optimum(theta, multiplier):
    c = np.cos(theta)
    if multiplier == 0:
        return CAP*(c > 0)
    return np.clip((c/multiplier-A)/(2*B), 0, CAP)


def mean_piecewise(func, multiplier):
    # Resolve both edges of the narrow region with fractional occupancy.
    levels = [multiplier*A, multiplier*(A+2*B*CAP)]
    edges = sorted({0., pi, *(acos(t) for t in levels if 0 <= t <= 1)})
    return sum(quad(func, a, b, epsabs=1e-16)[0] for a, b in zip(edges, edges[1:]))/pi


def amplitude():
    def budget_gap(lam):
        return mean_piecewise(lambda u: cost(optimum(u, lam)), lam)-BUDGET
    lam = brentq(budget_gap, 0., 1/A, xtol=1e-15)
    amp = mean_piecewise(lambda u: optimum(u, lam)*cos(u), lam)
    def support(u):
        x = optimum(u, lam)
        return x*cos(u)-lam*cost(x)
    dual = lam*BUDGET+mean_piecewise(support, lam)
    np.testing.assert_allclose([budget_gap(lam), dual-amp], [0., 0.], atol=2e-14)
    # Independent midpoint quadrature over the entire periodic phase, re-solving the budget.
    theta = (np.arange(131072)+.5)*(2*pi/131072)
    root = brentq(lambda m: np.mean(cost(optimum(theta, m)))-BUDGET, 0., 1/A)
    discrete = np.mean(optimum(theta, root)*np.cos(theta))
    assert abs(discrete-amp) < 1e-11
    print("lambda, cost, primal, dual, independent grid, real harmonic",
          lam, BUDGET, amp, dual, discrete, 2*amp)
    return amp


def compensation():
    q = np.array([0.5, 1., 3., 6.])
    f = expit(-q)
    spectral = f*(1-f)*(1-2*f) - (A/4)*2*q*f*(1-f)
    reference = 7*pi**4/60
    errors = []
    for xi in (.1, .05, .025):
        x = xi**2
        ratio = (1+cost(x))**(-.25)
        def pair(p):
            return expit(xi-p/ratio)+expit(-xi-p/ratio)
        energy = quad(lambda p: p**3*pair(p), 0, np.inf, epsabs=1e-12, epsrel=1e-12)[0]
        assert abs(energy/reference-1) < 5e-13
        error = max(abs((pair(q)-2*f)/x-spectral))
        errors.append(error)
        print("xi, compensated temperature, relative energy residual, spectral error",
              xi, ratio, energy/reference-1, error)
    assert all(b < .26*a for a, b in zip(errors, errors[1:]))


if __name__ == "__main__":
    amplitude()
    compensation()
