"""D40 fixed-cosmology supernova transfer. Use the reviewed, committed event mask."""

import argparse
import json
import re
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
from camb import bbn
from scipy.interpolate import CubicSpline
from scipy.linalg import cholesky, solve_triangular

from experiments.pantheon_membership import COVARIANCE, HOYT, PANTHEON, digest, line_digest, projection
from experiments.primary_joint import spectrum_inputs
from experiments.primordial_growth import run_class


DATA = Path(__file__).resolve().parents[1] / "data"
MODELS = ("vacuum", "lapse", "cpl")


def background_at(binary, model, point, helium, redshifts, refined, column):
    # Distances and differential ages use the same training neutrino prescription
    # and physical h; skip computation of perturbations and angular spectra.
    inputs = spectrum_inputs(model, point, helium, linear=True)
    inputs.update(output="", lensing="no")
    if refined:
        inputs.update(background_Nloga=80000, tol_background_integration=1e-12)
    with TemporaryDirectory(prefix="d40-background-") as scratch:
        directory = Path(scratch)
        inputs.update({"root": directory / "target_", "write background": "yes"})
        run_class(binary, directory, inputs)
        path, = directory.glob("*background.dat")
        with path.open() as stream:
            header = next(line for line in stream if re.match(r"#\s+1:z", line))
            names = [s.strip() for s in re.split(r"\s+\d+:", header)[1:]]
            z, values = np.loadtxt(stream, usecols=[names.index("z"), names.index(column)]).T[:, ::-1]
    late = z < max(redshifts) + 0.1
    result = CubicSpline(z[late], values[late], extrapolate=False)(redshifts)
    if not np.all(np.isfinite(result) & (result > 0)):
        raise ValueError(f"Missing positive CLASS {column} for a retained redshift")
    return result


def distances(binary, model, point, helium, zhd, refined):
    return background_at(binary, model, point, helium, zhd, refined, "comov. dist.")


def profile(chol, constant, residual):
    white = solve_triangular(chol, residual, lower=True)
    intercept = (white @ constant) / (constant @ constant)
    centered = white - intercept * constant
    return float(intercept), float(centered @ centered)


def score(binary, root, membership, *, restricted=False):
    mask = json.loads(membership.read_text())
    fits = DATA / ("induced-primary-fits.json" if restricted else "primary-fits.json")
    training = json.loads(fits.read_text())
    if restricted:
        if digest(fits) != "7ae8ed8ad8eb5ea3c0c4bf51be48c2296ab97185c49b539f477a675f0082c7f7":
            raise ValueError("Restricted endpoints differ from the frozen transfer registration")
        endpoints = training["sets"]["refined"]["models"]
        # The original Boltzmann interface takes both shape parameters explicitly.
        points = {"vacuum": ("vacuum", endpoints["vacuum"]["params"][:-1]),
                  "induced": ("lapse", [*endpoints["induced"]["params"][:-1], 2.0])}
        comparisons = [("vacuum", "induced")]
        candidate = "induced"
        binary_hash = training["binary_sha256"]
    else:
        endpoints = training["sets"]["nominal"]["models"]
        points = {m: (m, endpoints[m]["params"][:-1]) for m in MODELS}
        comparisons = [("vacuum", "lapse"), ("vacuum", "cpl"), ("lapse", "cpl")]
        candidate = "lapse"
        binary_hash = training["nominal_binary_sha256"]
    if digest(binary) != binary_hash:
        raise ValueError("CLASS binary differs from the archived PR3 fit")
    for name in (COVARIANCE, PANTHEON, HOYT):
        if digest(root / name) != mask["source_files"][name]["sha256"]:
            raise ValueError(f"Input differs from membership audit: {name}")
    keep = np.array(mask["retain_rows"], dtype=int)
    if (line_digest(keep) != mask["retained_row_indices_sha256"]
            or np.any(np.diff(keep) <= 0) or len(keep) < 2):
        raise ValueError("Ordered membership checksum or length mismatch")

    # Take the covariance marginal before inversion; keep every surviving
    # repeated light curve and roundoff-symmetrize the two published triangles.
    with (root / COVARIANCE).open() as stream:
        n = int(stream.readline())
        matrix = np.fromiter(map(float, stream), dtype=float).reshape(n, n)
    if n != mask["summary"]["target_rows"] or keep[0] < 0 or keep[-1] >= n:
        raise ValueError("Covariance and event mask dimensions differ")
    marginal = matrix[np.ix_(keep, keep)]
    del matrix
    if np.max(np.abs(marginal - marginal.T)) >= 1e-7:
        raise ValueError("Covariance asymmetry exceeds the audited roundoff scale")
    chol = cholesky((marginal + marginal.T) * 0.5, lower=True)
    constant = solve_triangular(chol, np.ones(len(keep)), lower=True)
    magnitudes = {}
    redshifts = []
    for version, name in (("corrected", HOYT), ("original", PANTHEON)):
        rows = list(projection(root / name, "zHD zHEL m_b_corr"))
        if len(rows) != n:
            raise ValueError("Magnitude table and covariance dimensions differ")
        zhd, zhel, magnitudes[version] = np.array([
            [float(rows[i][column]) for i in keep] for column in ("zHD", "zHEL", "m_b_corr")
        ])
        redshifts.append((zhd, zhel))
    if not np.array_equal(*redshifts):
        raise ValueError("Corrected and original redshifts differ")
    nu = len(keep) - 1
    helium = bbn.get_predictor("PArthENoPE_880.2_standard.dat")
    results = {}
    for precision in ("nominal", "refined"):
        prediction = {}
        for model, (solver_model, point) in points.items():
            dm = distances(binary, solver_model, point, helium, zhd, precision == "refined")
            prediction[model] = 25 + 5 * np.log10((1 + zhel) * dm)
        _, separation_sq = profile(chol, constant, prediction[candidate] - prediction["vacuum"])
        comparison = {f"projected_{candidate}_vacuum_norm": separation_sq ** 0.5}
        for version, measured in magnitudes.items():
            scores = {}
            for model in points:
                offset, q = profile(chol, constant, measured - prediction[model])
                scores[model] = dict(intercept=offset, Q=q, scatter=(q - nu) / (2 * nu) ** 0.5)
            gains = {f"{a}_minus_{b}": scores[a]["Q"] - scores[b]["Q"]
                     for a, b in comparisons}
            comparison[version] = dict(models=scores, gains=gains)
        results[precision] = comparison
    return dict(membership_sha256=digest(membership), training_sha256=digest(fits),
                class_sha256=digest(binary), N=len(keep), dof=nu, results=results)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("input_directory", type=Path)
    parser.add_argument("--restricted", action="store_true", help="score the registered fixed κ=2 endpoints")
    args = parser.parse_args()
    print(json.dumps(score(args.binary.resolve(), args.input_directory, DATA / "pantheon-membership.json",
                           restricted=args.restricted),
                     indent=2, allow_nan=False))
