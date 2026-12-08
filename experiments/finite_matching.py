"""Bound coherent finite-epoch scalar matching changes to a cb rms derivative."""
import argparse
from math import isfinite
from pathlib import Path

from experiments.primordial_growth import measure_spectra, rms


def response(binary, a, i, j, fine, scale=1., pure=True):
    extras = {"start_small_k_at_tau_c_over_tau_h": .00005, "lapse_match_a": a, "lapse_match_I": scale*i, "lapse_match_J": scale*j,
              "lapse_response_only": int(pure), "tol_perturbations_integration": 2e-7 if fine else 1e-6}
    sigmas, step = measure_spectra(binary, "lapse", "synchronous", fine, rms, extras)
    if not all(isfinite(v) and v > 0 for v in sigmas):
        raise ValueError("Nonpositive or nonfinite response norm")
    return [v/abs(scale) for v in sigmas], step


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    args = parser.parse_args()
    binary = args.binary.resolve()
    for a in (.0001,.001):
        for fine in (False,True):
            baseline, step = response(binary,a,0.,0.,fine,pure=False)
            growth = (baseline[1]-baseline[3])/(2*step)
            bound = 0.
            for i,j in ((1.,0.),(0.,1.)):
                basis, _ = response(binary,a,i,j,fine)
                scaled, _ = response(binary,a,i,j,fine,scale=-100.)
                scaling_error = max(abs(x/y-1) for x,y in zip(basis,scaled))
                print(a,fine,i,j,"response rms, scaling spread",basis[2],scaling_error,flush=True)
                assert scaling_error < 1e-4
                # Report the larger of two linearly equivalent normalizations.
                bound += (max(basis[1],scaled[1])+max(basis[3],scaled[3]))/(2*step)
            print(a, fine, "baseline, absolute bound, relative bound:", growth, bound, bound/growth,flush=True)
            assert 0 < bound/growth < .001
