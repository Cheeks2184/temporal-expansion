"""Fit the registered common proposal for the Mantz nuisance integral."""
import argparse
import json
import platform
from pathlib import Path

import numpy as np
import scipy
from scipy.special import logsumexp, ndtri
from scipy.stats import qmc

from .restricted_cluster_geometry import MANIFEST
from .cluster_shared_integral import (
    ClusterIntegrand, DEPLETIONS, SHARED, WIDTHS, priors, transform,
)


def fit_proposal(release):
    seed, power, spacing = 4109, 10, 0.001
    unit = qmc.Sobol(len(SHARED), scramble=True, seed=seed).random_base2(power)
    normal = ndtri(unit)
    if not np.isfinite(normal).all():
        raise ArithmeticError("Pilot includes a unit-cube endpoint")
    samples = transform(unit, priors(release))
    columns = []
    names = []
    # Build one geometry at a time. Each sensitivity gets equal total weight
    # regardless of its evidence normalization or endpoint likelihood scale.
    for endpoint in ("vacuum", "induced"):
        integrand = ClusterIntegrand.build(release, endpoint, spacing)
        logs = np.array([integrand.log_values(point) for point in samples])
        for i, depletion in enumerate(DEPLETIONS):
            for j, width in enumerate(WIDTHS):
                column = logs[:, i, j]
                total = logsumexp(column)
                if not np.isfinite(total):
                    raise ArithmeticError(f"Invalid pilot column {endpoint}, {i}, {j}")
                columns.append(np.exp(column - total))
                names.append((endpoint, depletion, width))
        del integrand

    weights = np.mean(columns, axis=0)
    mean = weights @ normal
    centered = normal - mean
    covariance = (centered.T * weights) @ centered
    scale = 1.5 * (0.8 * covariance + 0.2 * np.eye(len(SHARED)))
    np.linalg.cholesky(scale)

    def concentration(w):
        return dict(effective_points=float(1 / (w @ w)), largest_weight=float(w.max()))

    return dict(
        release_revision=json.loads(MANIFEST.read_text())["revision"], parameters=SHARED, pilot_seed=seed,
        pilot_points=len(unit), density_spacing=spacing, normal_fraction=0.25,
        student_df=5, student_location=mean.tolist(), student_scale=scale.tolist(),
        pooled=concentration(weights),
        columns=[dict(endpoint=n[0], depletion=n[1], log_half_width=n[2], **concentration(w))
                 for n, w in zip(names, columns)],
        software=dict(python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__),
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("release", type=Path)
    args = parser.parse_args()
    print(json.dumps(fit_proposal(args.release), indent=2, allow_nan=False))
