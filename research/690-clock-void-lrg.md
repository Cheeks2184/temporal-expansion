# 690 · Void geometry and growth in the DR16 luminous red galaxy sample

**LV3/O1.** [Registration 86c32b3](../predictions/clock-void-lrg.md) before retrieval. Compare the two fixed [153](153-induced-primary.md) refined histories without fitting the void data. This is an estimator transfer, not an independent survey block. Galaxy locations overlap other clustering analyses, and footprint and cosmic variance can be shared with the training data. Do not combine with the consensus BAO/RSD fit or count the same void result again in later compilations.

## Evidence manifest and statistic

[Nadathur et al.](https://doi.org/10.1093/mnras/staa3074), [arXiv v2](https://arxiv.org/pdf/2008.06060v2), PDF SHA256 2f22e90c2aaaa7e3fd13cb31732cc4ff912d98b1913505f1aa7f71d14aed9d93 retrieved 2026-12-12. Numerical summaries only. The void–galaxy multipoles in reconstructed eBOSS+CMASS yield Eqs. 20–21, fσ₈=.356±.079 and F=D_M/D_H=.868±.017 at void-only effective z=.690. The consensus redshift .70 is different. These are inferred under mock-calibrated profiles, with velocity dispersion and bias marginalized. Table 3 gives systematic budgets from modeling and fiducial cosmology shifts. The statistical correlation −.154 for growth and α⊥/α∥ also applies to their positively rescaled distance coordinate. [Woodfinden et al.](https://academic.oup.com/mnras/article/516/3/4307/6694256) tabulate −.154 with the total errors for this reused point. Use that prescription for the joint proxy. It does not directly measure a systematic cross-covariance.

Run python -m experiments.clock_void_lrg /path/to/class with one numerical thread. The [driver](../experiments/clock_void_lrg.py) uses [581](581-eboss-qso-transfer.md)'s CLASS settings and derivative of linear σ₈ at each history's own 8 h⁻¹ Mpc. The ruler cancels in F. The same template response for total matter and cold plus baryon (cb) is a sensitivity test. For marginal model-minus-data pulls x,y in geometry, growth order, score (x²−2rxy+y²)/(1−r²).

| History | F | Growth | x | y | Joint score at −.154 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Rolling total | .851245 | .446951 | −.986 | 1.151 | 1.995 |
| Rolling cb | .851245 | .448867 | −.986 | 1.176 | 2.045 |
| Vacuum total | .848418 | .456551 | −1.152 | 1.273 | 2.556 |
| Vacuum cb | .848418 | .458503 | −1.152 | 1.298 | 2.612 |

Every marginal clears 2.2415 in absolute value and every score clears 5.9915. Refinement changes pulls by less than .000021 and scores by less than .000047. The two proxy choices reuse the same measurements.

As a sensitivity calculation treat statistical and systematic errors as independent groups, with arbitrary correlation within the systematic pair. In growth and dilation order their standard deviations are (.077,.018) and (.0162,.0091). Adding the two covariance matrices and converting to correlation gives −.22738 to −.04160. Apply this correlation to the published rounded total errors. The maximum score stays below 2.892 since the score is a nonnegative combination of 1/(1±r), hence convex. For unconstrained total correlation the passing interval has endpoints [xy±√((c−x²)(c−y²))]/c at c=5.9915. All four pass for −.996≤r≤.498. Correlations near either singular endpoint can fail. Mock offsets are not established centered random errors.

**Judgments.** Conditional computed supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-void-lrg.md). Both pass this absolute Gaussian screen, with rolling descriptively closer. Neither template transfer validates the restricted nonlinear void response. The shared inputs include GR, primordial calibration, growth proxy and void analysis. No new explanation of the selected matter profile, no predictive superiority and no removal of the [quasar discrepancy](581-eboss-qso-transfer.md) follow.
