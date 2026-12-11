"""Symmetry-reduced collision-only Galerkin experiment at fixed temperature."""
import argparse
import csv
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
from scipy.special import expit, roots_legendre

from experiments.electron_pair_continuum import split
from experiments.neutral_pair_continuum import angular_library, integrate, shape

BATH = (.2274803345320764, .7312099933624268, -.2687900066375732, .2312099933624268)
CLOCK = .03324608533064751
DIMENSION = 12


def trial(y, dimension=DIMENSION):
    y = y.ravel()
    odds = shape(y)/(expit(-y)*expit(y))
    return np.column_stack((odds, np.polynomial.legendre.legvander(
        2*y/(4+y)-1, dimension-2)))


def assemble(checkout, order, dimension=DIMENSION):
    x, w = roots_legendre(256)
    y = 32.5*(1+x)
    metric = 32.5*w*y*y*expit(-y)*expit(y)
    raw = trial(y, dimension)
    _, change = np.linalg.qr(np.sqrt(metric[:,None])*raw, mode="reduced")
    inverse = np.linalg.inv(change)
    def basis(y):
        return trial(y, dimension)@inverse
    h, constant = change[:,0], change[:,1]
    elastic, pair, charged, coherence = np.zeros((4,dimension,dimension))

    def neutral(legs, measure, pa, sc):
        a,b,c,d = map(basis,legs)
        left = .5*CLOCK*a.T*measure.ravel()
        elastic[:] += (left*(pa+sc).ravel())@(4*(c-a)+d-b)
        pair[:] += (left*pa.ravel())@(c+d-4*(a+b))

    def electron(ann, first, other, flux, common, slope, partner):
        a,b = map(basis,np.broadcast_arrays(first,other))
        left = CLOCK*a.T*flux.ravel()
        if ann:
            b = -b
        charged[:] += (left*common.ravel())@(b-a)
        coherence[:] += .5*((left*partner.ravel())@b-(left*slope.ravel())@a)

    with TemporaryDirectory() as tmp:
        k = angular_library(checkout,Path(tmp))
        list(integrate(k,order,collect=neutral))
        k = angular_library(checkout,Path(tmp),electron=True)
        for ann in (False,True):
            list(split(k,BATH,order,ann,collect=electron))
    base = elastic+pair+charged
    return h, constant, elastic, [base,base+coherence]


def calculate(checkout):
    weights = np.array([.69*.9776,.31*.9776,.0224])
    v = np.roll(weights,-1)-np.roll(weights,-2)
    fraction = 2*(weights@(v*v))/(v@v)
    for order in (16,24):
        initial, measure, elastic, operators = assemble(checkout,order)
        for size in (4,8,12):
            h, one = initial[:size], measure[:size]
            systems = []
            for full in operators:
                op = full[:size,:size]
                defect = np.linalg.norm(op-op.T,2)/np.linalg.norm(op,2)
                spectrum, vectors = np.linalg.eigh((op+op.T)/2)
                systems.append((defect,spectrum,vectors))
            for t in (0.,.001,.01,.05,.1):
                number, squared = [], []
                for _, values, vectors in systems:
                    current = vectors@(np.exp(t*values)*(vectors.T@h))
                    number.append((one@current)/(one@h))
                    squared.append((current@current)/(h@h))
                nrate, n2rate = [], []
                for full in operators:
                    op = full[:size,:size]
                    dh = ((op+op.T)/2)@h
                    nrate.append((one@dh)/(one@h))
                    n2rate.append((h@dh)/(h@h))
                def combine(pair, weight):
                    return pair[0]+weight*(pair[1]-pair[0])
                yield dict(order=order,size=size,time=t,
                           number=combine(number,2*weights[2]),
                           norm=np.sqrt(combine(squared,fraction)),
                           number_rate=combine(nrate,2*weights[2]),
                           norm_rate=combine(n2rate,fraction),
                           elastic=(measure@elastic@initial)/(measure@initial),
                           defect=max(s[0] for s in systems), largest=max(s[1][-1] for s in systems))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout",type=Path)
    parser.add_argument("output",type=Path)
    opts = parser.parse_args()
    rows = list(calculate(opts.checkout.resolve()))
    with opts.output.open("w",newline="") as stream:
        writer = csv.DictWriter(stream,fieldnames=rows[0],lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
