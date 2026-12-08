"""Test the transfer of a fixed lensed vacuum spectrum between Boltzmann solvers."""
import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

from experiments.primary_planck import PrimaryPlanck, archives, reference_spectra
from experiments.primordial_growth import run_class

GAIN = 1.00044
REFINED = {"accurate_lensing": 1, "delta_l_max": 1000, "l_linstep": 25,
           "l_logstep": 1.025, "k_max_tau0_over_l_max": 3, "k_step_sub": .025,
           "q_linstep": .25, "tol_perturbations_integration": 1e-6}


def vacuum_inputs():
    # Direct CAMB 1.6.6 replay of the Cobaya control at the sampled theta_MC.
    # Match the relativistic density and the measured present neutrino density.
    neff_massive = 3.044 / 3
    return {
        "H0": 67.308427401046, "omega_b": .022383, "omega_cdm": .12011,
        "N_ncdm": 1, "omega_ncdm": .000644866570625114,
        "T_ncdm": (4/11)**(1/3)*neff_massive**.25, "N_ur": 3.044-neff_massive,
        "T_cmb": 2.7255, "tau_reio": .0543, "YHe": .24540053575933432,
        "A_s": np.exp(3.0448)*1e-10, "n_s": .96605, "k_pivot": .05,
        "recombination": "RECFAST", "helium_fullreio_width": .4,
        "output": "tCl,pCl,lCl", "lensing": "yes", "format": "camb",
        "l_max_scalars": 2508, "non linear": "hmcode", "hmcode_version": "2016",
        "feedback_model": "emu_dmonly",
    }


def lensed_spectra(binary, inputs, *, unlensed=False):
    with TemporaryDirectory(prefix="temporal-primary-") as scratch:
        run_class(binary, scratch, dict(inputs, root=Path(scratch)/"sky_"))
        return read_spectra(Path(scratch), unlensed, lmax=inputs.get("l_max_scalars", 2508))


def read_spectra(directory, unlensed=False, *, lmax=2508):
    path, = directory.glob("*cl.dat" if unlensed else "*cl_lensed.dat")
    ell, tt, ee, _, te = np.loadtxt(path, usecols=range(5)).T
    if not np.array_equal(ell[:lmax-1], np.arange(2, lmax+1)):
        raise ValueError("Incomplete CLASS lensed multipole coverage")
    # CAMB format writes microkelvin-squared D_ell. Insert the omitted monopole and dipole.
    return tuple(np.r_[0., 0., spectrum[:lmax-1]] for spectrum in (tt, te, ee))


def diagnostics(like, reference, trial):
    r = like.whiten_bands(like.bandpowers(*reference)/GAIN**2 - like.high_data)
    d = like.whiten_bands((like.bandpowers(*trial)-like.bandpowers(*reference))/GAIN**2)
    diff = like.components(*trial, GAIN)-like.components(*reference, GAIN)
    norm = d @ d
    np.testing.assert_allclose(diff[0], 2*r@d+norm, rtol=0., atol=1e-9)
    return norm, diff


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    like = PrimaryPlanck(archives(args.directory))
    reference = reference_spectra()
    binary = args.binary.resolve()
    inputs = vacuum_inputs()
    default = lensed_spectra(binary, inputs)
    precise = lensed_spectra(binary, dict(inputs, **REFINED))

    def report(name, base, trial):
        norm, delta = diagnostics(like, base, trial)
        print(name, "squared norm", norm, "signed blocks", delta, "passes",
              norm < .1 and np.all(abs(delta) < .15), flush=True)

    report("default", reference, default)
    report("refined", reference, precise)
    # Retrospective controls isolate changes of solver precision and lens modelling.
    boosted = reference_spectra(boosted=True)
    report("boosted CAMB minus published CAMB", reference, boosted)
    report("refined CLASS minus boosted CAMB", boosted, precise)
    linear = {k:v for k,v in dict(inputs, **REFINED).items()
              if k not in ("non linear", "hmcode_version", "feedback_model")}
    report("linear-lensed cross-code", reference_spectra(linear=True),
           lensed_spectra(binary, linear))
    report("unlensed cross-code", reference_spectra(linear=True, unlensed=True),
           lensed_spectra(binary, linear, unlensed=True))


if __name__ == "__main__":
    main()
