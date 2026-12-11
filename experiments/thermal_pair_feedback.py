"""Positive retarded majorant for induced cold and massive-particle gravity."""
import argparse
import csv
from pathlib import Path

import numpy as np
from scipy.interpolate import PPoly

from experiments.correlated_neutrino_cold_pair import AMPLITUDE, END, START, readout


def extrema(curve):
    stationary = curve.derivative().roots(extrapolate=False)
    points = np.r_[START, END, stationary[(stationary > START) & (stationary < END)]]
    values = curve(points)
    return values.min(), values.max()


def allowance(source, bg, cold0, ratio):
    # On every spline interval verify drag and the Friedmann fraction by
    # locating interior extrema of the relevant polynomials in log a.
    logh = PPoly(bg.c[:, :, 0], bg.x)
    drag = 2 + extrema(logh.derivative())[0]
    coefficients = -2*logh.c.copy()
    coefficients[-2] -= 3
    coefficients[-1] += np.log(cold0*(1+ratio))-3*logh.x[:-1]
    fraction = np.exp(extrema(PPoly(coefficients, logh.x))[1])
    if not (drag >= 0 and 0 < fraction <= 1 and ratio > 0):
        raise ValueError("Retarded comparison hypotheses failed")
    peak = max(map(abs, extrema(source)))
    x = np.sqrt(1.5)*(END-START)
    bound = AMPLITUDE*ratio*peak*(np.cosh(x)-np.cosh(x/np.sqrt(1+ratio)))
    return dict(min_drag=drag, max_fraction=fraction, peak=peak, feedback=bound)


def calculate(binary):
    original = Path(__file__).resolve().parents[1]/"data/correlated-neutrino-cold-pair.csv"
    with original.open() as stream:
        reference = list(csv.DictReader(stream))
    output = []
    for model in ("vacuum", "lapse"):
        bounds = []
        rows = readout(binary, model, lambda *args: bounds.append(allowance(*args)))
        for row, control in zip(rows, bounds, strict=True):
            old = reference[len(output)]
            if old["model"] != model or any(float(old[k]) != row[k] for k in ("radial","order","mu")):
                raise ValueError("Reference ordering changed")
            error = max(abs(row[k]-float(old[k])) for k in ("direct", "cold", "absolute_sum"))
            if not error < 1e-10:
                raise ArithmeticError("Reference mismatch")
            output.append(dict(model=model, radial=row["radial"], order=row["order"], mu=row["mu"],
                               **control, combined=row["absolute_sum"]+control["feedback"]))
        for angle in (-.5, 0., .5):
            totals = [r["combined"] for r in output if r["model"] == model and r["mu"] == angle]
            if not np.ptp(totals) < 1e-6:
                raise ArithmeticError("Combined budget unresolved")
            print(model, angle, "spread", np.ptp(totals), "pass", max(totals) < .00025)
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    results = calculate(args.binary.resolve())
    with args.output.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=results[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(results)
