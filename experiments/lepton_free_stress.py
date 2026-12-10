"""Gravitating collisionless initial distribution at the registered photon events."""

import argparse
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
from scipy.integrate import cumulative_trapezoid, quad
from scipy.interpolate import PchipInterpolator
from scipy.special import roots_legendre, spherical_jn

from experiments.lepton_event_transfer import EVENTS, solve
from experiments.lepton_streaming_integral import K, T_MATCH
from experiments.primordial_growth import run_class
from experiments.restricted_primary_entropy import nominal_inputs


def expansion(binary, params):
    with TemporaryDirectory(prefix="te-free-background-") as directory:
        run_class(binary, directory, {**params, "root": Path(directory)/"bg_",
                                      "write background": "yes"})
        path, = Path(directory).glob("*background.dat")
        with path.open() as stream:
            titles = next(line for line in stream if "1:z" in line)
        assert "4:H [1/Mpc]" in titles
        z, hubble = np.loadtxt(path, usecols=(0, 3), unpack=True)
    return PchipInterpolator(-np.log1p(z), np.log(hubble), extrapolate=False)


def background_check(binary, params, launch, tabulated):
    # Changing CLASS momentum quadrature can also perturb its background.
    # v=q/epsilon <= 1 bounds the resulting absolute change of every stream phase.
    grid = np.linspace(np.log(launch), 0., 8193)
    inv_h = np.exp(-grid-tabulated(grid))
    for bins in (40, 80):
        native = expansion(binary, {**params, "ncdm_quadrature_strategy": 1,
                                    "ncdm_N_momentum_bins": bins})
        native_inv_h = np.exp(-grid-native(grid))
        phase_budget = K*np.trapezoid(abs(inv_h-native_inv_h), grid)
        print("background quadrature", bins, "max fractional H difference",
              max(abs(inv_h/native_inv_h-1)), "phase difference bound on grid", phase_budget)


def stress_table(launch, mass, hubble, fine):
    # Use log a as integration variable; H is physical in inverse Mpc.
    nodes, cutoff, intervals = (256, 50, 8192) if fine else (128, 40, 4096)
    loga = np.linspace(np.log(launch), 0., intervals+1)
    a = np.exp(loga)
    conformal_h = a*np.exp(hubble(loga))
    mu, weights = roots_legendre(nodes)
    q = (1+mu)*cutoff/2
    fd = np.exp(-q)/(1+np.exp(-q))
    weight = weights*cutoff/2 * 2*fd/(2*np.pi)**3
    # Remove the relativistic energy moment on the actual quadrature.
    thermal = weight*q**3*(1-fd)
    match = thermal@(0.5-fd)/(thermal@q)
    assert abs(match-T_MATCH) < 1e-10
    g = weight*(1-fd)*(0.5-fd-match*q)
    assert abs(g@q**3) < 1e-15
    moments = np.zeros((len(a), 4))
    for qi, gi in zip(q, g):
        eps = np.hypot(qi, mass*a)
        phase = K*cumulative_trapezoid(qi/(eps*conformal_h), loga, initial=0)
        j0, j1, j2 = (spherical_jn(order, phase) for order in (0, 1, 2))
        moments[:, 0] += gi*qi**2*eps*j0
        moments[:, 1] += gi*qi**4/(3*eps)*j0
        moments[:, 2] += K*gi*qi**3*j1
        moments[:, 3] += (2/3)*gi*qi**4/eps*j2

    # Direct infinite-momentum launch integrals, with the analytic projection.
    def direct(q, pressure):
        f = np.exp(-q)/(1+np.exp(-q))
        energy = np.hypot(q, mass*launch)
        kernel = q**4/(3*energy) if pressure else q**2*energy
        return 2*f*(1-f)*(0.5-f-T_MATCH*q)*kernel/(2*np.pi)**3

    init = [quad(direct, 0, np.inf, args=(p,), epsabs=1e-16)[0] for p in (False, True)]
    np.testing.assert_allclose(moments[0], [*init, 0, 0], atol=3e-15, rtol=1e-6)
    density, pressure, flux, shear = moments.T
    # In comoving units the Hubble terms reduce to rho-3P and zero.
    rates = (density-3*pressure-flux/conformal_h, K**2*(pressure-shear)/conformal_h)
    balances = []
    for reading, rate in zip((density, flux), rates):
        error = reading-reading[0]-cumulative_trapezoid(rate, loga, initial=0)
        balances.append(np.max(abs(error))/np.max(abs(reading)))
    assert max(balances) < 0.001, balances
    print("free grid", nodes, "projection offset", match-T_MATCH, "conservation", *balances,
          "launch density, pressure", *init, flush=True)
    table = StringIO()
    print(len(a), K, launch, mass, file=table)
    np.savetxt(table, moments, fmt="%.17g")
    return table.getvalue().encode()


def run(binary, model):
    params = nominal_inputs(model)
    hubble = expansion(binary, params)
    mass = params["m_ncdm"]/(params["T_ncdm"]*params["T_cmb"]*(1.3806504e-23/1.602176487e-19))
    launches = []
    def capture(log):
        row, = [s.split() for s in log.splitlines() if s.startswith("line_launch ")
                and abs(float(s.split()[1])/K-1) < 1e-10]
        launches.append(float(row[2]))
        assert abs(float(row[4])-T_MATCH) < 1e-9

    def reading(bins, angular, table=None):
        def check(log):
            capture(log)
            if table is not None:
                assert sum(s.startswith("split_launch ") for s in log.splitlines()) == 1
        values, _ = solve(binary, model, params["m_ncdm"], True,
                          {"lepton_spectral_ic": 8 if table is not None else 1,
                           "get_perturbations_in_current_gauge": "yes",
                           "ncdm_N_momentum_bins": bins, "l_max_ncdm": angular},
                          modes=(K,), inspect_launch=check, free_stress=table)
        return values[0, [0, 2]].T

    native = reading(80, 48)
    background_check(binary, params, launches[0], hubble)
    coarse = stress_table(launches[0], mass, hubble, False)
    fine = stress_table(launches[0], mass, hubble, True)
    grids = [reading(40, 24, coarse), reading(40, 24, fine), reading(80, 48, fine)]
    assert np.ptp(launches)/launches[0] < 1e-8
    for label, values in zip(("coarse", "free-refined", "both-refined", "unsplit"), [*grids, native]):
        for a, (density, weyl) in zip(EVENTS, values):
            print(model, label, a, "D,W", density, weyl)
    for label, previous, current in (("free", grids[0], grids[1]), ("driven", grids[1], grids[2]),
                                     ("unsplit", native, grids[2])):
        delta = abs(current-previous)
        allowance = np.maximum(0.02*abs(current), 1e-8)
        for a, change, limit in zip(EVENTS, delta, allowance):
            print(model, label, a, "abs changes", *change, "allowances", *limit,
                  "pass", *(change < limit), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("class_binary", type=Path)
    args = parser.parse_args()
    for cosmology in ("lapse", "vacuum"):
        run(args.class_binary.resolve(), cosmology)
