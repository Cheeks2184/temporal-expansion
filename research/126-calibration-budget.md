# What calibration uncertainty does DES-Dovekie already include?

**D39. The released total covariance assigns 11.961 mmag of conditional uncertainty to the low-minus-high magnitude contrast. The released statistical covariance alone assigns 10.322 mmag to the same estimator.** The square root of their variance difference is 6.045 mmag. The note 125 crossing concerns about 6.4 mmag *additional* to the total. The proximity of those numbers does not supply evidence for a missing uncertainty. [Registered contrast](../predictions/dovekie-calibration-budget.md) · [DES-Dovekie release](https://github.com/des-science/DES-SN5YR/tree/c9a4fcafc4cbd19bd750dee47fc76194a45c181f/4_DISTANCES_COVMAT)

With the cosmology held fixed, let a be the normalized GLS weight for the nearby-minus-distant magnitude after fitting the common intercept. Its sums against the intercept and the zHD<0.1 indicator are zero and one, respectively. The sign may be reversed when quoting an offset added to the model. The variance is invariant under this reversal. Use one weight computed from the full precision for every row below. For each archived precision Pⱼ solve Pⱼx=a and evaluate aᵀx. This measures how each published covariance acts on the same instrument contrast. Refitting a different weight for each row would change the quantity being compared. [Numerical replay](../experiments/lowz_budget.py)

| Released precision | Variance (mag²) | RMS (mmag) | Square root of excess variance above statistical (mmag) |
|---|---:|---:|---:|
| STATONLY | 0.00010653407 | 10.322 | 0 |
| Statistical plus CALSPEC | 0.00010655996 | 10.323 | 0.161 |
| Statistical plus CAL_SALT3 | 0.00012793558 | 11.311 | 4.626 |
| STAT+SYS | 0.00014307435 | 11.961 | 6.045 |

STATONLY is diagonal and its implied standard deviations reproduce the released MUERR column to 2.8×10⁻⁸ relative. The total projection agrees with the inverse scalar information from note 124. Relative solve residuals are below 1.5×10⁻¹⁵. The files store float32 precision entries. The numerical estimates use float64 arithmetic; a separate check scaled the matrices by their statistical standard deviations and inspected the resolvable modes. [Data hashes and permissions](../data/des-dovekie.json) · [Independent structural audit and replay](../reviews/2026-12-08-primary-fit/calibration-budget.md)

The CALSPEC excess has one resolved mode. The CAL_SALT3 excess has ten and contains the CALSPEC mode; subtracting CALSPEC leaves nine resolved modes. Adding the two excesses would double-count a common calibration response. The full-minus-statistical covariance also has a negative mode beyond the estimated float32 rounding envelope in the independent test. The individual exports therefore do not support a reconstruction of the full matrix by treating all labeled components as disjoint positive additions. The projections in the table use the released matrices intact. [Calibration and light-curve retraining](https://doi.org/10.1093/mnras/stag632) · [Mode and configuration evidence](../reviews/2026-12-08-primary-fit/calibration-budget.md)

An independent constraint on an *unmodeled* relative offset still requires observations and calibration information with identified overlap. New nearby supernovae measured with DECam could reduce the cross-instrument dependence. Shared flux standards, selection, peculiar velocities and event identities must enter such a comparison. [New-event and overlap audit](../reviews/2026-12-08-primary-fit/foreground-frontier.md)
