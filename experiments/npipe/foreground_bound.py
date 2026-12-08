"""Bound the PR4 common-sky residual for every registered power-law foreground."""
import argparse
import json
from math import exp, factorial, sqrt
from pathlib import Path

import numpy as np
from scipy.linalg import solve_triangular

from experiments.npipe.temperature_contrast import TemperatureContrast


def bounds(test):
    n = len(test.ell)
    t = np.log(test.ell/1500.)
    center = .5*(t[0]+t[-1])
    half_width = .5*(t[-1]-t[0])
    if center > 0:
        raise ValueError("The registered exponential envelope requires a nonpositive center")
    u = (t-center)/half_width
    y = solve_triangular(test.factor, test.measured, lower=True)
    inverse = solve_triangular(test.factor, np.eye(n), lower=True)
    norm_transfer = np.linalg.norm(inverse, "fro")*sqrt(n)
    # All three powers lie near one weighted polynomial space. Their signed
    # sum has at most 50*(1+1+2) in total absolute amplitude before calibration.
    amplitude = 200/.97**2
    vander = np.polynomial.chebyshev.chebvander(u, 20)*np.exp(2.5*t[:, None])
    design = solve_triangular(test.factor, vander, lower=True)
    rows = []
    for degree in (8, 10, 12, 16, 20):
        basis = design[:, :degree+1]
        q, _ = np.linalg.qr(basis, mode="reduced")
        residual = y-q@(q.T@y)
        coefficients, _, rank, singular = np.linalg.lstsq(basis, y, rcond=None)
        if rank != degree+1:
            raise ValueError("Rank deficient contrast projection")
        np.testing.assert_allclose(residual, y-basis@coefficients, atol=1e-8, rtol=0.)
        # exp(s*c + 2.5*(t-c)) times the Taylor remainder of
        # exp((s-2.5)*(t-c)). Bound each exponential prefactor on the domain.
        power_error = exp(5*half_width)*(2.5*half_width)**(degree+1)/factorial(degree+1)
        norm_error = norm_transfer*amplitude*power_error
        lower_q = max(0., np.linalg.norm(residual)-norm_error)**2
        rows.append(dict(degree=degree, Q_span=float(residual@residual),
                         whitened_error=norm_error, lower_Q=lower_q,
                         condition=singular[0]/singular[-1]))
    best = max(rows, key=lambda row: row["lower_Q"])
    return dict(rows=rows, transfer=norm_transfer, lower_Q=best["lower_Q"],
                lower_Z=(best["lower_Q"]-n)/sqrt(2*n), threshold=n+3*sqrt(2*n))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cache", type=Path)
    args = parser.parse_args()
    print(json.dumps(bounds(TemperatureContrast(args.cache)), indent=2))
