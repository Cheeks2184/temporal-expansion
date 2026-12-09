"""Integrate the shared Mantz cluster nuisance priors at both trained geometries."""
import argparse
from dataclasses import dataclass
import json
import math
from pathlib import Path
import re

import numpy as np
from scipy.special import logsumexp
from scipy.stats import qmc, truncnorm

from .cluster_calibration_density import CalibrationDensity
from .cluster_gas_normalization import GasGeometry, marginal_loglike
from .cluster_reference_likelihood import catalog, release_reader, trained_background

# Match the parameter order in fgas.ini. Sampling the same unit cube makes
# each replicate a paired measurement across endpoints and sensitivities.
SHARED = ('U_gas_1', 'fgas_scatter', 'fgas_rslope', 'fg_Mtot_rslope', 'fg_Mscaling',
          'fg_cal', 'fg_calev', 'fg_calscat', 'fg_lenssys', 'fg_lenssysev')
DEPLETIONS = ((0.763, 0.932), (0.71, 0.87))
WIDTHS = (0., math.log(2), math.log(2)/2)


def priors(release):
    _, read = release_reader(release)
    contents = read('cosmomc/fgas.ini')
    distributions = []
    for name in SHARED:
        param = re.search(r'^param\[' + name + r'\]\s*=\s*(.*)$', contents, re.M)
        if param is None:
            raise ValueError(f'Missing parameter bounds for {name}')
        _, lower, upper, _, _ = map(float, param[1].split())
        prior = re.search(r'^prior\[' + name + r'\]\s*=\s*(.*)$', contents, re.M)
        if prior is None:
            distributions.append((lower, upper, None))
        else:
            center, sigma = map(float, prior[1].split())
            gaussian = truncnorm((lower - center)/sigma, (upper - center)/sigma,
                                 loc=center, scale=sigma)
            distributions.append((lower, upper, gaussian))
    return distributions


def transform(samples, distributions):
    values = np.empty_like(samples)
    for i, (lower, upper, gaussian) in enumerate(distributions):
        unit = samples[:, i]
        values[:, i] = lower + (upper - lower)*unit if gaussian is None else gaussian.ppf(unit)
    return values


@dataclass
class ClusterIntegrand:
    gas: GasGeometry
    lenses: list

    @classmethod
    def build(cls, release, endpoint, spacing):
        background = trained_background(endpoint)
        entries = list(catalog(release, background))
        gas = GasGeometry.from_catalog(entries, background)
        if gas.floor_bound(min(bounds[0] for bounds in DEPLETIONS)) <= 0.001:
            raise ValueError('The gas floor invalidates analytic marginalization')
        lenses = [(lens, CalibrationDensity.from_lens(lens, spacing))
                  for _, _, _, lens in entries if lens is not None]
        if len(lenses) != 12:
            raise ValueError('Expected twelve calibrated lenses')
        return cls(gas, lenses)

    def log_values(self, nuisance):
        (gas_evolution, gas_scatter, gas_slope, total_slope, mass_slope, calibration,
         evolution, scatter, systematic, systematic_evolution) = nuisance
        values = np.full((len(DEPLETIONS), len(WIDTHS)), -np.inf)
        shear = 0.
        for lens, density in self.lenses:
            response = calibration*(1 + lens.z*evolution)*(systematic + (lens.z-0.4)*systematic_evolution)
            # Integrate over the normalized rectangular prior, assigning zero
            # likelihood to points outside the physical support of any lens.
            if response <= 0:
                return values
            contribution = density.integral(math.log(response), scatter)
            if not math.isfinite(contribution) or contribution < 0:
                raise ArithmeticError('Invalid conditional lens likelihood')
            if contribution == 0:
                return values
            shear += math.log(contribution)
        residual, variance = self.gas.terms(
            mass_slope, evolution, calibration, gas_evolution, gas_slope, total_slope, gas_scatter)
        for i, depletion in enumerate(DEPLETIONS):
            for j, width in enumerate(WIDTHS):
                values[i, j] = shear + marginal_loglike(residual, variance, depletion, width)
        return values


def evaluate(release, spacing, power, seeds):
    distributions = priors(release)
    results = {}
    for endpoint in ('vacuum', 'induced'):
        integrand = ClusterIntegrand.build(release, endpoint, spacing)
        records = []
        for seed in seeds:
            sequence = qmc.Sobol(d=len(SHARED), scramble=True, seed=seed)
            points = transform(sequence.random_base2(power), distributions)
            logs = np.asarray([integrand.log_values(point) for point in points])
            # The prefix is the nested half-size estimate for the same scramble.
            for n in (len(logs)//2, len(logs)):
                log_mean = logsumexp(logs[:n], axis=0) - math.log(n)
                if not np.all(np.isfinite(log_mean)):
                    raise ArithmeticError(f'Nonfinite integral at {endpoint}, seed {seed}, n={n}')
                records.append(dict(seed=seed, draws=n, log_integrals=log_mean.tolist()))
        results[endpoint] = records
    paired = []
    for n in (2**(power-1), 2**power):
        means = {}
        for name, records in results.items():
            means[name] = np.array([r['log_integrals'] for r in records if r['draws'] == n])
        def contrast(keep):
            return 2*(logsumexp(means['induced'][keep], axis=0)
                      - logsumexp(means['vacuum'][keep], axis=0))
        score = contrast(slice(None))
        # Delete whole paired scrambles. Sobol points within a scramble are dependent.
        indices = np.arange(len(seeds))
        leave_one_out = np.array([contrast(indices != i) for i in indices])
        variance = ((len(seeds)-1)/len(seeds)
                    * np.sum((leave_one_out - leave_one_out.mean(axis=0))**2, axis=0))
        paired.append(dict(draws=n, twice_log_ratio=score.tolist(),
                           jackknife_standard_error=np.sqrt(variance).tolist()))
    return dict(prior='normalized fgas.ini factors with zero likelihood outside lens support',
                depletions=DEPLETIONS, log_normalization_half_widths=WIDTHS,
                density_spacing=spacing, estimates=results, paired=paired)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('release', type=Path)
    parser.add_argument('--power', type=int, required=True, help='Use 2**power points per scramble')
    parser.add_argument('--seeds', type=int, nargs='+', required=True)
    parser.add_argument('--spacing', type=float, default=0.001)
    args = parser.parse_args()
    if args.power < 1 or len(args.seeds) < 2 or len(set(args.seeds)) != len(args.seeds):
        parser.error('Use a positive net exponent and at least two distinct scramble seeds')
    print(json.dumps(evaluate(args.release, args.spacing, args.power, args.seeds),
                     allow_nan=False, indent=2))
