"""Massive spectral monopoles reconstructed by angular characteristics."""

import argparse
from pathlib import Path
import re
from tempfile import TemporaryDirectory

import numpy as np
from scipy.integrate import cumulative_trapezoid, trapezoid
from scipy.special import roots_legendre, spherical_jn

from experiments.lepton_event_transfer import EVENTS
from experiments.primordial_growth import run_class
from experiments.restricted_primary_entropy import nominal_inputs


K = 0.02
T_MATCH = 15/(14*np.pi**2)
SETTINGS = ((24, 24), (40, 24), (80, 24), (80, 48))


def trajectory(binary, model, bins, angular):
    params = nominal_inputs(model)
    with TemporaryDirectory(prefix="te-streaming-integral-") as tmp:
        params.update(root=Path(tmp)/"flow_", ic="nid", output="dTk", k_output_values=K,
                      gauge="synchronous", get_perturbations_in_current_gauge="yes",
                      lepton_spectral_ic=1, ncdm_quadrature_strategy=1,
                      ncdm_N_momentum_bins=bins, l_max_ncdm=angular,
                      ncdm_fluid_approximation=3, start_small_k_at_tau_c_over_tau_h=0.000025,
                      tol_perturbations_integration=2e-8)
        params["P_k_max_1/Mpc"] = 0.0001
        log = run_class(binary, tmp, params)
        launch, = [list(map(float, line.split()[1:])) for line in log.splitlines()
                   if line.startswith("line_launch ") and abs(float(line.split()[1])/K-1) < 1e-10]
        path, = Path(tmp).glob("*perturbations_k0_s.dat")
        with path.open() as stream:
            if float(stream.readline().split("=")[1].split()[0]) != K:
                raise ValueError("Output mode differs from registration")
            names = re.findall(r"\d+:([^\s]+)", stream.readline())
        names_used = ("tau", "a", "sync_h_prime", "sync_eta_prime", "delta_g", "delta_ncdm[0]")
        rows = np.loadtxt(path, usecols=[names.index(name) for name in names_used])
    if (not np.all(np.isfinite(rows)) or abs(rows[0, 1]/launch[1]-1) >= 1e-5 or abs(rows[0, 0]/launch[2]-1) >= 1e-5 or
            abs(launch[3]-T_MATCH) > 1e-6 or rows[-1, 1] < EVENTS[-1] or
            np.any(np.diff(rows[:, 0]) < 0) or np.any(np.diff(rows[:, 1]) < 0)):
        raise ValueError(f"Incomplete trajectory or invalid launch: {launch}, {rows[0]}")
    # At approximation changes retain the last source on coincident times.
    rows = rows[np.r_[np.diff(rows[:, 1]) > 0, True]]
    temperature = params["T_ncdm"]*params["T_cmb"]*(1.3806504e-23/1.602176487e-19)
    print(model, bins, angular, "launch a, tau, projection offset", *launch[1:3], launch[3]-T_MATCH)
    return rows.T, params["m_ncdm"]/temperature


def integrals(rows, mass_ratio, fine):
    tau, a, h_prime, eta_prime, photon, native = rows
    loga = np.log(a)
    count, cutoff, intervals = (256, 50, 4096) if fine else (128, 40, 2048)
    nodes, weights = roots_legendre(count)
    q, weights = (nodes+1)*cutoff/2, weights*cutoff/2
    f = np.exp(-q)/(1+np.exp(-q))
    shape = (1-f)*(0.5-f-T_MATCH*q)
    log_derivative = -q*(1-f)
    results = []
    for event in EVENTS:
        grid = np.linspace(loga[0], np.log(event), intervals+1)
        times, hp, ep = [np.interp(grid, loga, series) for series in (tau, h_prime, eta_prime)]
        epsilon = np.hypot(q[:, None], mass_ratio*np.exp(grid))
        # Reverse the time integral so distances at the event are exactly zero.
        distance = -cumulative_trapezoid((q[:, None]/epsilon)[:, ::-1], times[::-1],
                                          axis=1, initial=0)[:, ::-1]
        phase = K*distance
        j0, j2 = spherical_jn(0, phase), spherical_jn(2, phase)
        free = shape*j0[:, 0]
        driven = log_derivative*trapezoid(hp*j0/6 - (hp+6*ep)*j2/3, times, axis=1)
        energy_weight = weights*q**2*epsilon[:, -1]*f
        normalization = sum(energy_weight)
        eos = sum(energy_weight*(q/epsilon[:, -1])**2)/(3*normalization)
        clock = -0.75*(1+eos)*np.interp(grid[-1], loga, photon)
        results.append((energy_weight@free/normalization, energy_weight@driven/normalization,
                        clock, np.interp(grid[-1], loga, native)+clock))
    if not np.all(np.isfinite(results)):
        raise ArithmeticError("Nonfinite line-of-sight integral")
    return np.asarray(results)


def main(binary):
    for model in ("lapse", "vacuum"):
        histories = []
        accurate = True
        for bins, angular in SETTINGS:
            rows, mass_ratio = trajectory(binary, model, bins, angular)
            coarse = integrals(rows, mass_ratio, False)
            fine = integrals(rows, mass_ratio, True)
            predicted = fine[:, :3].sum(axis=1)
            native = fine[:, 3]
            refinement = np.max(abs(predicted-coarse[:, :3].sum(axis=1)))/np.max(abs(predicted))
            accurate &= refinement < 0.002
            histories.append((predicted, native))
            for event, pieces, diff in zip(EVENTS, fine, native-predicted):
                print(model, bins, angular, event, "free driven clock hierarchy D; hierarchy-integral",
                      *pieces, diff)
            print("integral refinement", refinement, flush=True)
        final_int, final = histories[-1]
        scale = max(abs(final))
        errors = [max(abs(final-final_int))/scale, max(abs(final-histories[-2][1]))/scale,
                  max(abs(histories[-2][1]-histories[-3][1]))/scale]
        for first, second in zip(histories, histories[1:]):
            print("change in conditioned integral", second[0]-first[0])
        print(model, "density, angular, momentum checks", errors,
              "decision", "PASS" if accurate and max(errors)<0.02 else "FAIL", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("class_binary", type=Path)
    main(parser.parse_args().class_binary.resolve())
