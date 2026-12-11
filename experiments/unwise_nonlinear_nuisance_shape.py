"""Blinded nonlinear template distances with shared bias and count-slope freedom."""
import argparse
import csv
from itertools import product
from pathlib import Path

import numpy as np
from scipy.linalg import solve_triangular
from scipy.optimize import lsq_linear

from experiments.unwise_joint_source_allowance import (
    MANIFEST, PRIORS, SAMPLES, check_files, components, covariance,
)


def nuisance():
    # The projection columns multiply b and 5s-2, respectively.
    bounds, center = [], []
    for name, b in zip(SAMPLES, (1.6, 2.3)):
        bias, slope, sigma = PRIORS[name]
        bounds.extend([bias, 5*(slope+1.96*sigma*np.array([-1, 1]))-2])
        center.extend([b, 5*slope-2])
    return np.array(bounds).T, np.array(center)


def profile(matrix, target, limits):
    solution = lsq_linear(matrix, target, bounds=limits, method="bvls", tol=1e-13, max_iter=200)
    if not solution.success:
        raise ArithmeticError(solution.message)
    # Enumerate every face of the four-dimensional box independently.
    best = np.inf
    for face in product((-1, 0, 1), repeat=matrix.shape[1]):
        face = np.array(face)
        free = face == 0
        trial = np.where(face == -1, limits[0], limits[1])
        trial[free] = 0
        trial[free] = np.linalg.lstsq(matrix[:, free], target-matrix@trial, rcond=None)[0]
        if np.all((trial >= limits[0]) & (trial <= limits[1])):
            best = min(best, np.linalg.norm(matrix@trial-target))
    if not abs(best-np.linalg.norm(solution.fun)) < 1e-7:
        raise ArithmeticError("Face check failed")
    return best, solution.x


def run(root, cov, nz, density):
    limits, center = nuisance()
    bands, scores = [], []
    designs = {}
    for model in ("linear", "takahashi", "mead2020"):
        rows = components(root, nz, density, None if model == "linear" else model)
        for row in rows:
            bands.append(dict(model=model, sample=row["sample"], ell_lo=row["ell_lo"],
                              component=row["component"], total=row["total"],
                              outside=row["signed_off"], inside=row["total"]-row["signed_off"]))
        for region in ("total", "outside", "inside"):
            block = np.array([r[region] for r in bands[-28:]]).reshape(14, 2)
            matrix = np.zeros((14, 4))
            matrix[:7, :2], matrix[7:, 2:] = block[:7], block[7:]
            designs[model, region] = solve_triangular(np.linalg.cholesky(cov), matrix, lower=True)
    for model, ref in (("takahashi", "linear"), ("mead2020", "linear"),
                       ("takahashi", "mead2020"), ("mead2020", "takahashi")):
        target, reference = designs[model, "total"], designs[ref, "total"]
        trials = [center]
        if ref == "linear":
            trials.extend(np.array(x) for x in product(*limits.T))
        for i, x in enumerate(trials):
            norm, fit = profile(reference, target@x, limits)
            row = dict(target=model, reference=ref, case=i, residual=norm)
            for region in ("total", "inside", "outside"):
                row[region] = np.linalg.norm((designs[model, region]-designs[ref, region])@x)
            for label, values in (("input", x), ("fit", fit)):
                for key, value in zip(("b_blue", "s_blue", "b_green", "s_green"), values):
                    row[label+"_"+key] = (value+2)/5 if key.startswith("s_") else value
            scores.append(row)
    return bands, scores


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kernels", type=Path)
    parser.add_argument("joint_aux", type=Path)
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    check_files(args.joint_aux, MANIFEST.with_name("unwise-joint-source-inputs.json"))
    cov = covariance(args.joint_aux)
    _, coarse = run(args.kernels, cov, 65, 50)
    bands, scores = run(args.kernels, cov, 97, 75)
    drift = max(abs(a[key]-b[key]) for a, b in zip(coarse, scores, strict=True)
                for key in ("total", "inside", "outside", "residual"))
    print("Maximum norm drift", drift)
    if not drift < .01:
        raise ArithmeticError("Projection refinement failed")
    for kind, rows in (("bands", bands), ("scores", scores)):
        with (args.directory/f"unwise-nonlinear-{kind}.csv").open("w", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
