"""Signed superposition of incoming, double-force and cold-driven thermal terms."""
import argparse
import csv
from pathlib import Path

import numpy as np
from scipy.integrate import cumulative_simpson, simpson, solve_ivp
from scipy.interpolate import CubicSpline
from scipy.special import expit, roots_legendre

from experiments.correlated_neutrino_cold_pair import (
    AMPLITUDE, END, START, MODES, launch, mixed_density, nominal_inputs, trajectories,
)
from experiments.thermal_double_deflection import ordered


def cold_pair(n, growth, gravity, drag, mu, growing):
    p, q = MODES
    f2 = 5/7+.5*mu*(p/q+q/p)+2*mu**2/7
    def currents(t):
        a, b = [d(t) for d in growth]
        v, w = [d(t, 1) for d in growth]
        advection = ((1+mu*q/p)*v*b+(1+mu*p/q)*w*a)/2
        shear = mu*(p/q+q/p+2*mu)*v*w/2
        return advection, shear, a*b, v*b+w*a
    j, _, product, derivative = currents(START)
    initial = [f2*product, f2*derivative-j] if growing else [0., -j]
    def rhs(t, state):
        advect, shear, _, _ = currents(t)
        return [state[1]+advect, gravity(t)*state[0]-drag(t)*state[1]+shear]
    sol = solve_ivp(rhs, (START, END), initial, t_eval=n, method="DOP853",
                    max_step=.01, rtol=1e-10, atol=1e-14)
    if not sol.success:
        raise ArithmeticError(sol.message)
    return sol.y[0]


def response(n, s, coefficient, ratio, chi, drivers, seed):
    # The two direct inputs are already multiplied by the thermal rest fraction.
    # Treat their summed source and the ordinary seed as a fourth independent solve.
    direct = np.column_stack((drivers, np.zeros(len(n)), drivers.sum(axis=1)))
    external = np.column_stack((np.zeros_like(drivers), seed, seed))
    result = direct.copy()
    one_way = drivers[:,0].copy()
    for j in range(1, len(n)):
        sl = slice(0, j+1)
        delay = s[j]-s[sl]
        kernel = coefficient[sl]*delay
        hot = ratio*chi(delay)
        terms = (1+hot[:,None])*result[sl]+hot[:,None]*external[sl]
        result[j] += simpson(kernel[:,None]*terms, x=n[sl], axis=0)
        one_way[j] += simpson(kernel*one_way[sl], x=n[sl])
    return AMPLITUDE*result[-1], AMPLITUDE*one_way[-1]


def calculate(binary, model, old, double):
    mass, bg, tracks = trajectories(binary, model, 40, 48, include_cold=True)
    params = nominal_inputs(model)
    omega = params["omega_b"]+params["omega_cdm"]
    fb = params["omega_b"]/omega
    cold0 = omega*(100/299792.458)**2
    growth = []
    for track in tracks:
        t = np.log(track[:,1])
        d = fb*track[:,8]+(1-fb)*track[:,9]
        growth.append(CubicSpline(t, d/CubicSpline(t,d)(END)))
    def gravity(t):
        return 1.5*cold0*np.exp(-3*t-2*bg(t)[...,0])
    def drag(t):
        return 2+bg(t,1)[0]
    dense = np.linspace(START, END, 1025)
    clock = cumulative_simpson(np.exp(-2*dense-bg(dense)[:,0]), x=dense, initial=0)
    rows = []
    for count in (32, 64):
        n, s = dense[::1024//count], clock[::1024//count]
        q, w = roots_legendre(2*count)
        q = 20*(1+q)
        weights = w*q*q*expit(-q)
        weights /= weights.sum()
        rest = np.exp(bg(END)[1])/(weights @ np.hypot(1., q/(mass*np.exp(END))))
        ratio = rest*np.exp(3*END)/cold0
        modes = [launch(track, k, mass, fb, q, count*32, count*3//8, s[-1])
                 for k, track in zip(MODES, tracks)]
        forces = np.array([m[2](n) for m in modes])*np.exp(-bg(n)[:,0])
        coefficient = gravity(n)*np.exp(2*n+bg(n)[:,0])
        for mu in (-.5, 0., .5):
            incoming = mixed_density(modes, n, s, q, mass, weights, mu)
            def chi(b):
                return np.sinc(b[:,None]*q/(mass*np.pi)) @ weights
            driven, dust = ordered(n, s, forces, mu, chi).T
            k = np.sqrt(sum(x*x for x in MODES)+2*mu*np.prod(MODES))
            drivers = ratio*np.column_stack((incoming, driven))
            previous, = [r for r in old if r["model"]==model and float(r["mu"])==mu
                         and int(r["late_intervals"])==count and int(r["order"])==count*3//8]
            limit, = [r for r in double if r["model"]==model and float(r["mu"])==mu
                      and int(r["intervals"])==count]
            for growing in (True, False):
                seed = cold_pair(n, growth, gravity, drag, mu, growing)
                final, control = response(n, s, coefficient, ratio, lambda d: chi(k*d), drivers, seed)
                discrepancy = abs(final[:3].sum()-final[3])
                check = max(abs(control-float(previous["direct"])-float(previous["cold"])),
                            AMPLITUDE*abs(dust[-1]-float(limit["dust"])))
                if not (discrepancy < 1e-10 and (count < 64 or check < 1e-6)):
                    raise ArithmeticError("Thermal source control failed")
                rows.append(dict(model=model, count=count, mu=mu, growing=growing, seed=seed[-1],
                                 incoming=final[0], driven=final[1], induced=final[2],
                                 total=final[3], superposition=discrepancy, control=check))
    for rough, fine in zip(rows[:6], rows[6:], strict=True):
        if not max(abs(rough[k]-fine[k]) for k in ("incoming","driven","induced","total")) < 1e-6:
            raise ArithmeticError("Thermal response did not converge")
        print(model, fine["mu"], fine["growing"], fine["total"])
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("output", type=Path)
    opts = parser.parse_args()
    def read(name):
        with (Path(__file__).resolve().parents[1]/"data"/name).open() as stream:
            return list(csv.DictReader(stream))
    old = read("correlated-neutrino-cold-pair.csv")
    double = read("thermal-double-deflection.csv")
    rows = [r for model in ("vacuum","lapse") for r in calculate(opts.binary.resolve(), model, old, double)]
    with opts.output.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
