"""Static-nucleon Born freeze-out for energy-compensated relativistic lepton pairs."""

import argparse
from functools import lru_cache

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.special import expit

ME, Q = .51099895, 1.29333236       # electron mass and neutron-proton gap in MeV
GN, HBAR, TAU = 6.70883e-45, 6.582119569e-22, 879.4
START, EVENTS = 3., np.array([1., .7, .4, .2])
P_END = np.sqrt(Q**2 - ME**2)


@lru_cache
def rule(order):
    return leggauss(order)


def quadrature(lo, hi, order):
    nodes, weights = rule(order)
    return (lo + hi + (hi - lo) * nodes) / 2, weights * ((hi - lo) / 2)


def plasma(t, order):
    # Photon/electron thermodynamics. The heat capacity follows by taking
    # the temperature derivative of the electron occupation at fixed momentum.
    q, w = quadrature(0, 55, order)
    e = np.hypot(q, ME / t)
    f = expit(-e)
    factor = 2 / np.pi**2 * w * q**2
    rho = np.pi**2/15 + np.sum(factor * e * f)
    pressure = np.pi**2/45 + np.sum(factor * q**2 / (3*e) * f)
    heat = 4*np.pi**2/15 + np.sum(factor * e**2 * f * (1-f))
    return t**4*rho, t**3*(rho + pressure), t**3*heat


@lru_cache
def weak_scale(order):
    p, w = quadrature(0, P_END, order)
    e = np.hypot(p, ME)
    return 1 / (TAU * np.sum(w * p**2 * (Q-e)**2))


def rates(t, tnu, xi, order):
    """Return n→p and p→n proper rates in s⁻¹, with initial and final Pauli factors."""
    low, wl = quadrature(0, P_END, order)
    high, wh = quadrature(P_END, P_END + 55*max(t, tnu), order)
    p, w = np.r_[low, high], np.r_[wl, wh]
    e = np.hypot(p, ME)
    charged = expit(-e / t)
    empty = expit(e / t)

    # For E_e<Q the electron branch is neutron beta decay and its inverse.
    # Above the endpoint it is electron-neutrino capture and its inverse.
    enu = np.abs(e - Q)
    fnu = expit(xi - enu / tnu)
    fbar = expit(-xi - enu / tnu)
    forward = enu**2 * empty * np.where(e < Q, 1-fbar, fnu)
    reverse = enu**2 * charged * np.where(e < Q, fbar, 1-fnu)
    # The positron branch is present over the full charged-lepton momentum range.
    anti = expit(-xi - (e + Q) / tnu)
    forward += (e + Q)**2 * charged * (1-anti)
    reverse += (e + Q)**2 * empty * anti
    scale = weak_scale(order) * w * p**2
    return np.array([scale @ forward, scale @ reverse])


def evolution(xi, count, order):
    grid = np.linspace(0., np.log(START / EVENTS[-1]), count)
    initial_entropy = plasma(START, order)[1]
    compensation = (1 + 30/(7*np.pi**2)*xi**2 + 15/(7*np.pi**4)*xi**4)**(-.25)
    coeff = []
    for u in grid:
        t = START * np.exp(-u)
        rho, entropy, heat = plasma(t, order)
        reference = START * (entropy / initial_entropy)**(1/3)
        total = rho + 3 * (7*np.pi**2/120) * reference**4
        hubble = np.sqrt(8*np.pi*GN*total/3) / HBAR
        dt_du = heat / (3*hubble*entropy)
        coeff.append(dt_du * rates(t, reference * compensation, xi, order))
    coeff = np.array(coeff)
    # Positive rates vary rapidly. Interpolate their logarithms on log temperature.
    log_rate = CubicSpline(grid, np.log(coeff), axis=0)
    events = np.log(START / EVENTS)
    initial = coeff[0, 1] / coeff[0].sum()
    def rhs(u, x):
        down, up = np.exp(log_rate(u))
        return up - (down + up)*x
    result = solve_ivp(rhs, (grid[0], grid[-1]), [initial], t_eval=events,
                       method="DOP853", max_step=.025, rtol=2e-13, atol=2e-15)
    if not result.success:
        raise RuntimeError(result.message)
    # Exact homogeneous variation exp[-∫(up+down)du] for these same interpolants.
    nodes, weights = quadrature(0, grid[-1], order)
    optical_depth = weights @ np.exp(log_rate(nodes)).sum(axis=1)
    return result.y[0], .1*np.exp(-optical_depth)


def run():
    for count, order in ((81, 48), (161, 96)):
        errors = []
        for t in (.2, .7, 3.):
            for xi in (-.2, 0., .2):
                down, up = rates(t, t, xi, order)
                errors.append(abs((up/down)/np.exp(-Q/t-xi) - 1))
        decay = rates(.0001, .0001, 0., order)[0] * TAU
        print("resolution", count, order, "balance error", max(errors), "cold decay", decay)
        if max(errors) > 1e-10 or abs(decay-1) > 1e-7:
            raise ValueError("Weak-rate controls failed")
        zero, memory = evolution(0., count, order)
        print("X0", zero, "launch memory for delta X=0.1", memory)
        previous = None
        for eps in (.04, .02, .01):
            pos, mem_pos = evolution(eps, count, order)
            neg, mem_neg = evolution(-eps, count, order)
            odd = (pos-neg)/(2*eps)
            even = ((pos-zero)+(neg-zero))/(2*eps**2)
            print("eps", eps, "odd", odd, "even", even, "memory+", mem_pos, "memory-", mem_neg)
            if eps == .01:
                if not np.all(abs(even - previous) < np.maximum(.002*abs(even), 2e-7)):
                    raise ValueError("Amplitude refinement failed")
                if count > 81 and not np.all(abs(even - coarse) < np.maximum(.002*abs(even), 2e-7)):
                    raise ValueError("Numerical refinement failed")
                coarse = even
            previous = even
    # A finite periodic cosine control. Newton correction uses the measured
    # signed response; repeating at twice the phase count tests the spatial mean.
    amp = .04
    shift = -(even[-1] / (2*odd[-1])) * amp**2
    for phases in (12, 24):
        angles = np.arange(phases // 2 + 1) * 2*np.pi / phases
        weights = np.full(len(angles), 2 / phases)
        weights[[0, -1]] /= 2
        xi = shift + amp*np.cos(angles)
        mean_error = weights @ [evolution(v, count, order)[0][-1] - zero[-1] for v in xi]
        harmonic = weights @ (xi**2 * np.cos(2*angles))
        print("cosine control", phases, "shift", shift, "mean error", mean_error,
              "real complex Fourier coefficient", harmonic)
        if abs(harmonic - amp**2/4) > 1e-14:
            raise ValueError("Incorrect squared-field harmonic")
        if phases == 24 and abs(mean_error) > 1e-9:
            raise ValueError("Compensated spatial mean did not converge")
        shift -= mean_error / odd[-1]
    print("Final response passes registered size screen:", abs(even[-1]) > 1e-4)


if __name__ == "__main__":
    argparse.ArgumentParser(description=__doc__).parse_args()
    run()
