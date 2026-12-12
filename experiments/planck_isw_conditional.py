"""Planck PR4 temperature-lensing residuals conditional on the released TT block."""

import argparse
import hashlib
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory

from camb import bbn
import numpy as np
from planckpr4lensing import ISWLensingTT
from scipy.linalg import cholesky, solve_triangular
from scipy.stats import chi2

from experiments.primary_joint import spectrum_inputs
from experiments.primary_transfer import REFINED
from experiments.primordial_growth import run_class


def read_cls(path, requested):
    # CLASS CAMB-format files can have different columns for lensed and unlensed outputs.
    with path.open() as stream:
        for line in stream:
            if line.startswith("#") and "1:l " in line:
                fields = re.findall(r"\d+:([^\s]+)", line)
                break
        else:
            raise ValueError(f"Missing named CLASS columns in {path.name}")
    table = np.loadtxt(path, usecols=[fields.index(name) for name in ["l", *requested]]).T
    ell = table[0]
    assert np.array_equal(ell, np.arange(2, ell[-1] + 1)) and ell[-1] >= 2500
    weight = ell * (ell + 1) / (2 * np.pi)
    return {name: np.r_[0., 0., values / (weight * (ell * (ell + 1))**{"dd": 1., "dT": .5}.get(name, 0.))]
            for name, values in zip(requested, table[1:])}


def spectra(binary, model, coordinates, refined, *, potential=False):
    parameters = list(coordinates[:-1])
    if model == "induced":
        parameters.append(2)
    helium = bbn.get_predictor("PArthENoPE_880.2_standard.dat")
    inputs = spectrum_inputs("lapse" if model == "induced" else model, parameters, helium)
    if refined:
        inputs.update(REFINED)
    with TemporaryDirectory(prefix="te-isw-") as tmp:
        root = Path(tmp)
        run_class(binary, root, dict(inputs, root=root / "sky_"))
        cmb = read_cls(next(root.glob("*cl_lensed.dat")), ("TT", "EE", "TE"))
        cross = read_cls(next(root.glob("*cl.dat")), ("dT", "dd") if potential else ("dT",))
    return {**{name.lower(): values for name, values in cmb.items()}, "pt": cross["dT"],
            **({"pp": cross["dd"]} if potential else {})}


def conditional(like, cls, gain):
    # The released logp applies the gain to the three primary spectra only.
    calibrated = {s: values if s == "pt" else values / gain**2 for s, values in cls.items()}
    nt, nx = like.Ntt, like.Npt
    assert (nt, nx) == (83, 7)
    n = nt + nx
    rt = like.meas[:nt] - like._bpredtt(calibrated)
    rx = like.meas[nt:n] - like._bpredpt(calibrated)
    c = like.cov[:n, :n]
    regression = np.linalg.solve(c[:nt, :nt], c[:nt, nt:]).T
    residual = rx - regression @ rt
    covariance = c[nt:, nt:] - regression @ c[:nt, nt:]
    chol = cholesky(covariance, lower=True)
    whitened = solve_triangular(chol, residual, lower=True)
    score = whitened @ whitened
    np.testing.assert_allclose(score, like.get_chi2_tt_pt_mtt(calibrated), rtol=0, atol=1e-7)
    print("conditional residual amplitudes", residual, "conditional marginal sigma", np.sqrt(np.diag(covariance)))
    print("ordered whitened residuals", whitened, "chi2", score, "tail", chi2.sf(score, nx), flush=True)
    return whitened, score


def main(binary):
    raw = (Path(__file__).resolve().parents[1] / "data/induced-primary-fits.json").read_bytes()
    assert hashlib.sha256(raw).hexdigest() == "7ae8ed8ad8eb5ea3c0c4bf51be48c2296ab97185c49b539f477a675f0082c7f7"
    fits = json.loads(raw)["sets"]["nominal"]["models"]
    like = ISWLensingTT().mylik
    for model in ("induced", "vacuum"):
        coordinates = fits[model]["params"]
        results = []
        for refined in (False, True):
            print(model, "refined", refined, flush=True)
            cls = spectra(binary, model, coordinates, refined)
            results.append(conditional(like, cls, coordinates[-1]))
        norm = np.linalg.norm(results[0][0] - results[1][0])
        change = abs(results[0][1] - results[1][1])
        print("precision norm and chi2 change", norm, change, "pass", norm < 0.05 and change < 0.2, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("class_binary", type=Path)
    main(parser.parse_args().class_binary.resolve())
