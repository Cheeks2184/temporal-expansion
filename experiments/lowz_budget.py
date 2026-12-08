"""Project the released Dovekie covariance products onto one fixed magnitude contrast."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import cho_factor, cho_solve
from scipy.linalg.lapack import dpocon

from experiments.mixed_bao import DATA
from experiments.mixed_supernova import SupernovaFit, read_precision, verify_inputs


def project(precision, contrast):
    factor, lower = cho_factor(precision, lower=True)
    solved = cho_solve((factor,lower),contrast)
    residual = np.linalg.norm(precision@solved-contrast)/np.linalg.norm(contrast)
    rcond,info = dpocon(factor,np.linalg.norm(precision,1),uplo="L")
    if info or residual > 1e-9 or rcond <= 0:
        raise ArithmeticError("Ill-conditioned magnitude-contrast solve")
    return contrast@solved, residual, 1/rcond


def run(directory, fetch=False):
    verify_inputs(directory, fetch)
    verify_inputs(directory, fetch, "calibration_budget_inputs")
    sn = SupernovaFit(directory)
    t = (sn.z < .1).astype(float)
    centered = t-sn.precision_sum@t/sn.precision_sum.sum()
    response = sn.precision@centered
    information = centered@response
    contrast = response/information
    np.testing.assert_allclose([sum(contrast),contrast@t],[0,1],atol=1e-12)
    total, residual, condition = project(sn.precision, contrast)
    np.testing.assert_allclose(total,1/information,rtol=1e-12)
    print("total variance, rms mmag, relative residual, estimated 1-norm condition",
          total,1000*np.sqrt(total),residual,condition)
    values = {}
    products = json.loads((DATA/"des-dovekie.json").read_text())["calibration_budget_inputs"]
    for name in products:
        precision = read_precision(directory/name,len(t))
        values[name], residual, condition = project(precision, contrast)
        if name == "STATONLY.npz" and np.count_nonzero(precision)==len(t):
            np.testing.assert_allclose(values[name],np.sum(contrast**2/precision.diagonal()),rtol=1e-12)
        print(name,values[name],1000*np.sqrt(values[name]),residual,condition)
    stat = values["STATONLY.npz"]
    for name, variance in {"all":total,**values}.items():
        excess = variance-stat
        print("excess over released statistical variance",name,excess,
              "signed sqrt in mmag",1000*np.sign(excess)*np.sqrt(abs(excess)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory",type=Path)
    parser.add_argument("--fetch",action="store_true")
    args = parser.parse_args()
    run(args.directory,args.fetch)
