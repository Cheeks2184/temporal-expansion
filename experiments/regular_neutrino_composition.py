"""Regular neutrino-density entropy allowance at two fixed cosmological fits."""

import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

from experiments.primordial_growth import run_class
from experiments.restricted_primary_entropy import nominal_inputs


SPECTRA = ("TT", "EE", "TE", "phi-phi")
BUDGET = 1e-4


def load_spectra(directory, suffix):
    path, = Path(directory).glob("*_" + suffix + ".dat")
    ell, tt, ee, te, phi = np.loadtxt(path, usecols=(0, 1, 2, 3, 5), unpack=True)
    if not np.array_equal(ell, np.arange(2, 129)):
        raise ValueError("Wrong multipole range")
    spectra = np.stack((tt, ee, te, phi))
    if not np.isfinite(spectra).all():
        raise ValueError("Nonfinite angular spectrum")
    return spectra


def coefficients(binary, model, support, launch):
    setup = nominal_inputs(model)
    amplitude = 0.01
    with TemporaryDirectory(prefix="te-regular-nid-") as tmp:
        params = dict(setup, root=Path(tmp) / "regular", output="tCl,pCl,lCl", lensing="no",
                      ic="ad,nid", f_nid=amplitude, c_ad_nid=1, n_nid=setup["n_s"],
                      l_max_scalars=128, l_logstep=1.0001, k_min_tau0=0.01,
                      k_max_tau0_over_l_max=support, start_small_k_at_tau_c_over_tau_h=launch,
                      tol_perturbations_integration=2e-7, k_step_sub=0.025, q_linstep=0.3)
        run_class(binary, tmp, params)
        ad, nid, cross, total = [load_spectra(tmp, suffix) for suffix in
                                 ("cls_ad", "cls_nid", "cls_ad_nid", "cl")]
    if np.any(ad[[0, 1, 3]] <= 0) or np.any(nid[[0, 1, 3]] <= 0):
        raise ArithmeticError("Nonpositive basis auto power")
    denominators = ad.copy()
    denominators[2] = np.sqrt(ad[0] * ad[1])
    residual = np.max(np.abs((total - ad - 2*cross - nid) / denominators))
    if residual >= 1e-6:
        raise ArithmeticError(f"Basis reconstruction failed: {residual:.5g}")
    return cross / (amplitude * denominators), nid / (amplitude**2 * denominators), residual


def run(binary):
    # Relativistic limit of the specified single massive state plus massless species.
    params = nominal_inputs("lapse")
    neutrino_to_photon = 7/8 * ((4/11)**(4/3) * params["N_ur"] + params["T_ncdm"]**4)
    entropy_per_unit = 0.75 * (1 + neutrino_to_photon)
    print(f"Leading |S_gamma,nu| per unit NID coefficient: {entropy_per_unit:.9g}")
    for model in ("lapse", "vacuum"):
        prior = None
        for support, launch in ((1.8, 0.00005), (7.2, 0.00005), (7.2, 0.000025)):
            cross, auto, error = coefficients(binary, model, support, launch)
            thresholds = []
            for case, b in (("free correlation", np.abs(cross)), ("uncorrelated", np.zeros_like(cross))):
                # Positive quadratic root, written without small-number cancellation.
                denom = b + np.sqrt(b*b + BUDGET*np.abs(auto))
                limits = np.divide(BUDGET, denom, out=np.full_like(denom, np.inf), where=denom > 0)
                index, ell_index = np.unravel_index(np.argmin(limits), limits.shape)
                f = limits[index, ell_index]
                trial = 0.01 / entropy_per_unit
                change = np.max(2*trial*b + trial**2*np.abs(auto))
                thresholds.append((f, change <= BUDGET))
                print(f"{model} kmax={support} launch={launch} {case}: f={f:.9g} "
                      f"|S/R|={entropy_per_unit*f:.9g} at {SPECTRA[index]} ell={ell_index+2}, "
                      f"trial max={change:.9g}, reconstruction={error:.3g}", flush=True)
            if prior is not None and any(abs(f/old - 1) >= 0.05 or passed != previous
                                         for (f, passed), (old, previous) in zip(thresholds, prior)):
                raise ArithmeticError("Registered refinement changed threshold or decision")
            prior = thresholds


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    run(parser.parse_args().binary.resolve())
