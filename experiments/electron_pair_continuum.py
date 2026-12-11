"""Electron weak channels on conserved-energy partitions at the 3 MeV launch."""
import argparse
import csv
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
from scipy.integrate import quad
from scipy.special import expit, roots_legendre

from experiments.native_collision_launch import build, evaluate, readouts
from experiments.neutral_pair_continuum import angular_library, shape


def collision(kernel, params, ann, a, b, c, measure, projection=None, collect=None):
    # a,b,c,d are energies. In annihilation the final pair is massive.
    m, le, lx, right = params
    d = a+b-c
    def momentum(e):
        return np.sqrt(np.maximum(0., e**2-m*m))
    momenta = [a,b,momentum(c),momentum(d)] if ann else [a,momentum(b),c,momentum(d)]
    arrays = np.stack(np.broadcast_arrays(*momenta, c if ann else b, d, int(ann)))
    w1, w2, interference = kernel(arrays)
    # The electron projector squared term vanishes only for the partner
    # perturbation, because its initial electron projection is zero.
    electron = .0224 if projection is None else projection
    ll = lx**2+electron*(le**2-lx**2)
    lr = right*(lx+electron*(le-lx))
    weight = w1 if ann else w1+w2
    external = weight*ll+(w2 if ann else weight)*right**2
    external += (2 if ann else -4)*m*m*interference*lr
    partner = external-electron*(le-lx)**2*weight
    def h(y):
        return shape(y)/(expit(-y)*expit(y))
    flux = 2*measure*expit(-a)*expit(-b)*expit(c)*expit(d)
    if collect is not None:
        # Supply both response coefficients as affine functions of the trace weight.
        sensitivity = weight*(le**2-lx**2)+(2 if ann else -4)*m*m*interference*right*(le-lx)
        collect(ann, a, b if ann else c, flux, external-electron*sensitivity,
                sensitivity, sensitivity-(le-lx)**2*weight)
    signed = -external*h(a)+partner*(-h(b) if ann else h(c))
    reduced = (-external-partner if ann else partner-external)*h(a)
    if projection is not None:
        first, other = h(a), h(b if ann else c)
        signed = signed*first
        reduced = -.5*external*(first**2+other**2)+(-1 if ann else 1)*partner*first*other
    return np.array([np.sum(flux*signed), np.sum(flux*reduced)])


def native(kernel, diag, groups):
    y, nw = np.array(groups).T[:2]
    m = diag["electron"][0]
    w = nw/y**2
    a, other, p = np.meshgrid(y,y,y,indexing="ij")
    e = np.hypot(p,m)
    measure = w[:,None,None]*w[None,:,None]*w[None,None,:]*p/e
    total = 0.
    for ann in (True,False):
        b, c = (other,e) if ann else (e,other)
        d = a+b-c
        last = np.sqrt(np.maximum(0.,d*d-m*m))
        keep = (d>=m) & (2*np.maximum.reduce((a,other,p,last))<=a+other+p+last)
        total += collision(kernel,diag["electron"],ann,a[keep],b[keep],c[keep],measure[keep])[0]
    rate = total*diag["factor"]/(nw@shape(y))
    print("analytic native grid",rate,"matrix",diag["actual"])
    if not abs(rate-diag["actual"])<1e-6:
        raise ArithmeticError("Electron bridge failed")
    return rate


def split(kernel, params, order, ann, projection=None, collect=None):
    m = params[0]
    nodes, weights = roots_legendre(order)
    u, w = (nodes+1)/2, weights/2
    total = np.zeros(2)
    edges = [2*m] if ann else [m,2*m]
    edges += [1,2,5,10,20,35,50,65]
    for lo, hi in zip(edges,edges[1:]):
        # Squared maps regularize the electron threshold endpoints.
        e = (lo+(hi-lo)*u**2)[:,None,None]
        outer = (2*(hi-lo)*u*w)[:,None,None]*w[None,:,None]*w
        v = u[None,:,None]
        if ann:
            for flip in (False, True):
                half = e/2-m
                small = m+half*v**2
                c = e-small if flip else small
                pc = np.sqrt(c*c-m*m)
                pd = np.sqrt((e-c)**2-m*m)
                limits = [(e-pc-pd)/2,(e-abs(pc-pd))/2,
                          (e+abs(pc-pd))/2,(e+pc+pd)/2]
                for left, end in zip(limits,limits[1:]):
                    a = left+(end-left)*u
                    total += collision(kernel,params,True,a,e-a,c,outer*2*half*v*(end-left),projection,collect)
        else:
            cross = (e*e-m*m)/(2*e)
            for left, end in ((0.,cross),(cross,e-m)):
                a = end-(end-left)*v**2
                b = e-a
                pb = np.sqrt(np.maximum(0.,b*b-m*m))
                # On c<=a, c+p4>=a+p2. The two angular boundaries
                # are p4-c=a+p2 and p4-c=|a-p2|, with c=a at the far end.
                def invert(t):
                    return ((e-t)*(e+t)-m*m)/(2*(e+t))
                low = invert(a+pb)
                mid = np.minimum(a, invert(abs(a-pb)))
                for lower, upper in ((low,mid),(mid,a)):
                    c = lower+(upper-lower)*u
                    measure = outer*2*(end-left)*v*(upper-lower)
                    total += collision(kernel,params,False,a,b,c,measure,projection,collect)
                    total += collision(kernel,params,False,c,e-c,a,measure,projection,collect)
        if hi in (35,50,65):
            yield total.copy()


def compute(kernel, diag):
    number = quad(lambda y:y*y*shape(y),0,np.inf,epsabs=1e-15)[0]
    with (Path(__file__).resolve().parents[1]/"data/neutral-pair-continuum.csv").open() as stream:
        nu = {(int(r["order"]),int(r["cutoff"])):float(r["reduced"]) for r in csv.DictReader(stream)}
    for order in (10,16,24):
        for cutoff, pair, scatter in zip((35,50,65),split(kernel,diag["electron"],order,True),
                                         split(kernel,diag["electron"],order,False),strict=True):
            a, ar = pair/number
            s, sr = scatter/number
            total = (a+s+nu[order,cutoff])*diag["factor"]
            yield dict(order=order,cutoff=cutoff,pair=a,pair_reduced=ar,scatter=s,
                       scatter_reduced=sr,neutral=nu[order,cutoff],factor=diag["factor"],rate=total)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout",type=Path)
    parser.add_argument("output",type=Path)
    opts = parser.parse_args()
    checkout = opts.checkout.resolve()
    with TemporaryDirectory() as tmp:
        work = Path(tmp)
        binary = build(checkout,work,exact_launch=True)
        diag = {}
        groups = readouts(work,binary,40,True,cutoff=30,spectrum=2,omit="nunu",diagnostics=diag)
        diag["actual"] = evaluate(40,True,groups,.05)["mass_log_rate"]
        print(diag)
        kernel = angular_library(checkout,work,electron=True)
        native(kernel,diag,groups[0])
        if abs(diag["factor"]-0.03324608533064751)>1e-12:
            raise ArithmeticError("Neutral and electron normalizations differ")
        rows = list(compute(kernel,diag))
        fine = rows[-1]
        for key in ("pair", "scatter"):
            if not abs(fine[key]/fine[key+"_reduced"]-1)<1e-6:
                raise ArithmeticError("Exchange reduction failed")
        for key in ("pair", "scatter", "rate"):
            if not all(abs(r[key]/fine[key]-1)<.001 for r in rows
                       if r["order"]>=16 and r["cutoff"]>=50):
                raise ArithmeticError("Signed launch refinement failed")
    with opts.output.open("w",newline="") as stream:
        writer = csv.DictWriter(stream,fieldnames=rows[0],lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
