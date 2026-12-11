"""Compare a diagonal analytic derivative to the native full matrix on its grid."""
import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
from scipy.special import expit

from experiments.native_collision_launch import build, evaluate, readouts
from experiments.neutral_pair_continuum import angular_library, shape


def bridge(checkout):
    with TemporaryDirectory() as scratch:
        work = Path(scratch)
        binary = build(checkout,work,exact_launch=True)
        diagnostics = {}
        groups = readouts(work,binary,40,True,cutoff=30,spectrum=2,omit="nue",
                          diagnostics=diagnostics)
        actual = evaluate(40,True,groups,.05)["mass_log_rate"]
        k = angular_library(checkout,work)
        nodes, number_weights = np.array(groups[0]).T[:2]
        weights = number_weights/nodes**2
        first, second, third = np.meshgrid(nodes,nodes,nodes,indexing="ij")
        fourth = first+second-third
        keep = fourth > 0
        y = np.array([a[keep] for a in (first,second,third,fourth)])
        quadrature = (weights[:,None,None]*weights[None,:,None]*weights[None,None,:])[keep]
        pair, scatter = k(y)
        f, block = expit(-y), expit(y)
        a,b,c,d = shape(y)/(f*block)
        flux = f[0]*f[1]*block[2]*block[3]
        prefactor = diagnostics["factor"]/(2*(number_weights@shape(nodes)))
        def moment(value):
            return prefactor*(quadrature @ (flux*value))
        elastic = moment((pair+scatter)*(4*(c-a)+d-b))
        exchange = moment(pair*(c+d-4*(a+b)))
        reduced = moment(-3*pair*(a+b))
        print("factor",diagnostics["factor"],"native",actual,"elastic",elastic,
              "pair",exchange,"sum",elastic+exchange,"reduced",reduced,
              "residual",elastic+exchange-reduced)
        if not abs(elastic+exchange-actual)<1e-6:
            raise ArithmeticError("Native derivative does not match")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path)
    bridge(parser.parse_args().checkout.resolve())
