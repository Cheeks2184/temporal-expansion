"""Blinded lensing shape after removal of both linear response columns."""
import argparse
import csv
from itertools import product
from pathlib import Path

import numpy as np
from scipy.linalg import null_space

from experiments.unwise_linear_cuts import MANIFEST, check_files, covariance, nuisance, read


def calculate(root):
    check_files(root, MANIFEST.with_name("unwise-joint-source-inputs.json"))
    raw = covariance(root)*384/399
    limits, _ = nuisance()
    bands = read("unwise-nonlinear-bands.csv")
    box = read("unwise-joint-source-allowance.csv")
    for index, sample in enumerate(("blue", "green")):
        def columns(rows, key):
            subset = [r for r in rows if r["sample"] == sample]
            if [(int(r["ell_lo"]),r["component"]) for r in subset] != list(
                    product(range(52,402,50), ("density","magnification"))):
                raise ValueError("Band ordering changed")
            return np.array([float(r[key]) for r in subset]).reshape(7,2)
        designs = {model:columns([r for r in bands if r["model"] == model], "total")
                   for model in ("linear","takahashi","mead2020")}
        bounds = limits[:, 2*index:2*index+2]
        vertices = np.array(list(product(*bounds.T))).T
        envelope = .1*columns(box, "abs_off") @ np.max(abs(bounds), axis=0)
        for n in range(3,8):
            idx = slice(7*index, 7*index+n)
            cov = raw[idx,idx]*399/(398-n)
            linear = designs["linear"][:n]
            white = np.linalg.inv(np.linalg.cholesky(cov))
            # Orthonormal contrasts in whitened coordinates have unit covariance.
            contrast = null_space((white@linear).T).T@white
            if contrast.shape != (n-2,n):
                raise ArithmeticError("Linear response is rank deficient")
            np.testing.assert_allclose(contrast@cov@contrast.T, np.eye(n-2), atol=1e-12)
            # Direct marginal covariance in a separate, unwhitened null basis.
            q = np.linalg.qr(linear, mode="complete")[0][:,2:]
            precision = np.linalg.inv(q.T@cov@q)
            def maximum(vectors):
                u = q.T@vectors
                direct = np.sqrt(np.sum(u*(precision@u), axis=0))
                norms = np.linalg.norm(contrast@vectors, axis=0)
                np.testing.assert_allclose(norms, direct, atol=1e-8, rtol=0)
                return max(norms)
            leak, tak, hm = [maximum(designs[key][:n]@vertices) for key in
                             ("linear","takahashi","mead2020")]
            if leak >= 1e-10:
                raise ArithmeticError("Nonzero nuisance leakage")
            off = maximum(envelope[:n,None]*np.array(list(product((-1.,1.), repeat=n))).T)
            yield dict(sample=sample, n=n, dimension=n-2, leakage=leak,
                       takahashi=tak, mead2020=hm, off_grid=off, bound=max(tak,hm)+off)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("joint_aux", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    rows = list(calculate(args.joint_aux))
    with args.output.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
