"""Quadratic rest-density from one incoming neutrino wave and one applied force."""
import argparse
import csv
from pathlib import Path

import numpy as np
from scipy.integrate import cumulative_simpson, simpson, solve_ivp
from scipy.interpolate import CubicSpline, PchipInterpolator
from scipy.special import eval_legendre, expit, j0 as cylindrical_j0, roots_legendre, spherical_jn

from experiments.incoming_thermal_neutrino_source import MODES, trajectories
from experiments.restricted_primary_entropy import nominal_inputs


START, END = -np.log(4.), -np.log(1.25)
AMPLITUDE = .2


def launch(track, k, mass, fraction, radial, nqtime, order, flight):
    tau, a, phi, psi, photon, theta, _, _, baryon, cdm = track.T
    final_density = CubicSpline(np.log(a), fraction*baryon+(1-fraction)*cdm)(END)
    t3 = PchipInterpolator(np.log(a), tau)(START)
    t = np.geomspace(tau[0], t3, nqtime+1)
    scale = np.exp(PchipInterpolator(tau, np.log(a))(t))
    metric = CubicSpline(tau, np.column_stack((phi, psi))/final_density)
    speed = radial / np.hypot(radial, mass*scale[:, None])
    travel = cumulative_simpson(speed, axis=0, x=t, initial=0)
    x = np.maximum(0., k*(travel[-1]-travel))
    slope = -radial*expit(radial)
    potential = k*metric(t)[:, 1, None]/speed
    phidot = metric(t, 1)[:, 0, None]
    temperature = photon[0]/(4*final_density)
    dipole = theta[0]/(k*final_density)

    def moment(ell, phase):
        bessel = spherical_jn(ell, phase)
        derivative = spherical_jn(ell, phase, derivative=True)
        initial = temperature*bessel[0]+dipole*derivative[0]
        sources = simpson(phidot*bessel+potential*derivative, x=t, axis=0)
        return -slope*(initial+sources)

    moments = np.stack([moment(ell, x) for ell in range(order+1)])
    # This second route integrates the early history directly to the final
    # free-flight phase. Only late propagation uses nonrelativistic speeds.
    free = moment(0, x + k*radial*flight/mass)
    return moments, free, CubicSpline(np.log(a), psi/final_density)


def projected(moments, measure, argument, orientation):
    result = np.zeros(len(orientation))
    for ell, h in enumerate(moments):
        weights = ((-1)**ell)*(2*ell+1)*measure*h
        result += eval_legendre(ell, orientation)*(spherical_jn(ell, argument) @ weights)
    return result


def angular_projection(moments, measure, arg, orientation):
    # Independently integrate over the incoming polar angle; the azimuthal
    # average of the transverse part of the free-flight phase is a cylinder J0.
    mu, weight = roots_legendre(96)
    h = sum(((-1j)**ell)*(2*ell+1)*eval_legendre(ell, mu)[:, None]*v
            for ell, v in enumerate(moments))
    values = []
    for x, cosine in zip(arg, orientation):
        longitudinal = mu[:, None]*x*cosine
        transverse = np.sqrt(1-mu[:, None]**2)*x*np.sqrt(max(0., 1-cosine*cosine))
        kernel = np.exp(-1j*longitudinal)*cylindrical_j0(transverse)
        values.append((weight @ (h*kernel) @ measure).real/2)
    return np.array(values)


def mixed_density(modes, n, clock, radial, mass, measure, mu, direct=False):
    out = np.zeros_like(n)
    for end in range(1, len(n)):
        if direct and end+1 != len(n):
            continue
        s = clock[:end+1]
        delay = s[-1]-s
        value = np.zeros_like(s)
        for i, (moments, _, _) in enumerate(modes):
            incoming, force = MODES[i], MODES[1-i]
            potential = modes[1-i][2]
            # K=(p+q)(sf-s) + k_in(s-si): components along/across k_in.
            parallel = incoming*s[-1] + mu*force*delay
            perpendicular = np.sqrt(1-mu*mu)*force*delay
            norm = np.hypot(parallel, perpendicular)
            arg, orientation = norm[:, None]*radial/mass, parallel/norm
            project = angular_projection if direct else projected
            number = project(moments, measure, arg, orientation)
            value -= .5*(force**2+incoming*force*mu)*delay*number*potential(n[:end+1])*np.exp(2*n[:end+1])
        out[end] = simpson(value, x=s)
    return out


def readout(binary, model, inspect_source=None):
    mass, bg, tracks = trajectories(binary, model, 40, 48, include_cold=True)
    params = nominal_inputs(model)
    omega_cb = params["omega_b"]+params["omega_cdm"]
    fraction = params["omega_b"]/omega_cb
    cold0 = omega_cb*(100/299792.458)**2
    rows = []
    for size, nt, late, maxell in ((64, 1024, 32, 12), (128, 2048, 64, 24)):
        q, w = roots_legendre(size)
        q = 20*(1+q)
        weights = 20*w*q*q*expit(-q)
        weights /= sum(weights)
        n = np.linspace(START, END, late+1)
        # Convert d ln a to superconformal time ds=d ln a/(a² H).
        # A denser auxiliary grid avoids startup error in the time map.
        ntimes = np.linspace(START, END, 1025)
        ds = np.exp(-2*ntimes-bg(ntimes)[:, 0])
        clock = cumulative_simpson(ds, x=ntimes, initial=0)[::1024//late]
        rho_rest = np.exp(bg(END)[1])/(weights @ np.hypot(1., q/(mass*np.exp(END))))
        ratio = rho_rest*np.exp(3*END)/cold0
        modes = [launch(track, k, mass, fraction, q, nt, maxell, clock[-1])
                 for k, track in zip(MODES, tracks)]
        for order in ((12,) if maxell == 12 else (12,24)):
            selected = [(h[:order+1], free, pot) for h, free, pot in modes]
            free_error = max(abs(projected(h, weights, (q*clock[-1]*k/mass)[None, :],
                                               np.ones(1))[0]-weights @ free)
                             for k, (h, free, _) in zip(MODES, selected))
            if size == 64:
                for null_modes in ([(0*h, free, pot) for h, free, pot in selected],
                                   [(h, free, lambda x: np.zeros_like(x)) for h, free, pot in selected]):
                    if np.any(mixed_density(null_modes, n[:3], clock[:3], q, mass, weights, 0)):
                        raise ArithmeticError("Nonzero null response")
            for mu in (-.5, 0., .5):
                density = mixed_density(selected, n, clock, q, mass, weights, mu)
                source = CubicSpline(n, density)
                if inspect_source is not None:
                    inspect_source(source, bg, cold0, ratio)
                def rhs(x, state):
                    g = 1.5*cold0*np.exp(-3*x-2*bg(x)[0])
                    return [state[1], -(2+bg(x, 1)[0])*state[1]+g*(state[0]+ratio*source(x))]
                sol = solve_ivp(rhs, (START, END), [0.,0.], method="DOP853",
                                max_step=.025, rtol=1e-11, atol=1e-15)
                if not sol.success:
                    raise ArithmeticError(sol.message)
                direct, cold = AMPLITUDE*ratio*density[-1], AMPLITUDE*sol.y[0,-1]
                angular = None
                if order == 24 and mu == 0:
                    polar = mixed_density(selected, n, clock, q, mass, weights, mu, direct=True)
                    angular = AMPLITUDE*ratio*abs(polar[-1]-density[-1])
                rows.append(dict(model=model, radial=size, early_intervals=nt, late_intervals=late,
                                 order=order, mu=mu, rest_mass_ratio=ratio, direct=direct, cold=cold,
                                 absolute_sum=abs(direct)+abs(cold), free_memory_error=free_error,
                                 angular_check=angular))
    for mu in (-.5, 0., .5):
        rough, truncated, fine = [r for r in rows if r["mu"] == mu]
        drift = max(abs(a[key]-b[key]) for a, b in ((rough, truncated), (truncated, fine), (rough, fine))
                    for key in ("direct", "cold", "absolute_sum"))
        check = max(drift, fine["angular_check"] or 0.)
        print(model, mu, "maximum source refinement", drift, "angular check", fine["angular_check"],
              "PASS" if check < 1e-6 else "UNRESOLVED", "omission fraction", fine["absolute_sum"],
              "below allowance", fine["absolute_sum"] < .00025, flush=True)
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("output", type=Path)
    opts = parser.parse_args()
    rows = []
    for model in ("vacuum", "lapse"):
        rows.extend(readout(opts.binary.resolve(), model))
    with opts.output.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
