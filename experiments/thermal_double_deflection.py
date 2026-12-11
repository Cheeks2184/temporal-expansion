"""Two ordered deflections of a homogeneous relic by distinct external waves."""
import argparse
import csv
from pathlib import Path

import numpy as np
from scipy.integrate import cumulative_simpson, simpson, solve_ivp
from scipy.interpolate import CubicSpline
from scipy.special import roots_legendre, expit

from experiments.correlated_neutrino_cold_pair import (
    AMPLITUDE, END, START, MODES, nominal_inputs, trajectories,
)
from experiments.thermal_pair_feedback import allowance


def forced_dust(potentials, mu):
    # Independent continuity/Euler calculation in log a. No force at the sum mode.
    p, q = MODES
    def rhs(t, state):
        dp, dq, vp, vq, x, v = state
        psi, hubble, drag = potentials(t)
        advect = ((1+mu*q/p)*vp*dq+(1+mu*p/q)*vq*dp)/2
        shear = mu*(p/q+q/p+2*mu)*vp*vq/2
        acceleration = -np.square(MODES)*psi/(np.exp(t)*hubble)**2
        return [vp, vq, acceleration[0]-drag*vp, acceleration[1]-drag*vq,
                v+advect, shear-drag*v]
    sol = solve_ivp(rhs, (START, END), np.zeros(6), method="DOP853", max_step=.01,
                    rtol=1e-11, atol=1e-14)
    if not sol.success:
        raise ArithmeticError(sol.message)
    return sol.y[4, -1]


def ordered(n, clock, forces, mu, characteristic):
    # For the earliest kick at u, phase B=k(sf-t)+i(t-u).
    density = np.zeros((len(n), 2))
    for end in range(1, len(n)):
        first = np.arange(end+1)
        lag = clock[end]-clock[first]
        inner = np.zeros((end+1, 2))
        for i, p in enumerate(MODES):
            q = MODES[1-i]
            for j in range(1, end):
                parallel = p*lag[:j+1] + mu*q*lag[j]
                norm = np.hypot(parallel, np.sqrt(1-mu*mu)*q*lag[j])
                driver = p*parallel*forces[i, :j+1]
                integrands = np.stack((driver*characteristic(norm), driver))
                value = simpson(integrands, x=n[:j+1], axis=1)
                inner[j] += .5*(q*q+mu*p*q)*lag[j]*forces[1-i,j]*value
        density[end] = simpson(inner, x=n[:end+1], axis=0)
    return density


def resolved(source, ratio, subdivisions):
    # Majorize the continuous spline on each subpanel, including turning points.
    edges = np.linspace(START, END, (len(source.x)-1)*subdivisions+1)
    points = source.derivative().roots(extrapolate=False)
    points = points[(points > START) & (points < END)]
    values = abs(source(edges))
    maxima = np.maximum(values[:-1], values[1:])
    np.maximum.at(maxima, np.searchsorted(edges, points)-1, abs(source(points)))
    weight = -np.diff(np.cosh(np.sqrt(1.5)*(END-edges)))
    return AMPLITUDE*ratio*(abs(source(END))+weight@maxima)


def calculate(binary, model, earlier):
    mass, bg, tracks = trajectories(binary, model, 40, 48, include_cold=True)
    params = nominal_inputs(model)
    omega = params["omega_b"]+params["omega_cdm"]
    cold0 = omega*(100/299792.458)**2
    fraction = params["omega_b"]/omega
    potentials = []
    for track in tracks:
        a = np.log(track[:, 1])
        cold = fraction*track[:, 8]+(1-fraction)*track[:, 9]
        potentials.append(CubicSpline(a, track[:, 3]/CubicSpline(a, cold)(END)))
    def fields(t):
        return np.array([fn(t) for fn in potentials]), np.exp(bg(t)[0]), 2+bg(t, 1)[0]

    dense = np.linspace(START, END, 1025)
    s = cumulative_simpson(np.exp(-2*dense-bg(dense)[:, 0]), x=dense, initial=0)
    rows = []
    for mu in (-.5, 0., .5):
        dust = forced_dust(fields, mu)
        for count in (32, 64, 128):
            n, clock = dense[::1024//count], s[::1024//count]
            q, w = roots_legendre(2*count)
            q = 20*(1+q)
            weights = w*q*q*expit(-q)
            weights /= weights.sum()
            rest = np.exp(bg(END)[1])/(weights @ np.hypot(1., q/(mass*np.exp(END))))
            ratio = rest*np.exp(3*END)/cold0
            # Tabulate the radial j0 integral once on a grid covering every phase.
            phase = np.linspace(0, sum(MODES)*s[-1], 4097)
            values = np.sinc(phase[:, None]*q/(mass*np.pi)) @ weights
            chi = CubicSpline(phase, values, extrapolate=False)
            forces = np.array([fn(n) for fn in potentials])*np.exp(-bg(n)[:, 0])
            thermal, zero = ordered(n, clock, forces, mu, chi).T
            bound = allowance(CubicSpline(n, thermal), bg, cold0, ratio)
            scale = AMPLITUDE*ratio*bound["peak"]
            full = scale*np.cosh(np.sqrt(1.5)*(END-START))
            prior = max(float(r["combined"]) for r in earlier
                        if r["model"] == model and float(r["mu"]) == mu)
            history = CubicSpline(n, thermal)
            a, b = [prior+resolved(history, ratio, pieces) for pieces in (8, 16)]
            if not (b <= a+1e-15 and a-b < 1e-6 and a <= full+prior+1e-15):
                raise ArithmeticError("Time-resolved comparison failed")
            rows.append(dict(model=model, mu=mu, intervals=count, density=thermal[-1],
                             direct=AMPLITUDE*ratio*thermal[-1], dust=dust,
                             dust_error=abs(zero[-1]-dust), feedback=bound["feedback"],
                             all_species=full, combined=full+prior, resolved8=a, resolved16=b))
        error = abs(rows[-1]["combined"]-rows[-2]["combined"])
        print(model, mu, "drift", error, "dust error", rows[-1]["dust_error"],
              "combined", rows[-1]["combined"], flush=True)
        if not (error < 1e-6 and abs(rows[-1]["resolved16"]-rows[-2]["resolved16"]) < 1e-6 and rows[-1]["dust_error"] < 1e-5):
            raise ArithmeticError("Unresolved double-deflection refinement")
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    with (Path(__file__).resolve().parents[1]/"data/thermal-pair-feedback.csv").open() as stream:
        earlier = list(csv.DictReader(stream))
    results = [r for model in ("vacuum", "lapse") for r in calculate(args.binary.resolve(), model, earlier)]
    with args.output.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=results[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(results)
