"""Expected separation of fixed lapse and vacuum skies in the ACT-only lens likelihood."""
import argparse
from hashlib import sha256
from pathlib import Path

import numpy as np

from experiments.lensing_transfer import convergence, TODAY_POWER_RESCALE

FILES = {"binning_matrix_act.txt": "a88fa3dc1ac5289e0580d8d0c1c3e9ee149f06cf62dad328cb5a248fd9985084",
         "covmat_act_cmbmarg.txt": "18ce4a7c542b7e23ecc17d492a8dbf748bf84a3bc30dc337a8999d9f4925c294"}


def load_geometry(folder):
    arrays = []
    for name, digest in FILES.items():
        path = folder/name
        if sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f"Wrong ACT v1.2 member: {name}")
        arrays.append(np.loadtxt(path))
    window = arrays[0][2:-6]
    covariance = arrays[1][2:-6,2:-6]
    multipoles = np.flatnonzero(np.any(window != 0, axis=0))
    assert window.shape == (10,3000) and (multipoles[0],multipoles[-1]) == (40,763)
    np.testing.assert_allclose(window.sum(axis=1),1)
    np.testing.assert_allclose(covariance,covariance.T,atol=1e-30)
    return window[:,multipoles], multipoles, np.linalg.cholesky(covariance)


def scores(binary, geometry, fine, nonlinear):
    window, ell, chol = geometry
    def whiten(model, amplitude=1.):
        power = convergence(binary, model, fine, nonlinear=nonlinear, amplitude=amplitude)
        binned = window @ np.array([power[l] for l in ell])
        return np.linalg.solve(chol,binned)*np.sqrt(780/791)
    vacuum = whiten("vacuum")
    lapse = whiten("lapse")
    # Rescale the primordial spectrum before growth becomes nonlinear.
    equal_rms = whiten("lapse",TODAY_POWER_RESCALE) if nonlinear else lapse*TODAY_POWER_RESCALE
    best = max(0.,lapse@vacuum/(lapse@lapse))
    best_equal = max(0.,equal_rms@vacuum/(equal_rms@equal_rms))
    norm = np.linalg.norm
    return np.array([norm(lapse-vacuum),norm(equal_rms-vacuum),norm(best*lapse-vacuum),
                     norm(best_equal*equal_rms-vacuum)]), (best,best_equal)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("act_directory", type=Path)
    args = parser.parse_args()
    geometry = load_geometry(args.act_directory)
    for nonlinear in (False, True):
        nominal, _ = scores(args.binary.resolve(), geometry, False, nonlinear)
        fine, best = scores(args.binary.resolve(), geometry, True, nonlinear)
        print("HALOFIT" if nonlinear else "linear", "nominal",nominal,"fine",fine,
              "profiled power multiplier",best,flush=True)
        assert np.max(np.abs(fine-nominal)) < .1
