"""Local primordial regular mode in finite cold waves and a Gaussian shell pair."""
import argparse
import csv
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.interpolate import CubicSpline
from scipy.special import roots_legendre

from experiments.incoming_thermal_neutrino_source import MODES, trajectories
from experiments.restricted_primary_entropy import nominal_inputs


AMPLITUDE = .2
F_LIMIT = .9+1.96*5.1
ANGLES = (-.5, 0., .5)


def ensemble(params):
    p0, k = MODES
    edge = 2**.25
    pmin, pmax = p0/edge, p0*edge
    qmin, qmax = k/edge, k*edge
    tilt, pivot = params["n_s"], params.get("k_pivot", .05)
    coefficient = 2*np.pi**2*params["A_s"]*pivot**(1-tilt)

    def power(wave):
        return coefficient*wave**(tilt-4)

    # Boundaries where |k-p| or k+p meet an edge of the short band.
    breaks = [pmin, pmax]
    for edge in (qmin, qmax):
        for crossing in (abs(k - edge), k + edge):
            if pmin < crossing < pmax:
                breaks.append(crossing)
    breaks.sort()

    def angular(order):
        x, w = roots_legendre(order)
        integral = 0.
        for lo, hi in zip(breaks, breaks[1:]):
            p = (lo+hi)/2+(hi-lo)*x/2
            m0 = np.maximum(-1., (k*k+p*p-qmax*qmax)/(2*k*p))
            m1 = np.minimum(1., (k*k+p*p-qmin*qmin)/(2*k*p))
            width = np.maximum(0., m1-m0)
            mu = m0[:, None]+width[:, None]*(1+x)/2
            q = np.sqrt(k*k+p[:, None]**2-2*k*p[:, None]*mu)
            inner = (power(q) @ w)*width/2
            integral += w @ (p*p*power(p)*inner)*(hi-lo)/2
        return integral/(4*np.pi**2)

    # The alternative integral trades polar angle for the short side q.
    # The native tilt is far from the logarithmic antiderivative at n_s=2.
    def triangle(p):
        lo, hi = max(abs(k-p),qmin), min(k+p,qmax)
        if hi <= lo:
            return 0.
        primitive = coefficient*(hi**(tilt-2)-lo**(tilt-2))/(tilt-2)
        return p*power(p)*primitive/(k*4*np.pi**2)
    exact = quad(triangle,pmin,pmax,points=breaks[1:-1],epsabs=0,epsrel=1e-12)[0]
    # Both long-short orderings contribute coherently, with a single Wick pairing.
    rms = 1.2*F_LIMIT*np.sqrt(np.array([angular(32),angular(64),exact])/power(k))
    discrepancy = max(abs(rms[1]-rms[0]),abs(rms[1]-rms[2]))
    if not np.all(np.isfinite(rms)) or discrepancy >= 1e-8:
        raise ArithmeticError("Shell integral failed its independent control")
    return rms[1], discrepancy


def calculate(binary, model):
    params = nominal_inputs(model)
    p, q = MODES
    outputs = np.sqrt(p*p+q*q+2*p*q*np.array(ANGLES))
    modes = sorted({p, q, *outputs})
    baryon_fraction = params["omega_b"] / (params["omega_b"] + params["omega_cdm"])
    transfers = []
    for bins, ell in ((24,24),(40,48)):
        _, _, tracks = trajectories(binary,model,bins,ell,include_cold=True,modes=modes)
        values = {}
        for k, track in zip(modes, tracks, strict=True):
            # The extra second-order adiabatic mode uses the linear cold transfer.
            cold = baryon_fraction * track[:, 8] + (1 - baryon_fraction) * track[:, 9]
            interpolate = CubicSpline(np.log(track[:, 1]), cold, extrapolate=False)
            values[k] = interpolate(-np.log(1.25))
            if not np.isfinite(values[k]) or values[k] == 0:
                raise ArithmeticError("Invalid cold transfer at z=0.25")
        transfers.append(values)
    t = transfers[-1]
    rms, check = ensemble(params)
    for mu, k in zip(ANGLES, outputs):
        # Multiplying two real cosines halves the coefficient of the sum wave.
        sensitivities = [abs(.6*AMPLITUDE*row[k]/(row[p]*row[q])) for row in transfers]
        drift = F_LIMIT*abs(sensitivities[1]-sensitivities[0])
        if drift >= 1e-6:
            raise ArithmeticError("Native cold transfer refinement failed")
        yield dict(model=model, mu=mu, out_k=k, T_p=t[p], T_q=t[q], T_out=t[k],
                   f_critical=.0025/sensitivities[-1], pair_fraction=F_LIMIT*sensitivities[-1],
                   pair_drift=drift, shell_rms=rms, shell_power=rms**2, shell_check=check)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary",type=Path)
    parser.add_argument("output",type=Path)
    options = parser.parse_args()
    rows = [row for model in ("vacuum","lapse") for row in calculate(options.binary.resolve(),model)]
    for r in rows:
        print(r["model"],r["mu"],"pair below allowance",r["pair_fraction"]<.0025,
              "shell below allocation",r["shell_rms"]<.00025)
    with options.output.open("w",newline="") as stream:
        writer = csv.DictWriter(stream,fieldnames=rows[0],lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
