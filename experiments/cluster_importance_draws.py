"""Draw and verify the frozen common importance proposal without opening cluster likelihoods."""
import argparse
import hashlib
import json
import math
from pathlib import Path

import numpy as np
from scipy.linalg import solve_triangular
from scipy.special import gammaln, log_ndtr, ndtri_exp
from scipy.stats import multivariate_normal, multivariate_t

from .cluster_shared_integral import SHARED, priors

PROPOSAL = Path(__file__).resolve().parents[1] / 'data' / 'cluster-importance-pilot.json'
PROPOSAL_SHA = 'aaf6f6e83afdebae2929d505189d852a44083e1344ff481a7dcfa509df0c0911'


def read_proposal():
    raw = PROPOSAL.read_bytes()
    if hashlib.sha256(raw).hexdigest() != PROPOSAL_SHA:
        raise ValueError('The proposal differs from the frozen pilot')
    proposal = json.loads(raw)
    if tuple(proposal['parameters']) != SHARED:
        raise ValueError('The pilot has a different parameter order')
    return proposal


def draw_replicate(proposal, seed):
    """Return normal coordinates and ordinary log(prior/proposal) for one paired replicate."""
    rng = np.random.Generator(np.random.PCG64(seed))
    count, dimension = 2048, len(SHARED)
    fraction, df = proposal['normal_fraction'], proposal['student_df']
    location = np.asarray(proposal['student_location'])
    chol = np.linalg.cholesky(proposal['student_scale'])
    student = rng.random(count) >= fraction
    z = rng.standard_normal((count, dimension))
    divisor = np.sqrt(rng.chisquare(df, count) / df)
    z[student] = location + (z[student] @ chol.T) / divisor[student, None]

    # Evaluate both densities on every point, whatever component generated it.
    standardized = solve_triangular(chol, (z-location).T, lower=True)
    radius2 = np.sum(standardized**2, axis=0)
    student_log = (gammaln((df+dimension)/2) - gammaln(df/2)
                   - dimension/2*math.log(df*math.pi) - np.log(chol.diagonal()).sum()
                   - (df+dimension)/2*np.log1p(radius2/df))
    normal_log = -(dimension*math.log(2*math.pi) + np.sum(z*z, axis=1))/2
    # The ratio form avoids subtracting two nearly equal large negative logs.
    log_weights = -np.logaddexp(math.log(fraction),
                                math.log1p(-fraction) + student_log-normal_log)
    return z, log_weights


def physical_coordinates(z, distributions):
    """Transform both tails directly, including draws whose ordinary CDF rounds to one."""
    log_u, log_v = log_ndtr(z), log_ndtr(-z)
    physical = np.empty_like(z)
    for i, (low, high, gaussian) in enumerate(distributions):
        if gaussian is None:
            lower = low + (high-low)*np.exp(log_u[:, i])
            upper = high - (high-low)*np.exp(log_v[:, i])
            physical[:, i] = np.where(z[:, i] <= 0, lower, upper)
            continue

        # Mix endpoint CDFs or survival functions before inverse-normal
        # evaluation. The two expressions are complements analytically.
        a, b = gaussian.args
        log_left = np.logaddexp(log_ndtr(a)+log_v[:, i], log_ndtr(b)+log_u[:, i])
        log_right = np.logaddexp(log_ndtr(-a)+log_v[:, i], log_ndtr(-b)+log_u[:, i])
        standard = np.where(log_left < log_right, ndtri_exp(log_left), -ndtri_exp(log_right))
        physical[:, i] = np.clip(gaussian.kwds['loc'] + gaussian.kwds['scale']*standard, low, high)
    return physical


def controls(release):
    proposal = read_proposal()
    distributions = priors(release)
    normal = multivariate_normal(np.zeros(len(SHARED)), np.eye(len(SHARED)))
    student = multivariate_t(proposal['student_location'], proposal['student_scale'],
                             df=proposal['student_df'])
    fraction = proposal['normal_fraction']
    estimates = []
    endpoints = np.zeros((len(SHARED), 2), dtype=int)
    max_tail_error = max_weight_error = max_log_weight = 0.
    min_log_weight = math.inf
    max_edge_distance = 0.
    for seed in range(5110, 5126):
        z, logw = draw_replicate(proposal, seed)
        lp = normal.logpdf(z)
        reference = lp - np.logaddexp(math.log(fraction)+lp, math.log1p(-fraction)+student.logpdf(z))
        if not np.isfinite(logw).all() or not np.isfinite(reference).all():
            raise ArithmeticError('Nonfinite log importance ratio')
        max_weight_error = max(max_weight_error, float(np.max(abs(logw-reference))))
        max_log_weight = max(max_log_weight, float(logw.max()))
        min_log_weight = min(min_log_weight, float(logw.min()))
        values = physical_coordinates(z, distributions)
        for i, (low, high, gaussian) in enumerate(distributions):
            x = values[:, i]
            if not np.all((low <= x) & (x <= high)):
                raise ArithmeticError(f'Invalid physical {SHARED[i]}')
            left, right = x == low, x == high
            endpoints[i] += [left.sum(), right.sum()]
            if gaussian is None:
                # If an endpoint rounded, calculate its actual physical distance
                # from that endpoint from the smaller tail, before addition.
                offsets = np.r_[(high-low)*np.exp(log_ndtr(z[left, i])),
                                (high-low)*np.exp(log_ndtr(-z[right, i]))]
                if len(offsets):
                    max_edge_distance = max(max_edge_distance, float(offsets.max()))
                continue
            interior = np.minimum(x-low, high-x) >= 1e-8*(high-low)
            zz, xx = z[interior, i], x[interior]
            recovered = np.where(zz < 0, gaussian.logcdf(xx), gaussian.logsf(xx))
            err = np.max(abs(recovered - log_ndtr(-abs(zz))))
            if not np.isfinite(err):
                raise ArithmeticError(f'Invalid bounded Gaussian tail for {SHARED[i]}')
            max_tail_error = max(max_tail_error, float(err))
            # A correctly rounded Gaussian bound lies in the half-ulp interval
            # at the endpoint. Use a full inward ulp as a conservative check.
            for mask, edge, toward in ((left, low, high), (right, high, low)):
                if mask.any():
                    inward = np.nextafter(edge, toward)
                    tail = gaussian.logcdf(inward) if toward == high else gaussian.logsf(inward)
                    if np.any(log_ndtr(-abs(z[mask, i])) > tail):
                        raise ArithmeticError(f'Premature endpoint rounding for {SHARED[i]}')

        weights = np.exp(logw)
        moments = np.column_stack((weights, weights*np.mean(z*z, axis=1)))
        estimates.append([moments[:n].mean(axis=0) for n in (1024, 2048)])
    if max_weight_error >= 1e-9 or max_log_weight > math.log(4) + 1e-14:
        raise ArithmeticError('Frozen proposal density check failed')
    if max_tail_error > 1e-6:
        raise ArithmeticError('Bounded Gaussian log-tail round trip failed')
    estimates = np.array(estimates)
    return dict(draws=16*2048, max_log_weight_error=max_weight_error,
                max_gaussian_log_tail_error=max_tail_error,
                min_log_weight=min_log_weight, max_log_weight=max_log_weight,
                endpoint_counts=dict(zip(SHARED, endpoints.tolist())),
                max_rounded_uniform_distance=max_edge_distance,
                moments=estimates.mean(axis=0).tolist(),
                replicate_standard_errors=(estimates.std(axis=0, ddof=1)/4).tolist())


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('release', type=Path)
    args = parser.parse_args()
    print(json.dumps(controls(args.release), indent=2, allow_nan=False))
