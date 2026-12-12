# 627 · Five DR1 galaxy growth and geometry screens

**LV3/O1.** [Registration 1d59505](../predictions/desi-dr1-galaxy-growth.md) precedes galaxy file acquisition. Use the [release, hashes and commands](../data/desi-dr1-galaxy.md) and the [620](620-desi-dr1-growth.md) reference. No fitting. Each [calculation](../experiments/desi_dr1_galaxy.py) uses the three-coordinate marginal with the last signed Cholesky coordinate giving growth conditional on the two distances. Positive means theory above the conditional measurement. The two models in each cell are rolling then flat ΛCDM.

| Tracer and effective z | Full χ² | Conditional growth pull | Model distance |
| --- | ---: | ---: | ---: |
| BGS .29536 | .708 / .890 | +.673 / +.780 | .139 |
| LRG .50963 | 4.629 / 5.185 | −.696 / −.553 | .238 |
| LRG .70580 | 8.172 / 8.416 | −1.607 / −1.521 | .201 |
| LRG .91859 | 1.772 / 1.219 | −.295 / −.217 | .231 |
| ELG 1.31707 | 3.179 / 3.368 | +1.485 / +1.523 | .115 |

The ten fiducial ratios differ from unity by less than .000135. Maximum fractional prediction change under refinement is below 1.94×10⁻⁷ and maximum change in either squared statistic below .000027. Both models clear the registered simultaneous screens of 12.83816 full and 7.87944 conditional. Both exceed 7.815 pointwise in the middle LRG bin only. Neither exceeds 3.842 on conditional growth. The middle bin's distance-only contribution by subtraction is 5.589 rolling and 6.102 vacuum. That decomposition is retrospective. No tests used the slope measurement.

**Judgments.** Conditional computed draft pending review. This supplies a limited absolute check for individual large residuals. It has weak sensitivity to correlated departures, and the largest model separation is below a quarter covariance unit. No joint goodness of fit or independent predictive advantage follows given training overlap, missing parameter propagation and survey response uncertainties. Both use the same external early physics, instrument reduction and tracer assumptions. No ingredient of the growth calibration is explained by the additional rolling degree of freedom. Keep the DR16 result separate.
