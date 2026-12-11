"""Full covariance distance for matched known Green coefficients."""
import argparse
import csv
from itertools import product
from pathlib import Path

import numpy as np
from scipy.linalg import solve_triangular

from experiments.unwise_linear_cuts import MANIFEST, check_files, covariance, nuisance, read


def calculate(aux):
    check_files(aux, MANIFEST.with_name("unwise-joint-source-inputs.json"))
    raw = covariance(aux)[7:,7:]*384/399
    limits, center = nuisance()
    targets = np.array([center[2:], *product(*limits[:,2:].T)]).T
    rows = read("unwise-shape-leverage.csv")
    for n in (3,4):
        cov = raw[:n,:n]*399/(398-n)
        for fine in (0,1):
            def design(model):
                row, = [r for r in rows if (r["reference"],int(r["n"]),int(r["fine"]))==(model,n,fine)]
                return np.array([[float(row[f"band{i+1}_{key}"]) for key in
                                  ("density","magnification")] for i in range(n)])
            signal = (design("lapse")-design("vacuum"))@targets
            norms = np.linalg.norm(solve_triangular(np.linalg.cholesky(cov),signal,lower=True),axis=0)
            direct = np.sqrt(np.sum(signal*(np.linalg.inv(cov)@signal),axis=0))
            np.testing.assert_allclose(norms,direct,atol=1e-9,rtol=0)
            if fine:
                np.testing.assert_allclose(norms,previous,atol=.01,rtol=0)
            previous = norms
            yield dict(n=n, fine=fine, central=norms[0], maximum=max(norms[1:]),
                       **{f"vertex{i}":value for i,value in enumerate(norms[1:],1)})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("aux",type=Path)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    rows = list(calculate(args.aux))
    with args.output.open("w",newline="") as out:
        writer = csv.DictWriter(out,fieldnames=rows[0],lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
