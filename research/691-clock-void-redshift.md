# 691 · Growth and geometry around low-redshift voids

**LV3/O1.** [Registration 50978ee](../predictions/clock-void-redshift.md) before accessing the five new rows. [Woodfinden et al.](https://doi.org/10.1093/mnras/stac2475), [v2 PDF](https://arxiv.org/pdf/2205.06258v2), SHA256 bb11312616380cdaaec2d7090ab1b025685332bc297cef85e26cba863acb2c53 retrieved 2026-12-12. The [driver](../experiments/clock_void_redshift.py) transcribes Table 4's numerical summaries in geometry then growth order. Use Table 1's MGS and four disjoint BOSS void-center bins below .6. Exclude the reused DR16 row of [690](690-clock-void-lrg.md). No galaxy power or lensing vectors enter. Adjacent bins can share galaxy environments, calibration and reconstruction errors.

Run python -m experiments.clock_void_redshift /path/to/class. Use 690's growth proxies and the same primary inputs, with all derivative redshifts in a single call per grid and history. For each estimate take the total uncertainty on the side of the prediction. Repeat with the smaller error on both sides. These are Gaussian diagnostics for asymmetric summaries. Table 4 correlations are statistical only per §5. Using them with total uncertainties is a proxy. In particular Table 3 lists .086 total growth uncertainty in the final new bin against Table 4's .077. Retain the registered final summary and test sensitivity separately.

| z | F rolling / vacuum | Total growth rolling / vacuum | cb growth rolling / vacuum | Total two-coordinate score rolling / vacuum |
| ---: | ---: | ---: | ---: | ---: |
| .15 | .156716 / .155747 | .438272 / .446072 | .440101 / .447930 | .097 / .096 |
| .26 | .280438 / .278560 | .449857 / .459620 | .451748 / .461548 | .993 / .612 |
| .35 | .387815 / .385394 | .454923 / .465287 | .456844 / .467247 | 1.815 / 2.468 |
| .47 | .540479 / .537651 | .456295 / .466714 | .458234 / .468692 | 2.936 / 3.607 |
| .54 | .634888 / .631970 | .454740 / .464975 | .456677 / .466952 | 6.759 / 6.631 |

Every proxy clears the separate simultaneous screens of 2.807034 absolute pull across ten coordinates and 9.210341 across five two-dimensional scores. These are two families with separate nominal 5% allocations. No independence is needed for the union bounds if the individual calibrations hold. The smaller-error choice changes no decision. Maximum grid movement is below .000016 in pulls and .000061 in scores.

Only z=.54 crosses the nominal pointwise 95% thresholds. Both histories underpredict growth there. Signed growth pulls are −2.406 and −2.381 for rolling total and cb, and −2.273 and −2.247 for vacuum. The cb scores are 6.631 and 6.505. At z=.69 both histories instead overpredict the measured central growth. The bins were not chosen to maximize this difference, but any new contrast selected because of it is retrospective.

**Judgments.** Conditional computed supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-void-error.md). Both pass the specified simultaneous screens. No likelihood combination with BAO or power measurements, training uncertainty, recalibrated void profiles or relative predictive advantage is inferred. The shared template and calibration do not explain the origin of the dark law. No explanatory advantage follows.
