"""Replay the KiDS-1000 coordinate, covariance and synthetic angular checks.

The caller supplies the release archive and two KCAP calibration tables. Only
coordinates and covariance are accessed from the scientific FITS file.
"""
import argparse
import hashlib
import io
import itertools
import json
import tarfile
from pathlib import Path

import numpy as np
from astropy.io import fits
from scipy.integrate import quad
from scipy.special import j0, roots_legendre


ARCHIVE_SHA = "97729199aeb23238767921f58f36341317aa5251beab99e2575eb35fe78c7bb3"
FITS_SHA = "a10bfb74664ff484aec4287e2e915d32cf2380a746e55e6bcf869361c80179c9"
ROOTS_SHA = "f6df9d5e16f46a31845f5761876be25740f05fce46660bddabcb7c42e253d0ac"
NORMS_SHA = "d5cf4161dc2c0e0a3715b69ec0145112fb2707557e04771889debfa2a9541379"
ARCMIN = np.pi / 10800


def verified(data, digest):
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(f"Input differs from pinned SHA-256 {digest}")
    return data


def selected_covariance(archive):
    """Read the published covariance and verify the complete mode ordering."""
    blob = verified(archive.read_bytes(), ARCHIVE_SHA)
    with tarfile.open(fileobj=io.BytesIO(blob)) as tar:
        member, = [m for m in tar.getmembers() if "/data_fits/cosebis_" in m.name
                   and m.name.endswith(".fits") and m.isfile()]
        native = verified(tar.extractfile(member).read(), FITS_SHA)
    with fits.open(io.BytesIO(native)) as hdus:
        table = hdus["En"].data
        cov = hdus["COVMAT"]
        if (cov.header["NAME_0"], cov.header["STRT_0"]) != ("En", 0):
            raise ValueError("Covariance block does not identify the En rows")
        # The release's keep_ang_En tests ANG, which is the integer mode here.
        mode = table["ANGBIN"]
        if not np.array_equal(mode, table["ANG"]):
            raise ValueError("The ANG column no longer matches the mode labels")
        keep = np.flatnonzero((0.5 < mode) & (mode < 5.5))
        coordinates = list(zip(table["BIN1"][keep], table["BIN2"][keep], mode[keep]))
        expected = [(i, j, n) for i, j in itertools.combinations_with_replacement(range(1, 6), 2)
                    for n in range(1, 6)]
        if coordinates != expected or cov.data.shape != (len(table), len(table)):
            raise ValueError("Vector ordering or covariance shape differs from the native release")
        matrix = cov.data[np.ix_(keep, keep)]
        diagonal = np.diag(matrix)
        if not np.isfinite(matrix).all() or np.min(diagonal) <= 0:
            raise ValueError("Nonfinite covariance or nonpositive variance")
        corr = matrix / np.sqrt(diagonal[:, None] * diagonal[None, :])
        asymmetry = np.max(np.abs(corr - corr.T))
        if asymmetry >= 1e-10:
            raise ValueError("Covariance exceeds the registered symmetry tolerance")
        factor = np.linalg.cholesky((corr + corr.T) / 2)
        report = dict(native_rows=len(table), selected_rows=len(keep),
                    zero_based_start_rows=keep[::5].tolist(), max_asymmetry=float(asymmetry),
                    smallest_cholesky_diagonal=float(np.diag(factor).min()),
                    redshift_rows=hdus["NZ_SOURCE"].header["NAXIS2"])
        return matrix.copy(), report


def covariance_report(archive):
    return selected_covariance(archive)[1]


def integration_nodes(count, low, high):
    nodes, weights = roots_legendre(count)
    return (low + high + (high - low) * nodes) / 2, weights * (high - low) / 2


def angular_tests(roots_path, norms_path):
    root_rows = [list(map(float, line.split())) for line in
                 verified(roots_path.read_bytes(), ROOTS_SHA).decode().splitlines() if line.strip()]
    norms = np.loadtxt(io.BytesIO(verified(norms_path.read_bytes(), NORMS_SHA)))
    lo, hi, width = np.array([0.5, 300.0, 10.0]) * ARCMIN
    reports = []
    for n in range(1, 6):
        mode_id, *roots = root_rows[n - 1]
        if mode_id != n or norms[n - 1, 0] != n or len(roots) != n + 1:
            raise ValueError("Mode numbers or polynomial degrees differ")
        norm = norms[n - 1, 1]

        def weight(theta):
            return norm * np.prod(
                np.log(np.asarray(theta)[..., None] / lo) - roots, axis=-1)

        def signal(theta):
            return theta * weight(theta) * np.exp(-0.5 * (theta / width)**2)

        options = dict(points=lo * np.exp(roots), epsabs=1e-18, epsrel=2e-12)
        angular = quad(signal, lo, hi, **options)[0]
        absolute_norm = quad(lambda theta: abs(signal(theta)), lo, hi, **options)[0]

        # u = s ell. Integrate the finite-interval Hankel window first, then
        # integrate the normalized Gaussian power. Both grids double together.
        harmonic_values = []
        for resolution in (256, 512):
            theta, wt = integration_nodes(resolution, lo, hi)
            u, wu = integration_nodes(resolution, 0, 12)
            window = j0(np.outer(u / width, theta)) @ (wt * theta * weight(theta))
            harmonic_values.append(float((wu * u * np.exp(-u**2 / 2)) @ window))
        coarse, fine = harmonic_values
        # |J0| <= 1 and integral_12^infty u exp(-u²/2) du = exp(-72).
        tail = np.exp(-72) * quad(lambda theta: theta * abs(weight(theta)), lo, hi, **options)[0]
        error = max(abs(fine - angular) + tail, abs(fine - coarse) + tail) / absolute_norm
        reports.append(dict(mode=n, angular=float(angular), harmonic=fine,
                            absolute_norm=float(absolute_norm), normalized_error=float(error)))
    return reports


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for argument in ("archive", "roots", "normalizations"):
        parser.add_argument(argument, type=Path)
    inputs = parser.parse_args()
    checks = angular_tests(inputs.roots, inputs.normalizations)
    print(json.dumps(dict(covariance=covariance_report(inputs.archive), filters=checks), indent=2))
    if not all(row["normalized_error"] < 1e-5 for row in checks):
        raise SystemExit("Angular response failed its registered tolerance")
