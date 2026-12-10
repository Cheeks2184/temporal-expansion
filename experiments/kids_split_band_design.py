"""Blinded KiDS compression with within-band and finite high-k uncertainties."""

import argparse
import io
from pathlib import Path

import numpy as np
from scipy.linalg import solve_triangular
from scipy.optimize import lsq_linear

from experiments import kids_finite_band_vector as fiducial
from experiments import kids_response as release
from experiments import kids_tomography as tomography
from experiments.kids_low_band_reach import archived_table


CUTS = (0.3, np.sqrt(0.3), 1.0, np.sqrt(5.0), 5.0, 10.0)


def null_weights(signal, nuisance):
    coefficients, _, rank, singular = np.linalg.lstsq(nuisance, signal, rcond=None)
    if rank != nuisance.shape[1]:
        raise ArithmeticError(f"Unresolved nuisance directions: {singular}")
    residual = signal - nuisance @ coefficients
    response = np.linalg.norm(residual)
    if response == 0:
        raise ArithmeticError("No surviving signal direction")
    unit = residual / response
    if np.linalg.norm(nuisance.T @ unit, ord=1) > 1e-8:
        raise ArithmeticError("Failed to null the nuisance space")
    return unit, response


def budget_certificates(signal, nuisance, allowance=0.25):
    # At fixed box radius, bounded least squares gives a dual residual.
    # Its normalized direction is a primal witness as soon as its bias is small enough.
    dual_fit = np.linalg.lstsq(nuisance, signal, rcond=None)[0]
    left, right = 0.0, np.linalg.norm(dual_fit, ord=np.inf)
    unit, lower = null_weights(signal, nuisance)
    upper = lower + allowance * right
    for _ in range(64):
        radius = (left + right) / 2
        fit = lsq_linear(nuisance, signal, bounds=(-radius, radius),
                         method="trf", tol=1e-12, max_iter=300)
        if not fit.success:
            raise ArithmeticError(fit.message)
        residual = signal - nuisance @ fit.x
        size = np.linalg.norm(residual)
        unit = residual / size
        upper = min(upper, size + allowance * np.max(abs(fit.x)))
        if np.linalg.norm(nuisance.T @ unit, ord=1) <= allowance:
            lower = max(lower, float(unit @ signal))
            right = radius
        else:
            left = radius
    if upper < lower - 1e-12 or upper - lower >= 1e-4:
        raise ArithmeticError(f"Unresolved primal-dual interval {lower}, {upper}")
    return lower, upper


def run(archive, calibration, root_path, norm_path, output, inspect_grid=None):
    nodes, hist = tomography.sources(archive)
    raw = release.verified(calibration.read_bytes(), tomography.CALIBRATION_SHA)
    shifts = np.linalg.cholesky(np.loadtxt(io.BytesIO(raw))) @ tomography.CENTERS
    cov, _ = release.selected_covariance(archive)
    chol = np.linalg.cholesky((cov + cov.T) / 2)
    table = archived_table()
    old = solve_triangular(chol, table[:, 3:], lower=True)
    old_unit, _ = null_weights(0.1 * old[:, 0], np.diff(old, axis=1))
    result, spectrum = fiducial.cosmology(nodes[-1], 40)
    ell_max = CUTS[-1] * result.comoving_radial_distance(nodes[-1])
    roots, norms = fiducial.filter_tables(root_path, norm_path)

    def spectra(nell, nz):
        return fiducial.angular_spectra(nodes, hist, shifts, result, spectrum,
                                        nell, nz, ell_max, cuts=CUTS)

    def filters(order, spacing):
        return fiducial.harmonic_filter(ell_max, order, spacing, roots, norms)

    def measure(powers, windows):
        cumulative = fiducial.vectors(powers, windows, CUTS).T
        white = solve_triangular(chol, cumulative, lower=True)
        nuisance = np.diff(white, axis=1)
        signal = 0.1 * white[:, 0]
        bias = np.linalg.norm(nuisance.T @ old_unit, ord=1)
        _, four = null_weights(signal, nuisance[:, :4])
        _, five = null_weights(signal, nuisance)
        lower, upper = budget_certificates(signal, nuisance)
        return cumulative, white, np.array([bias, four, five, lower, upper])

    base_power = spectra(1024, 480)
    base_window = filters(2048, 1)
    cumulative, reference, diagnostics = measure(base_power, base_window)
    np.savetxt(output, np.column_stack((table[:, :3], cumulative)),
               fmt=["%d"] * 3 + ["%.16e"] * len(CUTS),
               header="bin1 bin2 mode followed by cumulative fiducial entries at " +
               " ".join(str(cut) for cut in CUTS) + " /Mpc")
    if inspect_grid is not None:
        inspect_grid("base", reference)
    print("base: old worst bias, four-null, five-null, budget lower and upper", diagnostics)
    # A convergence failure is a retained numerical result. Report each refinement.
    def decisions(values):
        return [values[0] <= 0.25, values[1] >= 1, values[2] >= 1, values[3] >= 1, values[4] < 1]

    old_error = np.linalg.norm(reference[:, [0, 2, 4]] - old, axis=0)
    print("reference versus archive", old_error)
    passed = np.max(old_error) < 0.1
    for name in ("radial", "multipole", "window"):
        power = spectra(1024, 960) if name == "radial" else base_power
        if name == "multipole":
            power = spectra(2048, 480)
        window = filters(4096, 0.5) if name == "window" else base_window
        _, white, values = measure(power, window)
        if inspect_grid is not None:
            inspect_grid(name, white)
        errors = np.linalg.norm(white - reference, axis=0)
        archive_errors = np.linalg.norm(white[:, [0, 2, 4]] - old, axis=0)
        print(name, "cumulative differences", errors, "archive differences",
              archive_errors, "diagnostics", values)
        passed &= (max(errors) < 0.1 and max(archive_errors) < 0.1 and
                   max(abs(values - diagnostics)) < 0.05 and
                   decisions(values) == decisions(diagnostics))
    print("registered convergence and decision stability:", bool(passed))
    return bool(passed)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("archive", "calibration", "roots", "norms", "output"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    if not run(args.archive, args.calibration, args.roots, args.norms, args.output):
        raise SystemExit(1)
