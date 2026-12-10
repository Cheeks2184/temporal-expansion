"""Registered single-wavelength transfer for three finite radiation compensations."""

import argparse
from pathlib import Path

import numpy as np

from experiments.lepton_event_transfer import solve


K = 1e-5  # inverse Mpc
LAUNCH = (0.0000125, 0.000025, 0.00005)
PREPARATIONS = {"none": 1, "photon": 2, "massless": 3, "half": 4}


def initial_density(output):
    # CLASS also initializes its internal k grid. Select the requested mode.
    rows = [line.split()[1:] for line in output.splitlines() if line.startswith("spectral_launch ")]
    target, = [row for row in rows if abs(float(row[0]) / K - 1.) < 1e-10]
    _, a, density_over_photon, relative_residual = map(float, target)
    if not (a > 0 and density_over_photon > 0 and abs(relative_residual) < 1e-12):
        raise ArithmeticError(f"Initial density control failed: {target}")
    print("  launch a, massive density / photon background, fractional residual",
          a, density_over_photon, relative_residual)
    return density_over_photon


def transfer(binary, model, name, launch, bare=None):
    options = {"lepton_spectral_ic": PREPARATIONS[name],
               "start_small_k_at_tau_c_over_tau_h": launch}
    amplitude = []
    if bare is not None:
        options["lepton_spectral_ic"] += 3
    data, reference = solve(binary, model, 0.06, True, options, modes=(K,),
                            inspect_launch=(lambda out: amplitude.append(initial_density(out))) if bare is not None else None)
    if bare is not None:
        data = bare[None, :, :] + amplitude[0]*data
    error = np.max(abs(data[0, 0] / reference - 1))
    print(model, name, launch, "D, zeta_gamma, Weyl at three events", data[0].tolist(),
          "long-wave density relative error", error, flush=True)
    return data[0], error


def run(binary):
    for model in ("lapse", "vacuum"):
        shifts = {}
        nominal = {}
        density_errors = []
        bases = {}
        for name in ("none", "photon", "massless"):
            readings = []
            for launch in LAUNCH:
                values, error = transfer(binary, model, name, launch, bases.get(launch))
                if name == "none":
                    bases[launch] = values
                readings.append(values)
                density_errors.append(error)
            nominal[name] = readings[1]
            shifts[name] = np.max(abs(np.asarray(readings)[[0, 2]] - readings[1]), axis=(0, 2))
            print(model, name, "maximum bracket shifts D, zeta_gamma, Weyl", shifts[name])
        half, error = transfer(binary, model, "half", LAUNCH[1], bases[LAUNCH[1]])
        density_errors.append(error)
        midpoint = np.max(abs(half - (nominal["photon"] + nominal["massless"])/2), axis=1)
        factors = [shifts[name][2] / shifts["none"][2] for name in ("photon", "massless")]
        print(model, "compensated / original Weyl shift", factors, "midpoint residual", midpoint,
              "max D error", max(density_errors), flush=True)
        passed = max(factors) <= 0.1 and max(midpoint) < 1e-7 and max(density_errors) < 0.02
        print(model, "registered compensated-launch decision", "PASS" if passed else "FAIL")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("class_binary", type=Path)
    run(parser.parse_args().class_binary.resolve())
