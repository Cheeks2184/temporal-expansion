"""Real-axis integration of the first-insertion response in inverse momentum."""
import argparse
import csv
from itertools import combinations
from pathlib import Path
import warnings

import numpy as np
from scipy.integrate import IntegrationWarning, quad
from scipy.special import expit, roots_legendre

from experiments.frozen_weak_galerkin import assemble, trial


def calculate(checkout, refined=False):
    sizes = (12,16,20) if refined else (8,12)
    dimension = max(sizes)
    w = np.array([.69*.9776, .31*.9776, .0224])
    v = np.roll(w,-1)-np.roll(w,-2)
    gaps = np.array([0.,1.,2.525e-3/7.39e-5])
    x, weights = roots_legendre(256)
    y = 32.5*(x+1)
    metric = 32.5*weights*y**2*expit(y)*expit(-y)
    q, change = np.linalg.qr(np.sqrt(metric[:,None])*trial(y,dimension),mode="reduced")
    for order in ((24,32) if refined else (16,24)):
        h, one, _, (a,b) = assemble(checkout,order,dimension)
        for size in sizes:
            op = (b-a)[:size,:size]
            delta = (op+op.T)@h[:size]/(2*(one@h))
            coefficients = np.linalg.solve(change[:size,:size],delta)
            direct = trial(y,dimension)[:,:size]@coefficients
            discrepancy = np.linalg.norm(np.sqrt(metric)*direct-q[:,:size]@delta)/np.linalg.norm(delta)
            if discrepancy > 1e-7:
                raise ArithmeticError("Unstable radial reconstruction")
            limit = 2*(w*w@v)/v[2]*(one[:size]@delta)
            # G[d sinc(k/y)] = integral sin(k u) f(1-f) d(1/u)/(k u^5) du.
            def radial(u):
                p = 1/u
                value = trial(np.array([p]),dimension)[0,:size]@coefficients
                return value*expit(p)*expit(-p)*p**5
            for phase in (100,1000):
                sampled = 0.
                integrals = np.zeros(2)
                errors = np.zeros(2)
                for i,j in combinations(range(3),2):
                    k = phase*(gaps[j]-gaps[i])
                    factor = 2*w[i]*w[j]*(v[i]+v[j])/v[2]
                    sampled += factor*(metric@(direct*np.sinc(k/(np.pi*y))))
                    for ix,split in enumerate((1.,2.)):
                        # Resolve the exponentially small endpoint with geometric panels.
                        edges = [1/65,1/32,1/16,1/8,1/4,1/2,split,np.inf]
                        for lo, hi in zip(edges,edges[1:]):
                            value, error = quad(radial,lo,hi,weight="sin",wvar=k,
                                                epsabs=1e-8,epsrel=1e-10,limit=300,limlst=300)
                            integrals[ix] += factor*value/k
                            errors[ix] += abs(factor)*error/k
                yield dict(order=order,size=size,phase=phase,fast=limit,
                           correction=integrals[0],alternate=integrals[1],estimated=max(errors),
                           fractional=abs(integrals[0]/limit),sampled=sampled,
                           **({"reconstruction":discrepancy} if refined else {}))


if __name__ == "__main__":
    warnings.simplefilter("error",IntegrationWarning)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout",type=Path)
    parser.add_argument("output",type=Path)
    parser.add_argument("--refined",action="store_true")
    opts = parser.parse_args()
    rows = list(calculate(opts.checkout.resolve(),opts.refined))
    with opts.output.open("w",newline="") as out:
        writer = csv.DictWriter(out,fieldnames=rows[0],lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
