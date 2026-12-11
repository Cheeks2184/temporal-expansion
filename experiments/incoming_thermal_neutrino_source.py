"""Full and homogeneous-restart comoving sources of a thermal massive neutrino."""
import argparse
import csv
from pathlib import Path
from tempfile import TemporaryDirectory

from camb import bbn
import numpy as np
from scipy.integrate import cumulative_simpson, simpson
from scipy.interpolate import CubicSpline, PchipInterpolator
from scipy.special import expit, roots_legendre, spherical_jn

from experiments.class_columns import class_columns
from experiments.primordial_growth import run_class
from experiments.restricted_primary_entropy import nominal_inputs


MODES = (.005, .02)
REDSHIFTS = (3., 2., 1., .5, .25)


def trajectories(binary, model, nq, ell, *, include_cold=False, modes=MODES):
    params = nominal_inputs(model)
    params["YHe"] = bbn.get_predictor("PArthENoPE_880.2_standard.dat").Y_He(params["omega_b"], .002)
    mass = params["m_ncdm"]/(params["T_cmb"]*params["T_ncdm"]*1.3806504e-23/1.602176487e-19)
    with TemporaryDirectory(prefix="te-incoming-thermal-") as tmp:
        root = Path(tmp)
        params.update(root=root/"mode_", output="dTk", gauge="synchronous", ic="ad",
                      get_perturbations_in_current_gauge="no", k_output_values=",".join(map(str, modes)),
                      ncdm_quadrature_strategy=1, ncdm_N_momentum_bins=nq, l_max_ncdm=ell,
                      ncdm_fluid_approximation=3, start_large_k_at_tau_h_over_tau_k=.002,
                      start_small_k_at_tau_c_over_tau_h=.000025,
                      tol_perturbations_integration=2e-8, helium_fullreio_width=.4)
        params.update({"P_k_max_1/Mpc": .0001, "write background": "yes"})
        run_class(binary, tmp, params)
        z, h, rho, pressure = class_columns(next(root.glob("*background.dat")),
            ["z", "H [1/Mpc]", "(.)rho_ncdm[0]", "(.)p_ncdm[0]"])
        background = CubicSpline(-np.log1p(z), np.log(np.array([h, rho, pressure]).T))
        results = []
        for i, k in enumerate(modes):
            path, = root.glob(f"*perturbations_k{i}_s.dat")
            with path.open() as stream:
                reported = float(stream.readline().split("=")[1].split()[0])
                if not np.isclose(reported, k, rtol=5e-6, atol=0.):
                    raise ValueError(f"Requested {k}, received {reported}")
            names = ["tau [Mpc]", "a", "phi", "psi", "delta_g", "theta_g",
                     "delta_ncdm[0]", "theta_ncdm[0]"]
            if include_cold:
                names.extend(["delta_b", "delta_cdm"])
            data = class_columns(path, names).T
            if not np.all(np.isfinite(data)) or np.any(np.diff(data[:, 0]) < 0):
                raise ValueError("Invalid native perturbation trajectory")
            data = data[np.r_[np.diff(data[:, 0]) > 0, True]]
            results.append(data)
    return mass, background, results


def reconstruct(data, background, mass, k, z, count, intervals):
    tau, a, phi, psi, photon, theta_g, delta, theta = data.T
    n = -np.log1p(z)
    tau_of_n = PchipInterpolator(np.log(a), tau)
    end, restart = tau_of_n(n), tau_of_n(-np.log(4.))
    if k*tau[0] >= .01 or a[0]*mass >= .01 or end > tau[-1]:
        raise ValueError(f"Launch kτ={k*tau[0]}, am/T={a[0]*mass}, endpoint {end} of {tau[-1]}")
    # Match the restart exactly at an interval boundary. Each history acts on
    # the same final momentum and free flight distance, including earlier memory.
    early = np.geomspace(tau[0], restart, intervals+1)
    late = np.linspace(restart, end, intervals+1) if z < 3 else np.array([restart])
    t = np.r_[early, late[1:]]
    scale = np.exp(PchipInterpolator(tau, np.log(a))(t))
    metric = CubicSpline(tau, np.stack([phi, psi], axis=1))
    phidot = metric(t, 1)[:, 0]
    potential = metric(t)[:, 1]
    q, radial = roots_legendre(count)
    q, radial = 20*(q+1), 20*radial
    f = expit(-q)
    slope = -q*(1-f)
    energy = np.hypot(q, scale[:, None]*mass)
    speed = q/energy
    # Integrate on each side separately to avoid a Simpson stencil spanning
    # the discontinuous change in time-step at the restart.
    travel = cumulative_simpson(speed[:intervals+1], x=early, axis=0, initial=0)
    if late.size > 1:
        post = cumulative_simpson(speed[intervals:], x=late, axis=0, initial=0)
        travel = np.concatenate((travel, travel[-1]+post[1:]))
    phase = np.maximum(0., k*(travel[-1]-travel))
    j0, j1 = spherical_jn(0, phase), spherical_jn(1, phase)
    dj1 = spherical_jn(1, phase, derivative=True)
    # The distribution multipoles are defined by (-i)^ell(2ell+1) P_ell.
    # At a relativistic regular launch Θ0=δγ/4, Θ1=θγ/(3k).
    monopole = -slope*(photon[0]*j0[0]/4-theta_g[0]*j1[0]/k)
    dipole = -slope*(photon[0]*j1[0]/4+theta_g[0]*dj1[0]/k)
    force = k*potential[:, None]/speed
    h = phidot[:, None]
    integrands = [slope*(force*j1-h*j0), slope*(-force*dj1-h*j1)]
    incoming = np.array([monopole, dipole]) + np.array([
        simpson(term[:intervals+1], x=early, axis=0) for term in integrands])
    driven = np.zeros_like(incoming) if late.size == 1 else np.array([
        simpson(term[intervals:], x=late, axis=0) for term in integrands])

    hubble, rho, pressure = np.exp(background(n))
    a_end = np.exp(n)
    measure = radial*q*q*f
    normal = measure @ energy[-1]
    weyl = k*k*sum(metric(end))/2
    factor = -1.5*a_end**2*rho/weyl
    momentum = 3*a_end*hubble/k
    def project(pair):
        return (factor*(measure*energy[-1]) @ pair[0]/normal,
                factor*momentum*(measure*q) @ pair[1]/normal)

    inc_d, inc_v = project(incoming)
    post_d, post_v = project(driven)
    native_d, native_theta = CubicSpline(tau, np.stack([delta, theta], axis=1))(end)
    native_v = factor*momentum*(1+pressure/rho)*native_theta/k
    return dict(incoming_density=inc_d, incoming_velocity=inc_v, driven_density=post_d,
                driven_velocity=post_v, incoming=inc_d+inc_v, driven=post_d+post_v,
                native_density=factor*native_d, native_velocity=native_v,
                native=factor*native_d+native_v, launch_k_tau=k*tau[0])


def main(binary, output):
    rows = []
    for model in ("vacuum", "lapse"):
        levels = []
        for nq, ell in ((24, 24), (40, 48)):
            mass, background, tracks = trajectories(binary, model, nq, ell)
            level = {}
            for k, track in zip(MODES, tracks):
                for z in REDSHIFTS:
                    fine = reconstruct(track, background, mass, k, z, 128, 2048)
                    coarse = reconstruct(track, background, mass, k, z, 64, 1024)
                    drift = max(abs(fine[key]-coarse[key]) for key in ("incoming", "driven"))
                    drift = max(drift, abs((fine["incoming"]+fine["driven"])-
                                           (coarse["incoming"]+coarse["driven"])))
                    level[k, z] = dict(**fine, quadrature_drift=drift,
                                       closure=fine["incoming"]+fine["driven"]-fine["native"])
            levels.append(level)
        for (k, z), fine in levels[1].items():
            coarse = levels[0][k, z]
            drift = max(abs(fine[key]-coarse[key]) for key in ("native", "incoming", "driven"))
            rows.append(dict(model=model, k=k, z=z, **fine, coarse_closure=coarse["closure"],
                             coarse_quadrature_drift=coarse["quadrature_drift"], hierarchy_drift=drift))
        selected = [row for row in rows if row["model"] == model]
        numerical = max(abs(row[field]) for row in selected for field in (
            "closure", "coarse_closure", "quadrature_drift", "coarse_quadrature_drift", "hierarchy_drift"))
        later = [row for row in selected if row["z"] < 3.]
        misses = sum(abs(row["incoming"]) >= .00025 for row in later)
        print(model, "maximum numerical discrepancy", numerical,
              "PASS" if numerical < 1e-5 else "UNRESOLVED",
              "homogeneous omissions above allowance", misses, "of", len(later))
    with output.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("output", type=Path)
    options = parser.parse_args()
    main(options.binary.resolve(), options.output)
