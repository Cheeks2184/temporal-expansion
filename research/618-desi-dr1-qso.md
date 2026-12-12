# 618 · Native DESI DR1 quasar distance test

**LV3/O1.** [Registration 4b47779, implementation 5a0c6f3](../predictions/desi-dr1-qso-shapefit.md). Use the [DR1 release](../data/desi-dr1-qso.md) and the two [153](153-induced-primary.md) refined models with training helium and neutrino conventions. The likelihood is new to this comparison, but DR2 distances in training share observations. This is a descriptive absolute check with correlation to calibration. Do not add to DR2, DR16 or the five-year forecast.

Use qiso=(z D_M² D_H)^(1/3)/(r_d × 26.02780038908044), qap=(D_H/D_M)/.4228 with comoving distances in Mpc. Compute D_H from reciprocal CLASS H in inverse Mpc. The [reader](../experiments/desi_dr1_qso.py) checks labels and identity windows, selects the leading marginal block and whitens by its Cholesky factor. The observed pair is (.98999214, 1.00668704) with covariance diagonal (.000383971744,.00317731803) and off-diagonal −.0000220593056, printed to limited precision.

| Fixed history | r_d (Mpc) | qiso | qap | χ² |
| --- | ---: | ---: | ---: | ---: |
| Rolling | 147.612363 | .99396244 | 1.00787089 | .041681 |
| Flat ΛCDM | 147.504874 | .99530884 | 1.00756842 | .074062 |

The largest fractional refinement change in either distance combination or ruler is below 4.75×10⁻⁸, and the largest score movement is below 9.8×10⁻⁷. Using either fiducial volume distance and the three AP normalizations leaves all scores below .076 against 5.991. The primary predictions are separated by .06883 covariance units. Growth and shape observations remain unread. DESI V distinguishes the fitted amplitude ratio from the shape-corrected quantity. A bare df label does not settle the mapping.

**Judgments.** Conditional computed supporting corollary. Both histories pass this two-coordinate screen. Common template dependence, survey corrections and uncertain training parameters limit inference. The result gives neither independent predictive validation nor evidence that one model explains the ruler with fewer assumptions. No change to the registered growth test or the earlier eBOSS decisions.
