# 611 · The DR16 quasar discrepancy depends on the estimator

**LV3/O1.** [Retrospective registration 1ceacf1](../predictions/eboss-qso-component.md). Reuse the published digits of the [581](581-eboss-qso-transfer.md) and [582](582-eboss-qso-radius.md) refined predictions. Compare with the configuration-only [Hou measurements](../data/eboss-qso-transfer.md) at z=1.48. These summarize the same catalogue as the consensus. The observational changes include central values and the full covariance, not just smoothing scale.

Run python -m experiments.eboss_qso_component with the [driver](../experiments/eboss_qso_component.py). Whiten distances before growth as in 581. Each entry gives full χ² followed by the squared conditional growth residual. Schur complements reproduce whitening within 10⁻¹¹.

| Model | 8 h⁻¹ Mpc | 12 Mpc |
| --- | --- | --- |
| Rolling total | 2.860, 1.949 | 2.805, 1.894 |
| Rolling cb | 2.756, 1.845 | 2.701, 1.790 |
| Vacuum total | 2.397, 1.600 | 2.609, 1.812 |
| Vacuum cb | 2.302, 1.504 | 2.508, 1.710 |

Allow every printed prediction, mean and covariance entry half a last digit independently. For each of the full and distance-only blocks let W be the inverse Cholesky factor, Δ the entrywise covariance allowance, ε the spectral norm of |W| Δ |W|ᵀ and d the maximum whitened residual change over corners of its rounding box. Convexity bounds all interior changes by d. The whitened covariance has eigenvalues in [1−ε,1+ε] by entrywise domination. Hence the perturbed score is between max(0,q−d)²/(1+ε) and (q+d)²/(1−ε) for nominal length q. Subtract the distance interval from the full interval for conditional bounds. All full scores stay below 2.93 and all conditional scores below 2.05. This covers decimal rounding only.

**Judgments.** Conditional computed draft pending review. Both fixed histories pass both configuration-only screens, reversing the consensus decisions. Preserve those misses. Neither estimator supplies independent validation of the other, and the standalone Fourier score is open without its matching covariance. Selecting the favorable summary after inspecting the consensus would bias an adequacy claim. The comparison has the same fixed-parameter and template limitations as 581. No predictive or explanatory advantage follows.
