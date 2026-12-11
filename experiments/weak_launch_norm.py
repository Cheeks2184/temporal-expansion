"""Tangent Fermi relative-entropy norm of the prescribed collision perturbation."""
import argparse
import csv
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
from scipy.integrate import quad
from scipy.special import expit

from experiments.electron_pair_continuum import split
from experiments.neutral_pair_continuum import angular_library, integrate, shape


def compute(checkout):
    # Diagnostic outputs of the reference build in 481.
    params = [.2274803345320764, .7312099933624268, -.2687900066375732, .2312099933624268]
    factor = .03324608533064751
    weights = np.array([.69*.9776, .31*.9776, .0224])
    v = np.roll(weights,-1)-np.roll(weights,-2)
    projection = weights @ (v*v)/(v@v)
    if abs(weights@v)>1e-15 or abs(v.sum())>1e-15:
        raise ArithmeticError("Mode outside the specified symmetry sector")
    norm = quad(lambda y:y*y*shape(y)**2/(expit(-y)*expit(y)),0,120,
                epsabs=1e-17,epsrel=1e-12)[0]
    with TemporaryDirectory() as scratch:
        neutral = angular_library(checkout,Path(scratch))
        charged = angular_library(checkout,Path(scratch),electron=True)
        for order in (16,24):
            for row, ann, sc in zip(integrate(neutral, order, norm),
                                    split(charged,params,order,True,projection),
                                    split(charged,params,order,False,projection),strict=True):
                if row["cutoff"] < 50:
                    continue
                channels = factor*np.array([row["elastic"]+row["pair"],ann[0]/norm,sc[0]/norm])
                checks = factor*np.array([row["reduced"],ann[1]/norm,sc[1]/norm])
                disagreement = max(abs(channels/checks-1))
                if not disagreement < 1e-6:
                    raise ArithmeticError("Reversed collision check failed")
                yield dict(order=order,cutoff=row["cutoff"],projection=projection,norm_integral=norm,
                           neutral=channels[0],annihilation=channels[1],scattering=channels[2],
                           norm_rate=channels.sum(),squared_rate=2*channels.sum(),check=disagreement)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout",type=Path)
    parser.add_argument("output",type=Path)
    opts = parser.parse_args()
    rows = list(compute(opts.checkout.resolve()))
    for key in ("neutral","annihilation","scattering","norm_rate"):
        if not all(abs(r[key]/rows[-1][key]-1)<.001 for r in rows):
            raise ArithmeticError("Norm refinement failed")
    with opts.output.open("w",newline="") as stream:
        writer = csv.DictWriter(stream,fieldnames=rows[0],lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
