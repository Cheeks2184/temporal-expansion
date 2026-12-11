"""First collision insertion, with free mass phases after the insertion."""
import argparse
import csv
from itertools import combinations
from pathlib import Path

import numpy as np

from scipy.special import expit, roots_legendre

from experiments.frozen_weak_galerkin import assemble


def calculate(checkout):
    w = np.array([.69*.9776, .31*.9776, .0224])
    v = np.roll(w, -1) - np.roll(w, -2)
    gaps = np.array([0., 1., 2.525e-3/7.39e-5])
    diagonal = 2*(w*w @ v)/v[2]
    pairs = [(2*w[i]*w[j]*(v[i]+v[j])/v[2], gaps[j]-gaps[i])
             for i, j in combinations(range(3), 2)]
    # Bound in the actual QR metric, without presuming quadrature error sign.
    x, weights = roots_legendre(256)
    y = 32.5*(1+x)
    norm_y = np.sqrt(32.5*weights @ (y**4*expit(y)*expit(-y)))
    envelope = max(norm_y, np.sqrt(7*np.pi**4/30))*sum(abs(b/g) for b, g in pairs)
    for order in (16, 24):
        initial, measure, _, ops = assemble(checkout, order)
        for size in (8, 12):
            h, one = initial[:size], measure[:size]
            x, e = [((op + op.T)[:size, :size]/2) @ h for op in ops]
            delta = (e-x)/(one@h)
            diff = one@delta
            bound = envelope*np.linalg.norm(delta)
            yield dict(order=order, size=size, difference=diff,
                       zero=(diagonal+sum(b for b, _ in pairs))*diff,
                       fast=diagonal*diff, error100=bound/100, error1000=bound/1000,
                       mass=(one@x)/(one@h)+2*w[2]*diff)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    rows = list(calculate(args.checkout.resolve()))
    with args.output.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
