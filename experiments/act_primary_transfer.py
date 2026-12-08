"""Score the measured ACT DR6 CMB-only spectra at fixed cosmological coordinates."""
import argparse
from contextlib import redirect_stdout
from hashlib import file_digest
import json
from pathlib import Path
import sys

import numpy as np
from numpy.polynomial import Polynomial
from scipy.linalg import cholesky, solve_triangular
import sacc


MEASURED_FITS = "c887dc9178d81f5e5e0ce76eca0cd3c9f089056630ab78a1cc4bb28ff8751c29"


def load_measurement(path):
    with path.open("rb") as stream:
        if file_digest(stream, "sha256").hexdigest() != MEASURED_FITS:
            raise ValueError("Expected the ACT DR6.02 measured CMB-only v1.0 release")
    # SACC 2.4 prints its legacy row-order warning to stdout. Preserve the
    # diagnostic on stderr and leave stdout usable as the experiment JSON.
    with redirect_stdout(sys.stderr):
        product = sacc.Sacc.load_fits(str(path))
    rows = []
    windows = []
    for pol, kind in (("tt", "cl_00"), ("te", "cl_0e"), ("ee", "cl_ee")):
        for tracers in product.get_tracer_combinations(kind):
            centers, _, indices = product.get_ell_cl(kind, *tracers, return_ind=True)
            selected = indices[(centers >= 600) & (centers <= 6500)]
            if len(selected):
                window = product.get_bandpower_windows(selected)
                ell = np.asarray(window.values, dtype=int)
                if not np.array_equal(ell, window.values) or np.any(ell < 0):
                    raise ValueError("Invalid window multipoles")
                # SACC keeps zero-padded columns through ell 8501. Exact
                # zero columns do not sample a prediction at that multipole.
                active = np.any(window.weight != 0., axis=1)
                windows.append((pol, ell[active], window.weight[active, :].T))
                rows.extend(selected)
    if not rows or len(set(rows)) != len(rows):
        raise ValueError("Invalid measured band selection")
    # FITS stores big-endian doubles. Supply native-order values to LAPACK.
    covariance = np.asarray(product.covariance.covmat[np.ix_(rows, rows)], dtype=np.float64)
    return windows, np.asarray(product.mean[rows], dtype=np.float64), cholesky(covariance, lower=True)


def profile(data, signals):
    """Profile u=A^-2 analytically and check every stationary branch in v=P^-1."""
    gram = signals.T @ signals
    b = Polynomial(signals.T @ data)
    c = Polynomial([sum(gram[i,j] for i in range(3) for j in range(3) if i+j == k)
                    for k in range(5)])
    bounds_u = (1/1.5**2, 1/.5**2)
    bounds_v = (1/1.1, 1/.9)
    points = list(bounds_v)
    # Interior stationary points of b²/c, both clipped branches, and switches.
    polynomials = [2*b.deriv()*c-b*c.deriv()]
    for u in bounds_u:
        polynomials.extend((u*c.deriv()-2*b.deriv(), b-u*c))
    for polynomial in polynomials:
        for root in polynomial.roots():
            if abs(root.imag) < 1e-8 and bounds_v[0] <= root.real <= bounds_v[1]:
                points.append(root.real)
    solutions = []
    for v in points:
        template = signals @ np.array([1., v, v*v])
        u = np.clip(template @ data/(template @ template), *bounds_u)
        residual = data-u*template
        solutions.append((float(residual @ residual), float(1/np.sqrt(u)), float(1/v)))
    return min(solutions)


def run(measured, directory, precisions=("nominal", "refined")):
    windows, data, chol = load_measurement(measured)
    white = solve_triangular(chol, data, lower=True)
    results = {}
    for precision in precisions:
        results[precision] = {}
        for model in ("vacuum", "lapse", "cpl"):
            columns = np.zeros((len(data), 3))
            start = 0
            with np.load(directory/f"{precision}-{model}.npz") as sky:
                for pol, ell, window in windows:
                    band = window @ sky[pol][ell]
                    columns[start:start+len(band), pol.count("e")] = band
                    start += len(band)
            signals = solve_triangular(chol, columns, lower=True)
            unit = white-signals.sum(axis=1)
            q, gain, polarization = profile(white, signals)
            nu = len(data)-2
            results[precision][model] = dict(unit=float(unit@unit), profiled=q, A=gain,
                                             P=polarization, scatter=(q-nu)/(2*nu)**.5)
    return dict(fits_sha256=MEASURED_FITS, bands=len(data), results=results)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("measured", type=Path)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--precision", nargs="+", choices=("nominal", "refined"),
                        default=("nominal", "refined"))
    args = parser.parse_args()
    print(json.dumps(run(args.measured, args.directory, args.precision), indent=2))
