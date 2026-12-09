"""Registered smooth-limit growth shape comparison using BOSS DR12 covariance."""
import argparse
import hashlib
import io
import tarfile
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

from experiments.asymptotic_radiation import starting_state
from experiments.radiation_distance_witness import RATIO, background_solution

Z = np.array([.38, .51, .61])
ARCHIVE_SHA = "23c82f1b17279176167d7de62dac197be36f41c135fa38116f43abec771aac32"
MEMBER = "COMBINEDDR12_final_consensus_dM_Hz/final_consensus_covtot_dM_Hz_fsig.txt"


def growth_covariance(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != ARCHIVE_SHA:
        raise ValueError("Unexpected SDSS collaboration archive")
    with tarfile.open(path, "r:gz") as archive:
        covariance = np.loadtxt(io.BytesIO(archive.extractfile(MEMBER).read()))
    # Each redshift contributes D_M, H, fσ8 in that order. Marginalize by
    # selecting covariance entries before whitening the vectors.
    assert covariance.shape == (9, 9)
    np.testing.assert_array_equal(covariance, covariance.T)
    np.linalg.cholesky(covariance)
    return covariance[2::3, 2::3]


def restricted_terms(a, matter, y):
    dust = matter / a**3
    radiation = dust * RATIO / a
    shape = y + (1-y)*a**6
    dark = (1-matter*(1+RATIO)) / np.sqrt(shape)
    total = dust + radiation + dark
    enthalpy = dark*(1-y)*a**6/shape
    return dust/total, -(1.5*(dust+enthalpy) + 2*radiation)/total


def exponential_terms(slope, potential, initial, tolerance):
    speed, _, _ = starting_state(initial, slope, potential)
    sol = background_solution(slope, potential, initial, tolerance, speed)

    def terms(a):
        p, log_v, _ = sol.sol(np.log(a))
        dust = a**-3
        radiation = dust * RATIO / a
        total = dust + radiation + p*p + np.exp(log_v)
        return dust/total, -(1.5*dust + 2*radiation + 3*p*p)/total

    return terms


def bin_growth(terms, start, tolerance, equality=RATIO):
    def rhs(x, state):
        matter, log_h_rate = terms(np.exp(x))
        density, velocity = state
        return velocity, 1.5*matter*density - (2+log_h_rate)*velocity

    sol = solve_ivp(rhs, (np.log(start), 0.), (start+2*equality/3, start),
                    dense_output=True, method="DOP853", rtol=tolerance, atol=tolerance*1e-3)
    if not sol.success:
        raise RuntimeError(sol.message)
    return sol.sol(-np.log1p(Z))[1]/sol.y[0, -1]


def vacuum_control(start, potential):
    # Independent conservative equation in scale factor, with matter density
    # today set to one: J=a³H dD/da and dJ/da=3D/(2a²H).
    def hubble(a):
        return np.sqrt(a**-3 + RATIO*a**-4 + potential)

    def rhs(a, state):
        density, momentum = state
        return momentum/(a**3*hubble(a)), 1.5*density/(a*a*hubble(a))

    sol = solve_ivp(rhs, (start, 1.), (start+2*RATIO/3, start**3*hubble(start)),
                    dense_output=True, method="RK45", rtol=1e-11, atol=1e-14)
    if not sol.success:
        raise RuntimeError(sol.message)
    a = 1/(1+Z)
    return sol.sol(a)[1]/(a*a*hubble(a)*sol.y[0, -1])


def compare(path):
    covariance = growth_covariance(path)
    lower = np.linalg.cholesky(covariance)
    print("marginal covariance eigenvalues", np.linalg.eigvalsh(covariance))
    for calibration, matter, y, slope, potential in (
        ("shared", .306831, .807490, .75, 2.618530),
        ("split", .300558, .927120, .50, 2.485924),
    ):
        pairs = []
        for start, initial, tol in ((.01, 1e-5, 2e-9), (.005, 1e-6, 1e-11)):
            matter_only = bin_growth(lambda a: (1., -1.5), start, tol, equality=0.)
            np.testing.assert_allclose(matter_only, 1/(1+Z), rtol=1e-7)
            vacuum = bin_growth(exponential_terms(0., potential, initial, tol), start, tol)
            np.testing.assert_allclose(vacuum, vacuum_control(start, potential), rtol=1e-7)
            restricted = bin_growth(lambda a: restricted_terms(a, matter, y), start, tol)
            exponential = bin_growth(exponential_terms(slope, potential, initial, tol), start, tol)
            pairs.append(np.array([restricted, exponential]))
        np.testing.assert_allclose(*pairs, rtol=.001, atol=0.)
        print(calibration, "max fractional refinement", np.max(np.abs(pairs[0]/pairs[1]-1)))
        print("bin shapes", pairs[1])
        # Cholesky whitening makes amplitude profiling a Euclidean projection.
        k, e = np.linalg.solve(lower, pairs[1].T).T
        for name, truth, other in (("restricted", k, e), ("exponential", e, k)):
            ratio = max(0., (truth @ other)/(other @ other))
            coefficient = np.linalg.norm(truth - ratio*other)
            norm = .8*coefficient
            print(calibration, name, "coefficient", coefficient, "norm", norm,
                  "amplitude", .8*ratio, "fixed norm", .8*np.linalg.norm(truth-other),
                  "error reduction for three", 3/norm)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    compare(parser.parse_args().archive)
