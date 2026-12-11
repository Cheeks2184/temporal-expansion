"""Blinded nested ACT cross-band cuts with refitted linear nuisance directions."""
import argparse
import csv
from itertools import product
from pathlib import Path

import numpy as np
from scipy.linalg import solve_triangular

from experiments.unwise_joint_source_allowance import MANIFEST, check_files, covariance
from experiments.unwise_nonlinear_nuisance_shape import nuisance, profile


def read(name):
    with MANIFEST.with_name(name).open() as stream:
        return list(csv.DictReader(stream))


def calculate(root, asymmetric=False):
    check_files(root, MANIFEST.with_name("unwise-joint-source-inputs.json"))
    raw = covariance(root)*384/399
    bands = read("unwise-nonlinear-bands.csv")
    box = read("unwise-joint-source-allowance.csv")
    previous = read("unwise-nonlinear-scores.csv")
    limits, center = nuisance()
    vertices = np.array(list(product(*limits.T)))
    columns = np.repeat(np.eye(2), 7, axis=0)
    def design(rows, key):
        coordinates = [(r["sample"], int(r["ell_lo"]), r["component"]) for r in rows]
        expected = list(product(("blue", "green"), range(52, 402, 50), ("density", "magnification")))
        if coordinates != expected:
            raise ValueError("Unexpected release ordering")
        values = np.array([float(r[key]) for r in rows]).reshape(14, 2)
        return (columns[:,:,None]*values[:,None,:]).reshape(14, 4)
    full = {model:design([r for r in bands if r["model"]==model], "total")
            for model in ("linear", "takahashi", "mead2020")}
    envelope = .1*design(box, "abs_off")@np.max(abs(limits), axis=0)
    counts = range(1, 8)
    pairs = product(counts, repeat=2) if asymmetric else zip(counts, counts)
    diagonal = {(int(r["n"]), r["model"]):r for r in read("unwise-linear-cuts.csv")} if asymmetric else {}
    for n, m in pairs:
        indices = np.r_[0:n, 7:7+m]
        cholesky = np.linalg.cholesky(raw[np.ix_(indices, indices)]*399/(398-n-m))
        def whiten(array):
            return solve_triangular(cholesky, array, lower=True)
        reference = whiten(full["linear"][indices])
        rank = np.linalg.matrix_rank(reference)
        corners = np.array(list(product((-1., 1.), repeat=n+m)))*envelope[indices]
        bound = np.linalg.norm(whiten(corners.T), axis=0).max()
        for model in ("takahashi", "mead2020"):
            target = whiten(full[model][indices])
            # A singleton maps its two nuisance parameters onto one interval.
            # Keep that coordinate in band units until whitening the full design.
            fit, bounds = [], []
            for sample, count in enumerate((n, m)):
                if count == 1:
                    index = n if sample else 0
                    images = vertices @ full["linear"][indices[index]]
                    fit.append(whiten(np.eye(n+m))[:, index])
                    bounds.append((images.min(), images.max()))
                else:
                    for col in (2*sample, 2*sample+1):
                        fit.append(reference[:, col])
                        bounds.append(limits[:, col])
            matrix = reference if min(n,m) > 1 else np.asfortranarray(np.column_stack(fit))
            distances = [profile(matrix, target@v, np.array(bounds).T)[0]
                         for v in [center, *vertices]]
            if n == m == 7:
                old = [float(r["residual"]) for r in previous if r["target"]==model
                       and r["reference"]=="linear"]
                np.testing.assert_allclose(distances, old, atol=1e-7, rtol=0)
            prefix = dict(blue=n, green=m) if asymmetric else dict(n=n, ell_max=51+50*n)
            row = dict(**prefix, model=model, rank=rank, orthogonal=n+m-rank,
                       central=distances[0], worst=max(distances[1:]),
                       case=np.argmax(distances[1:])+1, off_grid=bound)
            if asymmetric and n == m:
                for key in ("orthogonal", "central", "worst", "off_grid"):
                    np.testing.assert_allclose(row[key], float(diagonal[n,model][key]), atol=1e-7, rtol=0)
            yield row


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("joint_aux", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--asymmetric", action="store_true")
    args = parser.parse_args()
    rows = list(calculate(args.joint_aux, args.asymmetric))
    with args.output.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
