# How tightly must the nearby supernovae be tied to the rest?

**D39. A Gaussian relative magnitude allowance of about 6.4 millimagnitudes is enough to bring the lapse-fluid gain down to six.** This is additional freedom on top of DES-Dovekie's released errors. With 5 mmag of extra uncertainty the refitted gain is 6.543. With 10 mmag it is 4.580. All 1,820 events are present and DESI's one acoustic scale is reoptimized in every model. A magnitude difference of 0.0064 corresponds to about 0.30% in relative luminosity distance. [Registered grid and crossing](../predictions/dovekie-offset-width.md) · [Independent fits, quadrature and bounds](../reviews/2026-12-08-primary-fit/finite-offset.md)

![Refitted gains for lapse and CPL versus extra calibration uncertainty, with the six-unit threshold marked](lowz-calibration.png)

Points mark numerical refits, with lines connecting the tested widths.

| Extra low-z uncertainty (mmag) | Vacuum minus lapse χ² | Vacuum minus CPL χ² |
|---:|---:|---:|
| 0 | 7.604 | 7.158 |
| 2.5 | 7.309 | 6.872 |
| 5 | 6.543 | 6.131 |
| 10 | 4.580 | 4.257 |
| 20 | 2.021 | 1.916 |
| Unconstrained | 0.225 | 0.439 |

For an additional prior width s, let δ be the freely fitted low-minus-high magnitude at fixed cosmology and v its conditional variance after removal of the global magnitude intercept. Completing the square gives a best shift δs²/(v+s²). The total penalized score is the freely fitted score plus δ²/(v+s²). Equivalently add s²ttᵀ to the *covariance*, with t the indicator for zHD<0.1, and profile the common intercept. The two implementations agree within 2×10⁻¹² in χ² at 10 mmag. Both approach the original one-intercept fit continuously as s tends to zero. [Estimator and covariance](124-lowz-calibration.md) · [Replay](../experiments/lowz_width.py)

The registered bisection gives 6.3404–6.4103 mmag with endpoint gains 6.02631 and 5.99846. An independently sampled bracket gives 6.40625–6.484375 mmag. The reviewer also used the compact variable t′=v/(v+s²): at fixed cosmology the score is affine in t′, so its minimum over cosmologies is concave. A lower chord for the vacuum score and an affine upper bound from one feasible lapse point bound the gain above six for all s from zero through 6.40625 mmag under the reported numerical integration error allowances. This is a numerical enclosure with stated rounding assumptions. A global lower bound for the multiparameter lapse minimum on the opposite side remains open. The two searches locate the same crossing at the reported precision. [Independent numerical qualification](../reviews/2026-12-08-primary-fit/finite-offset.md)

The introduced uncertainty describes a redshift-group calibration mode. The supernova Hubble diagram alone cannot determine whether any extra variance remains after the collaboration's covariance has been applied. The next measurement is the variance of this precise contrast under the released statistical and calibration subproducts and, separately, any residual established by external standards. [Original DES calibration analysis](https://doi.org/10.1093/mnras/stag632)
