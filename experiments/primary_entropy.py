"""Bound unlensed angular spectra from bounded scalar entropy on a pre-decoupling slice."""
import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

from experiments.primordial_growth import class_inputs, run_class


def angular_power(binary, offsets, response_only, fine, cosmology=None, ell_max=2508,
                  k_min_tau0=0.1):
    with TemporaryDirectory(prefix="te-angular-response-") as tmp:
        inputs = dict(cosmology) if cosmology is not None else class_inputs("lapse")
        # Keep the log-grid increment at one for every integer ell through 2508.
        # Sparse cubic interpolation can overshoot for near-zero response auto powers.
        inputs.update(output="tCl,pCl,lCl", l_max_scalars=ell_max, lensing="no", l_logstep=1.0001,
                      k_min_tau0=k_min_tau0, tau_reio=inputs.get("tau_reio", .0543), root=Path(tmp)/"angular", gauge="synchronous",
                      start_small_k_at_tau_c_over_tau_h=.00005, lapse_match_a=.0001,
                      lapse_match_I=offsets[0], lapse_match_J=offsets[1],
                      lapse_response_only=int(response_only), tol_perturbations_integration=1e-6)
        if fine:
            inputs.update(tol_perturbations_integration=2e-7, k_step_sub=.025,
                          q_linstep=.3)
        run_class(binary, tmp, inputs)
        output, = Path(tmp).glob("angular*cl.dat")
        ell, tt, ee, phi = np.loadtxt(output, usecols=(0,1,2,5), unpack=True)
        if not np.array_equal(ell, np.arange(2, ell_max + 1)):
            raise ValueError("Angular multipole range mismatch")
        power = np.stack([tt, ee, phi])
        if not np.all(np.isfinite(power) & (power >= 0)):
            raise ValueError("Invalid auto power")
        return power


def check(binary, fine):
    baseline = angular_power(binary, (0,0), False, fine)
    if np.any(baseline <= 0):
        raise ValueError("Nonpositive ordinary angular power")
    null = angular_power(binary, (0,0), True, fine)
    print("fine", fine, "null power relative to ordinary", (null/baseline).max(axis=1), flush=True)
    if np.any(null != 0):
        raise ValueError("Nonzero null response before or after the matching surface")
    envelope = np.zeros_like(baseline)
    for i,j in ((1,0),(0,1)):
        powers = []
        for scale in (1.,100.):
            powers.append(angular_power(binary,(i*scale,j*scale),True,fine)/scale**2)
        amps = np.sqrt(np.array(powers)/baseline)
        print("amplitude", i, j, "largest rescaling difference",
              np.abs(amps[0]-amps[1]).max(axis=1), flush=True)
        envelope += amps.max(axis=0)
    auto = 2*envelope+envelope**2
    t,e = envelope[:2]
    bounds = np.vstack((auto, t+e+t*e))
    print("TT EE phi normalized-TE bounds", bounds.max(axis=1),
          "ell", 2+bounds.argmax(axis=1), flush=True)
    if not np.all(np.isfinite(bounds) & (bounds < 1e-4)):
        raise ValueError("Matching bound reached registered threshold")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("class_binary", type=Path)
    args = parser.parse_args()
    for refined in (False, True):
        check(args.class_binary.resolve(), refined)
