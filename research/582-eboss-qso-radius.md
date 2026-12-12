# 582 · Does a fixed physical radius remove the quasar miss?

**LV3/O1.** [Retrospective specification 794f5e6](../predictions/eboss-qso-radius.md). Reuse [581](581-eboss-qso-transfer.md) with [Hou Appendix D](../data/eboss-qso-transfer.md)'s alternative consensus vector and its own covariance. For CLASS k in h/Mpc the second top-hat uses radius 12h in h⁻¹ Mpc. The same data enter twice as sensitivity checks only.

Whiten the distance residual x by its own lower Cholesky factor and apply the same transform to the distance-growth covariance column b. Let q be the signed growth residual minus bᵀx and s the conditional width. Here q<0 in every case and ‖x‖²<7.815−3.842. At fixed geometry the least additive growth shift to pass both screens is therefore Δ=−q−√3.842 s. At fixed growth the shortest displacement in whitened distances that meets the conditional screen is −Δb/‖b‖² by Cauchy–Schwarz. It also meets the full screen in every case (final full scores 4.967 to 5.477), hence is optimal for both. This permits arbitrary distance displacements and makes no claim that actual cosmological parameters realize them.

| Model | Growth at 12 Mpc | Full χ² | Conditional pull | Minimum growth increase, 8 / 12 | Distance displacement, 8 / 12 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Rolling total | .366742 | 10.608 | −3.164 | 9.918% / 9.746% | 1.103 / 1.089 |
| Rolling cb | .368343 | 10.270 | −3.110 | 9.440% / 9.269% | 1.055 / 1.040 |
| ΛCDM total | .368640 | 10.357 | −3.136 | 8.374% / 9.469% | .948 / 1.064 |
| ΛCDM cb | .370244 | 10.021 | −3.082 | 7.904% / 8.995% | .898 / 1.015 |

Both models still fail both screens. The 12 Mpc separation falls to .06906 and .06909 for total and cb respectively. Run python -m experiments.eboss_qso_radius /path/to/class /path/to/files with 581's settings. The [driver](../experiments/eboss_qso_radius.py) recovers the original four scores. Refinement changes predictions by at most .0000182 fractionally and scores by less than .00142.

**Judgments.** Conditional computed supporting corollary. The [independent displacement check](../reviews/2026-12-12-transfer/eboss-qso-radius.md) also finds that varying either distance alone can pass, at greater cost. A change of smoothing basis does not resolve this descriptive tension. The distance shift is not a joint parameter fit. The alternative consensus adds no independent evidence and no predictive or explanatory preference. Both use the same template and calibration costs.
