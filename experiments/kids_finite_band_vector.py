"""Blinded finite-band nonlinear KiDS theory vectors in the survey covariance."""

import argparse
import io
from pathlib import Path

import camb
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.linalg import solve_triangular
from scipy.special import j0

from experiments import kids_response as release
from experiments import kids_tomography as tomography

CUTS = (0.3, 1.0, 5.0)


def cosmology(zmax, transfer_kmax):
    params = camb.CAMBparams()
    params.set_cosmology(H0=70, ombh2=0.022, omch2=0.125, mnu=0, omk=0, TCMB=2.7255)
    params.InitPower.set_params(As=2.1e-9, ns=0.965, pivot_scalar=0.05)
    params.WantCls = False
    params.NonLinearModel.set_params(halofit_version="takahashi")
    params.set_matter_power(redshifts=np.linspace(zmax, 0, 64), kmax=transfer_kmax, nonlinear=True)
    result = camb.get_results(params)
    spectrum = result.get_matter_power_interpolator(nonlinear=True, hubble_units=False,
                                                    k_hunit=False)
    return result, spectrum


def angular_spectra(nodes, hist, shifts, result, spectrum, nell, nz, ell_max, cuts=CUTS):
    z = np.linspace(0, nodes[-1], nz + 1)
    z[0] = 0.0001
    chi = result.comoving_radial_distance(z)
    dz_dr = result.hubble_parameter(z) / 299792.458
    ell = np.geomspace(1, ell_max, nell + 1)
    k = (ell[:, None] + 0.5) / chi
    valid = k <= max(cuts)
    if k[valid].min() < spectrum.kmin or k[valid].max() > spectrum.kmax:
        raise ValueError("Requested wavenumber outside power grid")
    if z[0] < spectrum.zmin or z[-1] > spectrum.zmax:
        raise ValueError("Requested redshift outside power grid")
    pk = np.zeros_like(k)
    pk[valid] = spectrum.P(np.broadcast_to(z, k.shape)[valid], k[valid], grid=False)
    return ell, [tomography.independent_projection(
        z, nodes, hist, shifts, True, chi, dz_dr, np.where(k <= cut, pk, 0)
    ) for cut in cuts]


def harmonic_filter(ell_max, order, spacing, roots, norms):
    lo, hi = np.array([0.5, 300]) * release.ARCMIN
    theta, dtheta = release.integration_nodes(order, lo, hi)
    angular_weights = []
    for n, (row, norm) in enumerate(zip(roots, norms), 1):
        if row[0] != n or len(row) != n + 2 or norm[0] != n:
            raise ValueError("Wrong angular filter polynomial")
        poly = np.prod(np.log(theta[:, None] / lo) - row[1:], axis=1)
        angular_weights.append(dtheta * theta * norm[1] * poly)
    coefficients = np.array(angular_weights).T
    ell = np.linspace(1, ell_max, int(np.ceil((ell_max - 1) / spacing)) + 1)
    window = np.empty((len(ell), 5))
    # Chunk the Bessel array so the largest grid fits comfortably in host RAM.
    for start in range(0, len(ell), 128):
        block = slice(start, start + 128)
        window[block] = j0(ell[block, None] * theta) @ coefficients
    return ell, window


def vectors(spectra, filters, cuts=CUTS):
    ell, windows = filters
    support, powers = spectra
    weights = windows * (ell / (2 * np.pi))[:, None]
    weights[[0, -1]] *= 0.5
    values = []
    for cut, power in zip(cuts, powers):
        dense = CubicSpline(np.log(support), power, axis=1)(np.log(ell))
        dense[:, ell > cut * (support[-1] / max(cuts)) - 0.5] = 0
        values.append((dense @ weights * (ell[1] - ell[0])).ravel())
    return np.array(values)


def filter_tables(root_path, norm_path):
    root_rows = release.verified(root_path.read_bytes(), release.ROOTS_SHA).decode().splitlines()
    roots = [np.fromstring(line, sep=" ") for line in root_rows if line.strip()][:5]
    norms = np.loadtxt(io.BytesIO(release.verified(norm_path.read_bytes(), release.NORMS_SHA)))[:5]
    if len(roots) != 5 or len(norms) != 5:
        raise ValueError("Expected five filter modes")
    return roots, norms


def run(archive, calibration, root_path, norm_path, output, transfer_kmax):
    nodes, hist = tomography.sources(archive)
    calibration_bytes = release.verified(calibration.read_bytes(), tomography.CALIBRATION_SHA)
    shifts = np.linalg.cholesky(np.loadtxt(io.BytesIO(calibration_bytes))) @ tomography.CENTERS
    matrix, _ = release.selected_covariance(archive)
    chol = np.linalg.cholesky((matrix + matrix.T) / 2)

    def distance(a, b):
        return np.linalg.norm(solve_triangular(chol, a - b, lower=True))

    roots, norms = filter_tables(root_path, norm_path)

    result, spectrum = cosmology(nodes[-1], transfer_kmax)
    ell_max = 5 * result.comoving_radial_distance(nodes[-1])
    fine_filter = harmonic_filter(ell_max, 2048, 1, roots, norms)
    fine_spectra = angular_spectra(nodes, hist, shifts, result, spectrum, 1024, 480, ell_max)
    fine = vectors(fine_spectra, fine_filter)
    coordinates = [(i + 1, j + 1, n) for i, j in tomography.PAIRS for n in range(1, 6)]
    np.savetxt(output, np.column_stack((coordinates, fine.T)), fmt=["%d"]*3 + ["%.16e"]*3,
               header="bin1 bin2 mode   E(k<=0.3/Mpc)   E(k<=1/Mpc)   E(k<=5/Mpc)")
    converged = True
    for tag, alternate in (
        ("radial", vectors(angular_spectra(nodes, hist, shifts, result, spectrum,
                                            1024, 240, ell_max), fine_filter)),
        ("angular spectrum", vectors(angular_spectra(nodes, hist, shifts, result, spectrum,
                                                      512, 480, ell_max), fine_filter)),
        ("filter", vectors(fine_spectra, harmonic_filter(ell_max, 1024, 2, roots, norms))),
    ):
        distances = [distance(a, b) for a, b in zip(alternate, fine)]
        passed = max(distances) < 0.1
        print(tag, [float(value) for value in distances], "pass" if passed else "fail")
        converged &= passed
    print("cutoff distances from 5/Mpc", [distance(v, fine[-1]) for v in fine[:-1]])
    print("maximum multipole", ell_max)
    if not converged:
        raise ArithmeticError("A registered refinement exceeded its covariance budget")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("archive", "calibration", "roots", "norms", "output"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--transfer-kmax", type=float, default=20.0)
    args = parser.parse_args()
    run(args.archive, args.calibration, args.roots, args.norms, args.output, args.transfer_kmax)
