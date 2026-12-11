"""Thermal feedback on a prescribed quadratic cold density, with fixed launch."""
import argparse
import csv
from pathlib import Path

import numpy as np
from scipy.integrate import cumulative_simpson, simpson, solve_ivp
from scipy.interpolate import CubicSpline
from scipy.special import expit, roots_legendre

from experiments.correlated_neutrino_cold_pair import (
    AMPLITUDE, END, START, MODES, nominal_inputs, trajectories,
)


def integrate(n, s, g, hubble, ratio, seed, chi, direct=None):
    # Strictly retarded. The diagonal is zero, so direct forward substitution
    # solves this discrete system with no iterative truncation at all.
    response = np.zeros(len(n)) if direct is None else direct.copy()
    for j in range(1, len(n)):
        sl = slice(0, j+1)
        delay = s[j]-s[sl]
        cold = g[sl]*np.exp(2*n[sl])*hubble[sl]*delay
        thermal = ratio*chi(delay)
        response[j] += simpson(cold*(response[sl]+thermal*(seed[sl]+response[sl])), x=n[sl])
    return response[-1]


def calculate(binary, model, previous):
    mass, bg, tracks = trajectories(binary, model, 40, 48, include_cold=True)
    params = nominal_inputs(model)
    omega = params["omega_b"]+params["omega_cdm"]
    cold0 = omega*(100/299792.458)**2
    fb = params["omega_b"]/omega
    growth = []
    for track in tracks:
        density = fb*track[:,8]+(1-fb)*track[:,9]
        transfer = CubicSpline(np.log(track[:,1]), density)
        growth.append(CubicSpline(np.log(track[:,1]), density/transfer(END)))
    dense = np.linspace(START, END, 1025)
    clock = cumulative_simpson(np.exp(-2*dense-bg(dense)[:,0]), x=dense, initial=0)
    rows = []
    p, q = MODES
    for mu in (-.5, 0., .5):
        k = np.sqrt(p*p+q*q+2*p*q*mu)
        f2 = 5/7 + .5*mu*(p/q+q/p) + 2*mu**2/7
        def seed(t):
            return f2*growth[0](t)*growth[1](t)
        prior, = [float(r["resolved16"]) for r in previous if r["model"] == model
                  and float(r["mu"]) == mu and int(r["intervals"]) == 128]
        for count in (64, 128, 256):
            n, s = dense[::1024//count], clock[::1024//count]
            hubble = np.exp(bg(n)[:,0])
            g = 1.5*cold0*np.exp(-3*n)/hubble**2
            radial, w = roots_legendre(count)
            radial = 20*(1+radial)
            weights = w*radial**2*expit(-radial)
            weights /= weights.sum()
            rest = np.exp(bg(END)[1])/(weights @ np.hypot(1., radial/(mass*np.exp(END))))
            ratio = rest*np.exp(3*END)/cold0
            def chi(delay):
                return np.sinc(k*delay[:,None]*radial/(mass*np.pi)) @ weights
            args = n, s, g, hubble, ratio, seed(n)
            hot = integrate(*args, chi)
            dust = integrate(*args, np.ones_like)
            def rhs(t, state):
                gravity = 1.5*cold0*np.exp(-3*t-2*bg(t)[0])
                return [state[1], gravity*((1+ratio)*state[0]+ratio*seed(t))
                        -(2+bg(t,1)[0])*state[1]]
            ode = solve_ivp(rhs, (START, END), [0.,0.], method="DOP853", max_step=.01,
                            rtol=1e-11, atol=1e-15)
            if not ode.success:
                raise ArithmeticError(ode.message)
            error = AMPLITUDE*abs(dust-ode.y[0,-1])
            rows.append(dict(model=model, mu=mu, panels=count, kernel=f2, dust=AMPLITUDE*dust,
                             dust_error=error, response=AMPLITUDE*hot, combined=prior+AMPLITUDE*abs(hot)))
        drift = abs(rows[-1]["response"]-rows[-2]["response"])
        print(model, mu, "drift", drift, rows[-1], flush=True)
        if not (error < 1e-7 and drift < 1e-6):
            raise ArithmeticError("Unresolved cold-seed response")
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    with (Path(__file__).resolve().parents[1]/"data/thermal-double-deflection.csv").open() as stream:
        prior = list(csv.DictReader(stream))
    rows = [r for model in ("vacuum", "lapse") for r in calculate(args.binary.resolve(), model, prior)]
    with args.output.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
