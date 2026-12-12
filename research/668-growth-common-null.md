# 668 · Does the growth mismatch require a departure from common normalization?

**LV3/O1.** [Retrospective protocol 01d3169](../predictions/growth-common-null.md). Use the [DR1 galaxies](../data/desi-dr1-galaxy.md), [DR1 quasars](../data/desi-dr1-qso.md) and [DR16 consensus](../data/eboss-qso-transfer.md) already examined. In contrast with [655](655-desi-dr1-joint-stress.md), this tests a difference of estimators under a common amplitude, without imposing separate full-score gates. Calibration bias is set to zero for this diagnostic.

## What unknown correlations allow

For each bin order growth last. Let L be the lower covariance Cholesky factor, p the predicted growth at unity, r the final entry of the whitened model-minus-data residual and s=L_last,last/p. Then b̂=1−sr is unbiased for b under a correct fixed geometry (and slope if used) with mean growth bp. Its standard deviation is s. These are linear residual estimators. Conditioning within each block does not mean conditioning on all surveys' geometry simultaneously.

For arbitrary joint Gaussian block noise with specified marginals, the largest pair gap in units of the largest possible pair standard error is

    t=max_{i<j} |b̂_i−b̂_j|/(s_i+s_j).

This equals min_b max_i |b̂_i−b|/s_i because intervals on the line intersect iff every pair intersects. It also equals the infimum of the square root of the profiled quadratic score of these seven estimators alone over positive definite correlation completions. Each diagonal entry bounds its own standardized deviation by that norm. Conversely for any r>t choose a minimizing b, put z_i=(b̂_i−b)/(s_i r) and let C=zzᵀ+diag(1−z_i²). Then C is a positive definite correlation matrix and zᵀC⁻¹z≤1 by C≥zzᵀ. Use C on the seven whitened last coordinates and independent unit normals for all remaining whitened coordinates. Undoing the individual Cholesky transforms restores every within-bin covariance. This is an adversarial completion, not a likelihood estimate.

For a single contrast the two-sided .05/21 threshold is q=3.0380743. Rejection at known correlation requires ρ above [s_i²+s_j²−((b̂_i−b̂_j)/q)²]/(2s_i s_j). For arbitrary correlations t>q suffices by the union bound. This is a conservative screen within a specified conditioning choice and history, with no correction for prior exploration.

## Results

Run python -B -m experiments.growth_common_null /tmp/te-dr1-gal /tmp/te-dr1-qso.h5 /tmp/te-dr16q with [636's environment](../data/desi-dr1-galaxy.md). The [driver](../experiments/growth_common_null.py) uses [643's archive](../data/desi-dr1-amplitude.json) and [649's](649-clock-growth-conventions.md) rounded fine density derivative. All four maxima pair DR1 ELG with DR16 QSO. The vectors give the threshold correlations against DR16 in increasing DR1 redshift order (BGS, three LRG, ELG, QSO).

| History and slope | t | Critical correlations |
| --- | ---: | --- |
| Rolling included | 2.33140 | .634, .847, .931, .593, −.170, .920 |
| Rolling omitted | 2.37142 | .878, .839, .935, .615, −.212, .878 |
| ΛCDM included | 2.25561 | .614, .845, .939, .616, −.095, .940 |
| ΛCDM omitted | 2.29139 | .868, .841, .947, .643, −.131, .906 |

Grid movements in t are below .000051. None rejects under the unrestricted screen. Conversely at zero correlation the ELG contrast crosses q in every case. A positive cross-correlation of raw density modes would not suffice to determine the sign for a growth estimate residualized on distances. The actual survey covariance matters.

**Judgments.** Conditional computed supporting corollary with [independent review](../reviews/2026-12-12-transfer/growth-common-null.md). See [Koch](https://arxiv.org/abs/2102.06172) for the prior unspecified-correlation distance result. The result quantifies what covariance information could reverse the decision. It is neither a global goodness-of-fit probability nor a cross-survey validation. Both rely on the same calibrated template assumption and trained inputs. No predictive or explanatory superiority follows.
