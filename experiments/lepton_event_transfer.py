"""Momentum-resolved spectral isocurvature at fixed photon density, CLASS v3.3.4."""

import argparse
from pathlib import Path
import re
from tempfile import TemporaryDirectory

import numpy as np

from experiments.primordial_growth import run_class
from experiments.restricted_primary_entropy import nominal_inputs


MODES = (0.00001, 0.001, 0.02)  # inverse Mpc
EVENTS = np.array((0.001, 0.01, 0.1))
NAMES = ("D", "zeta_gamma", "Weyl")


def homogeneous(params, mass):
    """Energy on a photon-tagged slice and pressure of the unperturbed pair."""
    q = np.linspace(0., 50., 8193)
    f = np.exp(-q) / (1 + np.exp(-q))
    shape = f * (1 - f) * (1 - 2*f - 2*q*15/(14*np.pi**2))
    # Use the temperature conversion of the pinned CLASS background.h.
    temp = params["T_ncdm"] * params["T_cmb"] * (1.3806504e-23 / 1.602176487e-19)
    eps = np.hypot(q, (EVENTS * mass / temp)[:, None])
    energy = np.sum(q**2 * eps * 2*f, axis=1)
    return (np.sum(q**2 * eps * shape, axis=1) / energy,
            np.sum(q**4 * 2*f / (3*eps), axis=1) / energy)


def solve(binary, model, mass, fine, overrides=None, *, modes=MODES, inspect_launch=None, free_stress=None):
    params = nominal_inputs(model)
    reference, eos = homogeneous(params, mass)
    with TemporaryDirectory(prefix="te-lepton-event-") as tmp:
        params.update(root=Path(tmp) / "shape_", ic="nid", output="dTk",
                      k_output_values=",".join(map(str, modes)), m_ncdm=mass,
                      gauge="synchronous", lepton_spectral_ic=1,
                      ncdm_quadrature_strategy=1, ncdm_N_momentum_bins=40 if fine else 24,
                      l_max_ncdm=24 if fine else 12, ncdm_fluid_approximation=3,
                      start_small_k_at_tau_c_over_tau_h=0.000025 if fine else 0.00005,
                      # A norm relative to a near-zero metric over-resolves cancellation
                      # roundoff in the control. Its acceptance is in absolute units.
                      tol_perturbations_integration=1e-4 if mass < 1e-6 else 2e-8)
        params["P_k_max_1/Mpc"] = 0.0001
        params.update(overrides or {})
        if free_stress is not None:
            (Path(tmp) / "free-stress.dat").write_bytes(free_stress)
        output = run_class(binary, tmp, params)
        if inspect_launch is not None:
            inspect_launch(output)
        rows = []
        for index, k in enumerate(modes):
            path, = Path(tmp).glob(f"*perturbations_k{index}_s.dat")
            with path.open() as stream:
                if float(stream.readline().split("=")[1].split()[0]) != k:
                    raise ValueError("Incorrect mode")
                names = re.findall(r"\d+:([^\s]+)", stream.readline())
            a, photon, nu, phi, psi = np.loadtxt(path, unpack=True, usecols=[
                names.index(s) for s in ("a", "delta_g", "delta_ncdm[0]", "phi", "psi")])
            if a.min() > EVENTS.min() or a.max() < EVENTS.max() or np.any(np.diff(a) < 0):
                raise ValueError("Incomplete or nonmonotone trajectory")
            # Interpolate the densities and potentials to the same background events.
            photon, nu, phi, psi = [np.interp(np.log(EVENTS), np.log(a), v)
                                     for v in (photon, nu, phi, psi)]
            rows.append([nu - 0.75*(1 + eos)*photon, -phi + photon/4, (phi + psi)/2])
    values = np.array(rows)
    if not np.all(np.isfinite(values)):
        raise ArithmeticError("Nonfinite trajectory")
    return values, reference


def run(binary):
    failed = []
    for model in ("lapse", "vacuum"):
        coarse, _ = solve(binary, model, 0.06, False)
        fine, ref = solve(binary, model, 0.06, True)
        control, _ = solve(binary, model, 1e-7, True)
        diff = abs(fine - coarse)
        change = diff.max(axis=(0, 2)) / abs(fine).max(axis=(0, 2))
        long_error = abs(fine[0, 0] / ref - 1)
        for k, row in zip(MODES, fine):
            for name, values in zip(NAMES, row):
                print(model, k, name, *[f"{v:.9g}" for v in values])
        print("D long-wave relative errors", long_error)
        print("relative grid refinement by observable", change)
        print("near-massless maxima", abs(control).max(axis=(0, 2)))
        resolved = (abs(fine[:, 2]) > np.maximum(1e-7, 10*np.maximum(
            diff[:, 2], abs(control[:, 2]))))
        print("Weyl entries resolved", np.sum(resolved), "of", resolved.size, flush=True)
        if np.max(change) >= 0.02 or np.max(long_error) >= 0.02 or not resolved.any():
            failed.append(model)
    if failed:
        print("Registered joint refinement gate FAILED for", ", ".join(failed))


def diagnose(binary):
    # Retrospective one-at-a-time changes about the registered refined rolling run.
    base, _ = solve(binary, "lapse", 0.06, True)
    for label, overrides in (
        ("24 momentum bins", {"ncdm_N_momentum_bins": 24}),
        ("12 angular multipoles", {"l_max_ncdm": 12}),
        ("later launch", {"start_small_k_at_tau_c_over_tau_h": 0.00005}),
        ("earlier launch", {"start_small_k_at_tau_c_over_tau_h": 0.0000125}),
    ):
        varied, _ = solve(binary, "lapse", 0.06, True, overrides)
        diff = varied - base
        for j, name in enumerate(NAMES):
            i, a = np.unravel_index(np.argmax(abs(diff[:, j])), (len(MODES), len(EVENTS)))
            print(label, name, "max signed difference", diff[i, j, a],
                  "at", MODES[i], EVENTS[a], flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("class_binary", type=Path)
    parser.add_argument("--diagnose", action="store_true")
    args = parser.parse_args()
    (diagnose if args.diagnose else run)(args.class_binary.resolve())
