"""Blinded finite-band KiDS gravitational shear from two CLASS Weyl transfers."""

import argparse
import io
import json
import re
from pathlib import Path
from statistics import NormalDist
from tempfile import TemporaryDirectory

import numpy as np
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import CubicSpline, PchipInterpolator, RectBivariateSpline
from scipy.linalg import solve_triangular

from experiments import kids_response as release
from experiments import kids_tomography as survey
from experiments.kids_finite_band_vector import filter_tables, harmonic_filter
from experiments.primordial_growth import class_inputs, run_class
from experiments.restricted_primary_entropy import restricted_inputs


def model_inputs(name):
    if name == "rolling":
        return restricted_inputs()
    path = Path(__file__).resolve().parents[1] / "data/induced-primary-fits.json"
    raw = release.verified(path.read_bytes(), "7ae8ed8ad8eb5ea3c0c4bf51be48c2296ab97185c49b539f477a675f0082c7f7")
    h, ob, oc, loga, tilt, tau, _ = json.loads(raw)["sets"]["nominal"]["models"]["vacuum"]["params"]
    params = class_inputs("vacuum")
    params.update(h=h, omega_b=ob, omega_cdm=oc, A_s=np.exp(loga)*1e-10, n_s=tilt, tau_reio=tau)
    return params


def class_columns(path, names):
    with path.open() as stream:
        for line in stream:
            if not line.startswith("#"):
                break
            fields = re.findall(r'(\d+):(.+?)(?=\s+\d+:|\s*$)', line)
            if fields:
                indices = {title.strip(): int(index) - 1 for index, title in fields}
                return np.loadtxt(path, usecols=[indices[name] for name in names], unpack=True)
    raise ValueError(f"Missing CLASS column labels in {path}")


def transfer_grid(binary, params, zmax, fine):
    # CLASS stores metric potentials per unit primordial curvature perturbation.
    redshifts = np.linspace(0, zmax, 65 if fine else 33)
    with TemporaryDirectory(prefix="te-weyl-band-") as tmp:
        scratch = Path(tmp)
        inputs = dict(params, output="dTk", root=scratch / "weyl", gauge="synchronous",
                      z_pk=",".join(f"{z:.10f}" for z in redshifts))
        inputs.update({"P_k_max_1/Mpc": 0.13, "write background": "yes",
                       "k_per_decade_for_pk": 100 if fine else 50,
                       "k_per_decade_for_bao": 140 if fine else 80,
                       "tol_perturbations_integration": 1e-6})
        run_class(binary, tmp, inputs)
        background, = scratch.glob("*background.dat")
        zbg, distance = class_columns(background, ("z", "comov. dist."))
        # Printed distances at very early epochs can coincide. Only invert the source range.
        local = zbg <= zmax + 1
        zbg, distance = zbg[local], distance[local]
        chi = PchipInterpolator(zbg[::-1], distance[::-1], extrapolate=False)
        z_of_chi = PchipInterpolator(distance[::-1], zbg[::-1], extrapolate=False)
        curves = []
        for index in range(1, len(redshifts) + 1):
            path, = scratch.glob(f"*_z{index}_tk.dat")
            kh, phi, psi = class_columns(path, ("k (h/Mpc)", "phi", "psi"))
            if index == 1:
                grid = kh * params["h"]
            elif not np.array_equal(grid, kh * params["h"]):
                raise ValueError("CLASS wave grid changed between epochs")
            curves.append(phi + psi)
    return chi, z_of_chi, grid, redshifts, RectBivariateSpline(redshifts, np.log(grid), curves)


def shear(transfer, params, sources, shifts, filters, fine):
    chi, z_of_chi, k_grid, plane_z, metric = transfer
    nodes, hist = sources
    z = np.linspace(0, nodes[-1], 2049 if fine else 1025)
    radii = chi(z)
    density = np.array([np.nan_to_num(CubicSpline(nodes, h, extrapolate=False)(z + shift))
                        for h, shift in zip(hist, shifts)])
    density /= np.trapezoid(density, z)[:, None]

    def tail(f):
        return -cumulative_trapezoid(f[:, ::-1], z[::-1], axis=1, initial=0)[:, ::-1]

    # Queries start at chi >= 205 Mpc. The chi=0 cell never enters their tails.
    efficiency = tail(density) - radii * tail(np.divide(density, radii, out=np.zeros_like(density),
                                                         where=radii > 0))
    efficiencies = CubicSpline(radii, efficiency, axis=1, extrapolate=False)
    ell, window = filters
    keep = ell >= 20
    ell, window = ell[keep], window[keep]
    if ell[0] != 20 or ell[-1] != 400:
        raise ValueError("Angular endpoints changed")
    unit, weights = release.integration_nodes(192 if fine else 96, 0, 1)
    correlations = np.zeros((len(ell), len(survey.PAIRS)))
    for index, nu in enumerate(ell + 0.5):
        lower = nu / 0.1
        width = radii[-1] - lower
        if width <= 0:
            continue
        r = lower + width * unit
        lens_z, k = z_of_chi(r), nu / r
        if (k.min() < k_grid[0] or k.max() > min(0.1, k_grid[-1])
                or lens_z.min() < plane_z[0] or lens_z.max() > plane_z[-1]):
            raise ValueError("Query outside the physical or numerical band")
        primordial = (2*np.pi**2 * params["A_s"] / k**3
                      * (k / params["k_pivot"])**(params["n_s"] - 1))
        power = primordial * metric.ev(lens_z, np.log(k))**2
        kernel = width * weights * power * nu**4 / (4 * r**4)
        g = efficiencies(r)
        correlations[index] = [kernel @ (g[i] * g[j]) for i, j in survey.PAIRS]
    # Integrate each physical pair with each of the five released filters.
    values = correlations[:, :, None] * window[:, None, :] * (ell / (2*np.pi))[:, None, None]
    return np.trapezoid(values, ell, axis=0).ravel()


def compare(binary, archive, calibration, roots, norms):
    sources = survey.sources(archive)
    bias_cov = np.loadtxt(io.BytesIO(release.verified(calibration.read_bytes(), survey.CALIBRATION_SHA)))
    shifts = np.linalg.cholesky(bias_cov) @ survey.CENTERS
    cov, _ = release.selected_covariance(archive)
    chol = np.linalg.cholesky((cov + cov.T) / 2)
    tables = filter_tables(roots, norms)
    vectors = {}
    for fine in (False, True):
        filters = harmonic_filter(400, 512 if fine else 256, 0.5 if fine else 1, *tables)
        for name in ("vacuum", "rolling"):
            params = model_inputs(name)
            transfer = transfer_grid(binary, params, sources[0][-1], fine)
            vector = shear(transfer, params, sources, shifts, filters, fine)
            if not np.all(np.isfinite(vector)) or vector.shape != (75,):
                raise ArithmeticError("Invalid shear vector")
            vectors[fine, name] = solve_triangular(chol, vector, lower=True)
        delta = vectors[fine, "rolling"] - vectors[fine, "vacuum"]
        norm = np.linalg.norm(delta)
        power = NormalDist().cdf(norm - NormalDist().inv_cdf(0.95))
        print(f"fine={fine} distance={norm:.9g} Gaussian power={power:.9g}")
    for name in ("vacuum", "rolling"):
        change = np.linalg.norm(vectors[True, name] - vectors[False, name])
        print(name, "refinement", change)
        if change >= 0.03:
            raise ArithmeticError("Registered vector refinement failed")
    distances = [np.linalg.norm(vectors[f, "rolling"] - vectors[f, "vacuum"]) for f in (False, True)]
    if abs(distances[1] - distances[0]) >= 0.03:
        raise ArithmeticError("Registered distance refinement failed")
    identical = shear(transfer, params, sources, shifts, filters, True)
    if np.any(solve_triangular(chol, identical, lower=True) != vectors[True, "rolling"]):
        raise ArithmeticError("Identical model replay changed the vector")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("binary", "archive", "calibration", "roots", "norms"):
        parser.add_argument(arg, type=Path)
    args = parser.parse_args()
    compare(args.binary.resolve(), args.archive, args.calibration, args.roots, args.norms)
