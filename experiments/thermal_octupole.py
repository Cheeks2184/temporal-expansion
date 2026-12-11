"""Free thermal octupole invisible to the initial stress and its induced gravity."""
import argparse
import csv
from pathlib import Path

import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.special import eval_legendre, expit, roots_legendre, spherical_jn

from experiments.thermal_cold_seed import (
    AMPLITUDE, END, MODES, START, integrate, nominal_inputs, trajectories,
)


def calculate(binary, model, earlier):
    mass, bg, _ = trajectories(binary, model, 40, 48, include_cold=True)
    params = nominal_inputs(model)
    cold0 = (params["omega_b"]+params["omega_cdm"])*(100/299792.458)**2
    dense = np.linspace(START, END, 1025)
    clock = cumulative_simpson(np.exp(-2*dense-bg(dense)[:,0]), x=dense, initial=0)
    angles, angular_weights = roots_legendre(128)
    rows = []
    for mu in (-.5, 0., .5):
        k = np.sqrt(sum(p*p for p in MODES)+2*mu*np.prod(MODES))
        base = {r["growing"]:float(r["total"]) for r in earlier
                if r["model"]==model and int(r["count"])==64 and float(r["mu"])==mu}
        for count in (64, 128, 256):
            n, s = dense[::1024//count], clock[::1024//count]
            hubble = np.exp(bg(n)[:,0])
            g = 1.5*cold0*np.exp(-3*n)/hubble**2
            q, w = roots_legendre(count)
            q = 20*(1+q)
            weights = w*q*q*expit(-q)
            weights /= weights.sum()
            rest = np.exp(bg(END)[1])/(weights @ np.hypot(1., q/(mass*np.exp(END))))
            ratio = rest*np.exp(3*END)/cold0
            def chi(delay):
                return np.sinc(k*delay[:,None]*q/(mass*np.pi)) @ weights
            phase = k*s[:,None]*q/mass
            free = spherical_jn(3, phase) @ weights
            polar = -0.5*((angular_weights*eval_legendre(3, angles)) @
                          np.sin(angles[:,None]*phase[-1]) @ weights)
            check = ratio*abs(polar-free[-1])/AMPLITUDE
            value = integrate(n, s, g, hubble, ratio, np.zeros_like(n), chi,
                              direct=ratio*free)/AMPLITUDE
            row = dict(model=model, mu=mu, count=count, k=k, free=ratio*free[-1]/AMPLITUDE,
                       response=value, critical=.00025/abs(value), check=check)
            for epsilon in (-.1, -.01, .01, .1):
                row[f"shift_{epsilon}"] = epsilon*value
                for flag, label in (("True", "eds"), ("False", "zero")):
                    row[f"{label}_{epsilon}"] = base[flag]+epsilon*value
            rows.append(row)
        if not (.1*abs(rows[-1]["response"]-rows[-2]["response"]) < 1e-6 and check < 1e-9):
            raise ArithmeticError("Octupole control failed")
        print(model, mu, value, rows[-1]["critical"], check)


    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("output", type=Path)
    opts = parser.parse_args()
    with (Path(__file__).resolve().parents[1]/"data/signed-thermal-response.csv").open() as stream:
        previous = list(csv.DictReader(stream))
    rows = [r for model in ("vacuum","lapse") for r in calculate(opts.binary.resolve(), model, previous)]
    with opts.output.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
