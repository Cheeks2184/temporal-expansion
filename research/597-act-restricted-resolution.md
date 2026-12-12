# 597 · Does the restricted primary calibration give ACT lensing leverage?

**LV3/O1.** [Registration e8e1964](../predictions/act-restricted-resolution.md). Use the [ACT DR6 likelihood geometry](../data/act-lensing-resolution.json) of [116](116-act-lensing-reach.md), including shared endpoint weights. No measured lensing vector enters. The [ACT analysis](https://arxiv.org/abs/2304.05203) motivates the ten-band selection. Change both the shape restriction and the calibration to the two [153 refined points](../data/induced-primary-fits.json). As in that training fit, use its helium predictor, neutrino distribution and HMcode 2016 dark-matter-only option. Gain fitted to the primary experiment does not multiply ACT convergence. These are forecasts for the calibrated histories, with no transfer assumption for the newly displaced state.

## Replay

Run python -m experiments.act_restricted_resolution /path/to/class /path/to/v1.2 using the [patched build](../data/class-growth.json), [driver](../experiments/act_restricted_resolution.py) and [projection](../experiments/lensing_transfer.py). The convergence power is πL(L+1)/2 times the CLASS potential D_L. Include tCl for early Weyl sampling. Keep the original nominal and fine settings. Apply the release windows to dimensionless convergence power. For the first n bands whiten with their marginal covariance Cholesky factor, then multiply by √[(790−n)/791]. This adapts the inverse-covariance correction to the prefix dimension. It is a design metric. The [independent native replay](../reviews/2026-12-12-transfer/act-restricted-resolution.md) confirms all bands and identifies an internal CPL approximation in the HMcode halo concentration correction. It does not replace the linear rolling transfer. The covariance already marginalizes primary response and cannot be treated as a jointly calibrated covariance with the Planck training data.

[Archived replay](../data/act-restricted-resolution.csv) records the individual band powers followed by six lengths for the entire prefix ending at that row. For whitened vacuum and rolling vectors v,r use ‖v−r‖ and min_{b≥0} ‖v−br‖, with b=max(0,v·r/‖r‖²). Compare each vector with its own nonlinear version using the same metric. Maximum change across all 60 lengths on refinement was .002127 rounded up. No registered decision changed.

| Prefix | Linear separation | HMcode separation | Vacuum movement | Rolling movement |
| --- | ---: | ---: | ---: | ---: |
| 4 | .26022 | .25884 | .17738 | .17673 |
| 5 | .29057 | .29073 | .31484 | .31192 |
| 10 | .32370 | .33144 | 1.04979 | 1.02989 |

Only prefixes through four pass both .25 movement tests. No prefix achieves .5 separation even with all parameters fixed. At ten bands the profiled distances are .02509 and .03438. Most of the already small separation is amplitude dependent.

**Judgments.** Conditional computed supporting corollary. A discrepancy between the two theoretical prescriptions exceeding one covariance unit limits an uncorrected full-band linear prediction. It does not measure the error of HMcode in this cosmology. No absolute data validation or empirical rejection follows. Comparable fixed means cannot by themselves establish noninferiority under propagated uncertainty. No predictive or explanatory advantage follows from the common projection and supplied calibrations.
