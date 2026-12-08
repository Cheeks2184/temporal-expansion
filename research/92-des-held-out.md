# Does phase correction improve the prediction for a held-out supernova?

At 8bd5649 the roadmap selected the previously reconstructed i-band reference for CID 1303317. This is a retrospective test on a known stack. Before scoring it, fix five folds by integer CID modulo five, the two exponents b=0,1, and 15 equal-count groups using the ceiling stride of note 88. For each trial and fold, sort training epochs by observer phase divided by (1+z)^b. Interpolate linearly between the median phase and median normalized flux of each training group. Score the same held-out epochs within both profiles' center ranges. The primary contrast is the mean absolute flux error at zero minus the mean at one. A nonpositive contrast defeats improved prediction under this score. Also give each represented event equal weight and report support by band. A common redshift must leave predictions, eligibility and errors invariant under phase rescaling. Compare all folds without selecting one.

The input consists of 1,404 measured epochs in three observer bands. Each flux has already been divided by that event's fitted peak flux in the band. Each epoch is measured relative to its fitted observer-frame B-band maximum. The target itself is absent. Only the pooled profile is trained anew. The DES analysis fits a different statistic, the scatter within reference curves. Its published exponent supplies neither an input measurement nor an independent comparison here. [White et al., §§3–4.2](https://arxiv.org/html/2406.05050v2#S4) · [Versioned release and attribution](../data/des-epoch-width.json)

| Held-out band | Eligible / total epochs | Events | Mean absolute error at 0 | At 1 | Outside only at 0 / only at 1 / both |
| --- | ---: | ---: | ---: | ---: | ---: |
| r | 203 / 214 | 26 | 0.09128 | 0.03995 | 0 / 11 / 0 |
| i | 633 / 680 | 58 | 0.08922 | 0.08742 | 0 / 25 / 22 |
| z | 435 / 510 | 37 | 0.14805 | 0.13149 | 46 / 0 / 29 |
| All | 1,271 / 1,404 | 121 | 0.10968 | 0.09492 | 46 / 36 / 51 |

Every fold improves. Averaging the within-event means over 121 events changes the error from 0.10302 to 0.08704. All band rows use the pooled training profile. In the common-redshift control (z=0.47545), all 1,307 eligible predictions agree to within 10⁻¹² at the two exponents. The affine rescaling maps training centers and test coordinates together, which explains the invariance.

An independent reviewer proposed a retrospective control. Replace each redshift by the median redshift of training **events** in that observer band, then repeat the predictions. On the 1,268 epochs eligible in all three models the epoch errors are 0.109865 at zero, 0.095080 with individual redshifts at one, and 0.095232 with band medians at one. The band medians retain 99.0% of the pooled improvement. Equal-event errors give 0.103125, 0.087106 and 0.087286 respectively. This control isolates the predictive contribution of within-band redshift variation under this construction. Across these disjoint redshift ranges, the cause of the between-band gain remains unresolved.

The score is in units of the fitted band peak flux. Repeated visits share the same source, fitted peak and calibration. The training sets overlap. No joint covariance or distribution over future events enters the calculation. A survey-level test needs folds fixed across all overlapping stacks, a prespecified event weighting and coverage rule, and a source-population model for physical interpretation. [Offline replay](../experiments/des_held_out.py) · [Earlier in-sample comparison](88-des-stack-dispersion.md)
