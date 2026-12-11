"""Conservative angular-tail certificate for any single cold-seed restart."""
import argparse
import csv
from math import cosh, exp, factorial, prod, sqrt
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline

from experiments.thermal_cold_seed import AMPLITUDE, END, START, MODES, nominal_inputs, trajectories
from experiments.thermal_pair_feedback import extrema


def term(ell, u):
    odd = prod(range(1, 2*ell+2, 2))
    return ((2*ell+1)*factorial(2*ell+1)/odd**2*(u*u/4)**(ell-1)
            *(ell+u*(2*ell+2))/1.8)


def certificate(order, u, seed):
    length = END-START
    ratio = .0047
    gain = cosh(sqrt(1.5)*length)
    incoming = seed*(1+ratio*(gain-1))
    first = term(order+1, u)
    step = term(order+2, u)/first
    if not step < 1:
        return float("inf")
    return AMPLITUDE*ratio*incoming*.75*length**2*gain*first/(1-step)


def calculate(binary, model, records, midpoints):
    mass, _, tracks = trajectories(binary, model, 40, 48, include_cold=True)
    params = nominal_inputs(model)
    omega = params["omega_b"]+params["omega_cdm"]
    fb = params["omega_b"]/omega
    cold0 = omega*(100/299792.458)**2
    peak = 0.
    for track in tracks:
        time = np.log(track[:,1])
        d = fb*track[:,8]+(1-fb)*track[:,9]
        growth = CubicSpline(time, d/CubicSpline(time,d)(END))
        peak = max(peak, *map(abs, extrema(growth)))
    ratios = [float(r["rest_mass_ratio"]) for r in records if r["model"]==model]
    if not (peak <= 1.01 and 0 < min(ratios) <= max(ratios) <= .0047):
        raise ArithmeticError("Growth or rest fraction outside hypothesis")
    p, q = MODES
    for mu in (-.5, 0., .5):
        k = sqrt(p*p+q*q+2*p*q*mu)
        u = k*2*(exp(-START/2)-exp(-END/2))/(mass*sqrt(cold0))
        seed = abs(5/7+.5*mu*(p/q+q/p)+2*mu**2/7)*1.01**2
        bounds = [certificate(order, u, seed) for order in range(33)]
        record, = [r for r in midpoints if r["model"]==model and float(r["mu"])==mu
                   and int(r["panels"])==128]
        for ell in (0,1,2,3,6,12):
            if abs(float(record[str(ell)])-float(record["full"])) > bounds[ell]+1e-12:
                raise ArithmeticError("Midpoint discrepancy exceeds analytic envelope")
        cutoff = next((i for i, v in enumerate(bounds) if v < .000025), None)
        yield dict(model=model, mu=mu, max_growth=peak, phase_bound=u, seed_bound=seed,
                   sufficient=cutoff, **{f"L{i}":v for i, v in enumerate(bounds)})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    def read(name):
        with (Path(__file__).resolve().parents[1]/"data"/name).open() as stream:
            return list(csv.DictReader(stream))
    records = read("correlated-neutrino-cold-pair.csv")
    midpoints = read("thermal-matching-memory.csv")
    rows = [r for m in ("vacuum","lapse") for r in calculate(args.binary.resolve(), m, records, midpoints)]
    with args.output.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
