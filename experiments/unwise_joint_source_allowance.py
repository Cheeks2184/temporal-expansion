"""Blinded cross-spectrum covariance allowance for off-grid power errors."""
import argparse
import csv
import hashlib
from itertools import product
import json
from pathlib import Path
import warnings

from astropy.io import fits
import numpy as np
from scipy.integrate import IntegrationWarning, quad
from scipy.interpolate import interp1d, PchipInterpolator
from scipy.linalg import solve_triangular
from scipy.special import roots_legendre

from experiments.unwise_angular_support import MANIFEST, WINDOW, interpolation_knots, interpolation_response
from experiments.unwise_projected_error import cosmology


SAMPLES = ("blue", "green")
# The hash-checked official prior files declare uniform b and Gaussian s.
PRIORS = {"blue": ((.5, 3.9), .455, .0455), "green": ((.7, 4.2), .653, .0653)}


def check_files(root, manifest):
    for name, digest in json.loads(manifest.read_text()).items():
        with (root/name).open("rb") as stream:
            if hashlib.file_digest(stream, "sha256").hexdigest() != digest:
                raise ValueError(f"Release input changed: {name}")


def density_function(root, sample, kind):
    z, distribution = np.loadtxt(root/f"unWISE_{sample}_{kind}.txt", unpack=True)
    curve = interp1d(z, distribution, bounds_error=False, fill_value=0.)
    # Use the published normalization call; the tabulated interpolation is linear.
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", IntegrationWarning)
        norm = quad(curve, min(z), max(z), limit=1000)[0]
    return lambda x: curve(x)/norm


def components(root, nz=65, density=50, prescription=None):
    check_files(root, MANIFEST)
    state, powers = cosmology(nz, density, prescription)
    star = state.conformal_time(0)-state.tau_maxvis
    grid = np.linspace(0, 3., 12001)
    distances = state.comoving_radial_distance(grid)
    return project(root, grid, distances, state.h_of_z(grid), star, powers,
                   state if prescription is not None else None)


def project(root, grid, distances, expansion, star, powers, nonlinear_state=None):
    """Shared geometry and signed band windows for both Boltzmann solvers."""
    iz = PchipInterpolator(distances, grid)
    hubble = PchipInterpolator(grid, expansion)
    edge = distances[-1]
    u, w = roots_legendre(512)
    r, weight = (u+1)*edge/2, w*edge/2
    z = iz(r)
    rs = r[:, None] + (edge-r[:, None])*(u+1)/2
    zs = iz(rs)
    window = np.load(root/WINDOW, allow_pickle=True).item()["kg"]["bandwindow"]
    ell = np.arange(window.shape[1])
    pixel = fits.getdata(root/"pixel_window_n2048.fits")["TEMPERATURE"][ell]
    knots = interpolation_knots(ell)
    k = (knots[:, None]+.5)/r
    keep = k <= 10
    zz = np.broadcast_to(z, k.shape)
    off = (zz < .25) | (k < .005) | (k > .2)
    pcw, pww = [np.zeros_like(k) for _ in powers]
    for target, power in zip((pcw, pww), powers):
        if k[keep].min() < power.kmin or k[keep].max() > power.kmax:
            raise ValueError("Reference power does not cover release quadrature")
        target[keep] = power.P(zz[keep], k[keep], grid=False)
    if nonlinear_state is not None:
        # Apply the same total-matter boost to each signed reference spectrum.
        linear, nonlinear = [nonlinear_state.get_matter_power_interpolator(
            nonlinear=flag, hubble_units=False, k_hunit=False) for flag in (False, True)]
        boost = nonlinear.P(zz[keep], k[keep], grid=False)/linear.P(zz[keep], k[keep], grid=False)
        if not np.all(np.isfinite(boost) & (boost > 0)):
            raise ArithmeticError("Invalid matter power ratio")
        pcw[keep] *= boost
        pww[keep] *= boost
    ref = list(csv.DictReader(MANIFEST.with_name("unwise-projected-error.csv").open()))
    rows = []
    for sample in SAMPLES:
        clustering = density_function(root, sample, "xcorr_bdndz")(z)*hubble(z)
        clustering /= weight @ clustering
        pop = density_function(root, sample, "xmatch_dndz")(zs)
        efficiency = (((1-r[:, None]/rs)*hubble(zs)*pop) @ w)*(edge-r)/2
        prefactor = -(1-r/star)*weight/r
        pieces = (prefactor*clustering*pcw, prefactor*(-r*efficiency)*pww)
        transfer = np.loadtxt(root/f"transfer_unWISExACT-DR6_{sample}_baseline.dat")[:, 2]
        for b in range(1, 8):
            response = interpolation_response(ell, window[b]*transfer[b]*pixel, knots)
            for name, integrand in zip(("density", "magnification"), pieces):
                total = response @ integrand.sum(axis=1)
                signed = response @ (integrand*off).sum(axis=1)
                bound = abs(response) @ (abs(integrand)*off).sum(axis=1)
                lo = 52+50*(b-1)
                baseline = next(t for t in ref if (t["sample"], t["component"], int(t["ell_lo"]))
                                == (sample, name, lo))
                rows.append(dict(sample=sample, ell_lo=lo, component=name, total=total,
                                 signed_off=signed, abs_off=bound,
                                 continuous_norm_difference=bound/float(baseline["l_out"])-1))
    return rows


def covariance(root):
    blocks = []
    # Within each release block the first 59 entries are galaxy autos and
    # the remaining 59 are cross bands. Marginalize by taking the submatrix.
    indices = 59+np.arange(1, 8)
    for label in ("blue", "green", "blueXgreen"):
        raw = np.loadtxt(root/f"covmat_Clgg+Clkg_unWISExACT-DR6_{label}_baseline.dat")
        if raw.shape != (118, 118):
            raise ValueError("Unexpected release covariance shape")
        blocks.append(raw[np.ix_(indices, indices)])
    blue, green, cross = blocks
    matrix = np.block([[blue, cross], [cross.T, green]])/((400-14-2)/(400-1))
    asym = np.max(abs(matrix-matrix.T))/np.max(abs(matrix))
    if asym > 1e-10 or np.linalg.eigvalsh(matrix).min() <= 0.:
        raise ValueError(f"Invalid covariance; relative asymmetry {asym}")
    return matrix


def project_box(rows, matrix):
    signed = np.array([x["signed_off"] for x in rows]).reshape(2, 7, 2)
    off = np.array([x["abs_off"] for x in rows]).reshape(2, 7, 2)
    corners, scale = [], []
    for sample in SAMPLES:
        bias, slope, sigma = PRIORS[sample]
        mag = 5*(slope+1.96*sigma*np.array([-1, 1]))-2
        corners.append(list(product(bias, mag)))
        scale.append([max(bias), max(abs(mag))])
    box = (off*np.array(scale)[:, None, :]).sum(axis=2).ravel()
    vertices = np.array(list(product((-1., 1.), repeat=len(box))))*box
    witnesses = []
    for pair in product(*corners):
        for sign in product((-1., 1.), repeat=2):
            witnesses.append((signed*(np.array(pair)*sign)[:, None, :]).sum(axis=2).ravel())
    def max_norm(vectors):
        whitened = solve_triangular(np.linalg.cholesky(matrix), np.asarray(vectors).T, lower=True)
        peak = np.linalg.norm(whitened, axis=0).max()
        inv = np.linalg.inv(matrix)
        other = np.sqrt(np.einsum("ij,jk,ik->i", vectors, inv, vectors)).max()
        if abs(other/peak-1.) >= 1e-8:
            raise ArithmeticError("Inconsistent covariance norm")
        return peak
    upper, lower = max_norm(vertices), max_norm(witnesses)
    if lower > upper:
        raise ArithmeticError("Witness outside enclosing box")
    return upper, lower


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kernels", type=Path)
    parser.add_argument("joint_aux", type=Path)
    parser.add_argument("output", type=Path)
    opts = parser.parse_args()
    check_files(opts.joint_aux, MANIFEST.with_name("unwise-joint-source-inputs.json"))
    rows = components(opts.kernels)
    upper, lower = project_box(rows, covariance(opts.joint_aux))
    drift = max(abs(r["continuous_norm_difference"]) for r in rows)
    for eta in (.1, 1.):
        result = "PASS" if eta*upper < .5 else "MISS" if eta*lower > .5 else "UNRESOLVED"
        print("eta", eta, "witness", eta*lower, "upper", eta*upper, result)
    print("sufficient relative tolerance", .5/upper, "max native/continuous discrepancy", drift,
          "PASS" if drift < .03 else "MISS")
    with opts.output.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
