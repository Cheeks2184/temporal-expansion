"""Long–short triangle contribution to the pressureless P12 power term."""
import argparse
import csv
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.special import roots_legendre

from experiments.local_primordial_pair import F_LIMIT, MODES, nominal_inputs, trajectories


def transfers(binary, model, params, modes, hierarchy):
    fb = params["omega_b"] / (params["omega_b"] + params["omega_cdm"])
    values = []
    # Stay within CLASS's finite output file and parameter string limits.
    for batch in np.array_split(np.sort(modes), (len(modes)+15)//16):
        _, _, tracks = trajectories(binary, model, *hierarchy, include_cold=True, modes=batch)
        for track in tracks:
            cold = fb*track[:, 8] + (1-fb)*track[:, 9]
            values.append(-CubicSpline(np.log(track[:, 1]), cold, extrapolate=False)(np.log(.8)))
    result = np.asarray(values)
    if not np.all(result > 0):
        raise ArithmeticError("Expected positive overdensity convention")
    return result[np.argsort(np.argsort(modes))]


def integrate(binary, model, order, hierarchy):
    params = nominal_inputs(model)
    x, w = roots_legendre(order)
    b = 2**.25
    p0, k = MODES

    def side(center):
        half = center*(b-1/b)/2
        return center/b + half*(1+x), half*w

    p, wp = side(p0)
    q, wq = side(k)
    t = transfers(binary, model, params, np.r_[p, q, k], hierarchy)
    tp, tq, tk = t[:order, None], t[order:-1], t[-1]
    p = p[:, None]
    mu = (k*k-p*p-q*q)/(2*p*q)
    if np.max(abs(mu)) > 1:
        raise ValueError("Incomplete triangle rectangle")
    kernel = 5/7 + .5*mu*(p/q+q/p) + 2*mu**2/7
    measure = wp[:, None]*wq*p*q/(4*np.pi**2*k)

    def power(r):
        return 2*np.pi**2*params["A_s"]*(r/params.get("k_pivot", .05))**(params["n_s"]-1)/r**3

    pp, pq, pk = power(p), power(q), power(k)
    # Factor four = both internal orders times the two external cross terms.
    base = 4*measure*kernel*tp*tq/(tk*pk)*(1.2*F_LIMIT)
    terms = np.array([base*pp*pq, base*pk*pp, base*pk*pq])
    # Contract two explicitly filtered quadratic fields with a single Wick pairing.
    primordial = 1.2*F_LIMIT*tk
    gravity = 2*kernel*tp*tq
    direct = 2*np.sum(measure*primordial*gravity*pp*pq)/(tk**2*pk)
    if abs(direct-terms[0].sum()) >= 1e-12:
        raise ArithmeticError("Field contraction mismatch")
    # Separate the two smooth sides of |F2|. Retain the original unsplit diagnostic.
    u = p/k
    zero = k*np.sqrt(u*u + .3 + np.sqrt(49+120*u*u)/10)
    if not np.all((k/b < zero) & (zero < k*b)):
        raise ArithmeticError("Sign boundary outside the short band")
    spline = CubicSpline(q, tq)
    polynomial = np.polynomial.Legendre.fit(q, tq, order-1)

    def split(interpolant):
        total = 0.
        for start, end, sign in ((k/b, zero, 1), (zero, k*b, -1)):
            half = (end-start)/2
            point = start+half*(1+x)
            v = point/k
            absolute = sign*(2+3*(u*u+v*v)-5*(u*u-v*v)**2)/(28*u*u*v*v)
            mq = interpolant(point)
            if np.min(absolute) <= 0 or np.min(mq) <= 0:
                raise ArithmeticError("Wrong sign in split integral")
            factor = wp[:, None]*half*w*p*point/(4*np.pi**2*k)
            total += np.sum(factor*absolute*tp*mq*((pp+pk)*power(point)+pp*pk))
        return total*4*1.2*F_LIMIT/(tk*pk)
    return np.r_[terms.sum(axis=(1, 2)), terms.sum(), split(spline),
                 split(polynomial), np.abs(terms).sum()]


def calculate(binary, model):
    fine = integrate(binary, model, 16, (40, 48))
    coarse = integrate(binary, model, 8, (40, 48))
    low = integrate(binary, model, 16, (24, 24))
    errors = [np.max(abs(fine[:-1]-other[:-1])) for other in (coarse, low)]
    interpolation = abs(fine[4]-fine[5])
    if not np.all(np.isfinite([fine, coarse, low])):
        raise ArithmeticError("Mixed power refinement failed")
    return dict(model=model, converged=max(*errors, interpolation)<1e-8, output=fine[0], kp=fine[1], kq=fine[2], positive=fine[3],
                negative=-fine[3], absolute_integral=fine[4], grid=errors[0], hierarchy=errors[1],
                interpolation=interpolation, unsplit=fine[-1], unsplit_grid=abs(fine[-1]-coarse[-1]),
                original_pass=max(abs(fine-coarse).max(), abs(fine-low).max()) < 1e-8)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("output", type=Path)
    options = parser.parse_args()
    rows = [calculate(options.binary.resolve(), model) for model in ("vacuum", "lapse")]
    with options.output.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
