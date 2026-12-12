# 692 · Which CMASS void discrepancies survive the error budget?

**LV3/O1.** Retrospective [protocol 15e650b](../predictions/clock-void-error.md). Same [source and transfer](691-clock-void-redshift.md), one measurement. In [Woodfinden et al. Tables 3–4 and §5](https://arxiv.org/pdf/2205.06258v2), the last BOSS growth error .077 is below the .084 statistical entry and the .086 total. Independent addition of nonnegative variances cannot produce this ordering for one estimator. The available summaries do not identify a correction.

Run python -m experiments.clock_void_error. The [driver](../experiments/clock_void_error.py) fixes the finer predictions to the displayed code precision. Write x,y for data minus prediction divided by total errors, r for the magnitude of the negative correlation. The score (x²+2rxy+y²)/(1−r²) increases in each positive argument. With .086 use either r=.158 or r=.158(.084/.086)(.019/.020), assuming independent systematics and rescaling the dilation covariance to the distance ratio. Vary every published decimal independently through half a final digit, holding effective z fixed. The shared denominator lowers both y and the diluted r as it increases. Thus corners enclose the entire rectangle. These are reporting tolerances, not confidence intervals.

| History | Growth pull magnitude at .086 | Score at .077 | Score at .086 unchanged / diluted | Score range at .086 diluted |
| --- | ---: | ---: | ---: | ---: |
| Rolling total | 2.154 | 6.759 | 5.533 / 5.484 | 5.019–5.999 |
| Rolling cb | 2.132 | 6.631 | 5.430 / 5.381 | 4.921–5.891 |
| Vacuum total | 2.035 | 6.631 | 5.516 / 5.457 | 4.949–6.024 |
| Vacuum cb | 2.012 | 6.505 | 5.414 / 5.356 | 4.853–5.918 |

At printed centers the joint pointwise decision reverses in every row at 5.9915. All growth magnitudes still exceed 1.96. The first replay incorrectly expected every growth crossing to survive rounding. Vacuum cb at .086 spans 1.9427–2.0825. It is the only marginal exception. At .077 only vacuum cb straddles the joint cutoff (5.951–7.110). At .086 both total rows straddle it and both cb rows stay below it with either correlation rule. Every variant retains the simultaneous passes of 691 with the other bins held fixed.

**Judgments.** Conditional computed supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-void-error.md). Both histories retain a low prediction relative to this growth estimate. Its precise pointwise classification depends on reporting and transfer. The common error prescription supplies no comparative predictive win or explanatory saving. Reopen with unrounded estimator covariance and a reconciliation of the published uncertainties.

**Review qualification.** The independent boxes deliberately overcover. Their crossings need not be attainable with Table 3 quadrature. The [review](../reviews/2026-12-12-transfer/clock-void-error.md) finds the discrepancy in the journal too. With its component floors, the total growth width is at least .0857695 and the diluted correlation magnitude is below .145932. Substitution gives upper scores below 5.914 and 5.932 for rolling and vacuum total. Thus neither diluted joint crossing survives that consistency condition. The original Table 4 result and the marginal rounding exception stand.
