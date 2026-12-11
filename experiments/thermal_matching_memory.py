"""Restart the cold-seeded thermal response with selected angular moments."""
import argparse
import csv
from pathlib import Path

import numpy as np
from scipy.integrate import cumulative_simpson, simpson
from scipy.interpolate import CubicSpline
from scipy.special import expit, roots_legendre, spherical_jn

from experiments.thermal_cold_seed import AMPLITUDE, END, START, MODES, nominal_inputs, trajectories


def matching(n, s, strength, seed, ratio, k, mass, q, weights):
    half = len(n)//2
    pre, post = slice(0, half+1), slice(half, None)
    scale = k*q/mass
    def chi(delay):
        return np.sinc(delay[:, None]*scale/np.pi) @ weights

    # Carry the total correction before matching, including the cold feedback.
    y = np.zeros(half+1)
    for j in range(1, half+1):
        sl = slice(0, j+1)
        delay = s[j]-s[sl]
        y[j] = simpson(strength[sl]*delay*(y[sl]+ratio*chi(delay)*(seed[sl]+y[sl])), x=n[sl])
    before, after = s[half]-s[pre], s[post]-s[half]
    source = strength[pre]*(seed[pre]+y)
    cold = simpson(strength[pre]*y*(before+after[:,None]), x=n[pre], axis=1)
    exact = np.array([simpson(source*(before+d)*chi(before+d), x=n[pre]) for d in after])
    memory = {"full": exact, "drop": np.zeros_like(exact)}
    partial = np.zeros_like(exact)
    # Integrate the radial derivative of the unperturbed distribution at each
    # kick. At restart each Legendre coefficient carries its full radial shape.
    derivative = -mass*expit(q)*weights/k
    for ell in range(13):
        incident = spherical_jn(ell, before[:,None]*scale, derivative=True)
        multipole = simpson(source[:,None]*incident, x=n[pre], axis=0)
        outgoing = spherical_jn(ell, after[:,None]*scale)
        partial += (-1)**ell*(2*ell+1)*(outgoing @ (derivative*multipole))
        if ell in (0, 1, 2, 3, 6, 12):
            memory[str(ell)] = partial.copy()
    match = AMPLITUDE*ratio*abs(memory["0"][0]-exact[0])
    z = cold[:,None]+ratio*np.column_stack(list(memory.values()))
    for j in range(1, half+1):
        sl = slice(0, j+1)
        delay = after[j]-after[sl]
        integrand = z[sl]+ratio*chi(delay)[:,None]*(seed[post][sl,None]+z[sl])
        z[j] += simpson((strength[post][sl]*delay)[:,None]*integrand, x=n[post][sl], axis=0)
    return match, dict(zip(memory, AMPLITUDE*z[-1], strict=True))


def calculate(binary, model, original):
    mass, bg, tracks = trajectories(binary, model, 40, 48, include_cold=True)
    params = nominal_inputs(model)
    omega = params["omega_b"]+params["omega_cdm"]
    fb = params["omega_b"]/omega
    cold0 = omega*(100/299792.458)**2
    growth = []
    for track in tracks:
        t = np.log(track[:,1])
        density = fb*track[:,8]+(1-fb)*track[:,9]
        growth.append(CubicSpline(t, density/CubicSpline(t,density)(END)))
    dense = np.linspace(START, END, 1025)
    clock = cumulative_simpson(np.exp(-2*dense-bg(dense)[:,0]), x=dense, initial=0)
    p, short = MODES
    rows = []
    for mu in (-.5, 0., .5):
        k = np.sqrt(p*p+short*short+2*p*short*mu)
        f2 = 5/7+.5*mu*(p/short+short/p)+2*mu**2/7
        for count in (64,128):
            n, s = dense[::1024//count], clock[::1024//count]
            strength = 1.5*cold0*np.exp(-n-bg(n)[:,0])
            q, w = roots_legendre(count)
            q = 20*(1+q)
            weights = w*q*q*expit(-q)
            weights /= weights.sum()
            rest = np.exp(bg(END)[1])/(weights @ np.hypot(1., q/(mass*np.exp(END))))
            ratio = rest*np.exp(3*END)/cold0
            seed = f2*growth[0](n)*growth[1](n)
            match, results = matching(n, s, strength, seed, ratio, k, mass, q, weights)
            reference, = [float(r["response"]) for r in original if r["model"]==model
                          and float(r["mu"])==mu and int(r["panels"])==count]
            if not max(abs(results["full"]-reference), abs(results["12"]-results["full"]), match)<1e-7:
                raise ArithmeticError("Memory control failed")
            rows.append(dict(model=model, mu=mu, panels=count, match=match, reference=reference, **results))
        print(model, mu, results)
        if not max(abs(rows[-1][key]-rows[-2][key]) for key in results) < 1e-6:
            raise ArithmeticError("Grid test failed")
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    with (Path(__file__).resolve().parents[1]/"data/thermal-cold-seed.csv").open() as stream:
        reference = list(csv.DictReader(stream))
    rows = [r for m in ("vacuum","lapse") for r in calculate(args.binary.resolve(), m, reference)]
    with args.output.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
