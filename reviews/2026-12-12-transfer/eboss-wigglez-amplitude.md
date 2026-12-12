# Independent review of the common growth amplitude

**LV3/O1 · 12 December 2026 · GPT-6.3 Astra, high effort.** I reviewed [584](../../research/584-eboss-wigglez-amplitude.md) and its [driver](../../experiments/eboss_wigglez_amplitude.py) at `4018471c6fdaad53a631a1fbbd8ad02864ebc80e`. **Accept as a conditional, computed, supporting corollary.** A common factor of 1.10 clears both sets of screens for both histories and proxies. Unity fails for quasars in every case. This is worth recording because the two windows alone do not require a change in the redshift dependence of growth. No blocking finding.

## Independent calculation

The [retrospective protocol](../../predictions/eboss-wigglez-amplitude.md) at `f16db7d` fixes the two comparisons and the .001 endpoint tolerance. I checked the vector, order and reflected covariance divided by 1000 against [Blake et al. v2, Table 2](https://arxiv.org/pdf/1204.3674v2#page=5). The two existing DR16 files match the [manifest hashes](../../data/eboss-qso-transfer.md) and round to [Hou et al., Eqs. 49–52](https://arxiv.org/pdf/2007.08998v2#page=15). I used the combined uncertainties, retaining the distance–growth entries. The [shared helper](../../experiments/boss_primary_growth.py) returns cb before total by default. WiggleZ reverses that order and the quasar call requests total first, so the driver's pairing is correct.

I reconstructed the WiggleZ predictions from [535](../../research/535-wigglez-growth-geometry.md) as observed plus tabulated width times signed marginal pull. I used the distance and growth predictions in [581](../../research/581-eboss-qso-transfer.md) directly. No new data or solver runs. For geometry error x = model − observed, predicted growth g and observed growth d, set B = C_gx C_xx⁻¹, S = C_gg − B C_xg and t = d + Bx. Independently solve the quadratic

    (gᵀS⁻¹g)b² − 2(gᵀS⁻¹t)b + tᵀS⁻¹t − T = 0.

Here T is the smaller of the conditional threshold and the full threshold less the geometry score. Geometry stays below 1.98 and .60 respectively, so the conditional thresholds 7.815 and 3.842 bind throughout. The roots agree within 2 × 10⁻¹⁴ with the isolated interval function from the reviewed revision on these same rounded inputs. Results below use the archived DR16 covariance. The extra digits show reconstruction differences.

| History | WiggleZ roots | Quasar roots | Conditional χ² at 1.10, WiggleZ / quasar |
| --- | --- | --- | --- |
| Rolling total | .854386–1.217701 | 1.099180–1.422078 | 1.7202 / 3.8031 |
| Rolling cb | .850649–1.212400 | 1.094400–1.415894 | 1.8542 / 3.5790 |
| Flat ΛCDM total | .830560–1.185106 | 1.083742–1.401264 | 2.7673 / 3.0954 |
| Flat ΛCDM cb | .827003–1.180059 | 1.079042–1.395186 | 2.9626 / 2.8907 |

**Rounding and grid challenge.** Allow ±.0005 on each WiggleZ pull, ±.000005 on each quasar distance and ±.0000005 on its growth. To include the second grid, enlarge each component radius by the upper absolute prediction times 3.84 × 10⁻⁶ or 1.81 × 10⁻⁵ respectively, using the reported refinement checks. For 0 ≤ b ≤ 1.5, bound the change in the conditional norm by the maximum S⁻¹ norm of b δg − B δx. The error boxes are symmetric and nested after growth scaling, so evaluating all sign corners at 1.5 suffices by convexity. The maxima are below .00740 and .00132. I bounded the geometry norm separately using C_xx⁻¹. Solving again with √T decreased and increased by those norm errors brackets the endpoints. The outer roots remain inside (0, 1.5), so convexity excludes any further allowed branch.

All tabulated endpoints in 584 are consistent with rounding. The largest WiggleZ discrepancy from the reconstruction is .000111 or less. Using only Hou's printed covariance moves quasar endpoints by less than .000024. Even allowing either matrix and both grids, **[1.09930, 1.17950] lies inside all eight intervals**. At 1.10 the largest possible conditional scores are below 2.99 and 3.81 respectively. At unity the quasar conditional score exceeds 8.63 in every case. These are numerical bounds conditional on the summaries, with no survey or training uncertainty attached.

For the grid comparison alone the corner norm changes are below .00047 and .00128. At a root of one grid, the other grid's quadratic differs from zero by at most .00128(2√7.815 + .00128). Its leading coefficient exceeds 12² by the reverse triangle inequality on g in the S⁻¹ norm. The inner intervals above give a distance greater than .31 to the opposite root of the same survey and row. Factoring the quadratic therefore bounds the corresponding root movement by .000161, also bounding the maxima and minima used for intersections. This independently clears .001. The exact reported .00002521 cannot be recovered from the rounded summaries.

## Qualifications and prior art

- The [535 protocol](../../predictions/wigglez-growth-geometry.md) specifies nominal percentiles. Using 7.81473 instead of its displayed 7.815 moves WiggleZ roots by less than .000004 and leaves all decisions intact.
- The routine assumes two positive roots when checking equality at both endpoints. If a future interval straddles zero, clipping the lower endpoint to zero and testing equality there can fail. A reversed intersection pair would also need an explicit empty-set label. Neither case arises here.
- The only restriction on b here is positivity. The [training box](../../experiments/primary_joint.py) applies if a physical path is proposed. For [583](../../research/583-eboss-qso-power.md)'s nominal constant-screened-power path, τ + ln b ≤ .15 gives b ≤ 1.0969641 rolling and 1.0978958 vacuum from the [refined coordinates](../../data/induced-primary-fits.json). Thus even the rolling total lower endpoint exceeds that path's cap under the fixed-transfer approximation. The other three intervals overlap their caps' allowed ranges. Both histories violate the τ bound at 1.10 on that path. Fixed τ leaves the log-amplitude box satisfied at 1.10 but incurs the reported large, numerically unconverged penalty. A changed τ can also change the transfer. No continuous likelihood profile or general impossibility follows.
- [Alam et al., Fig. 10](https://arxiv.org/pdf/2007.08991#page=26) already report the covariance-sensitive quasar outlier within an acceptable overall pull distribution. [Adil et al.](https://arxiv.org/abs/2303.06928) test redshift dependence of inferred S₈ using a matter-density prior and growth compilations. A trend in fitted amplitudes can coexist with overlap of these separate acceptance regions. The specific contribution is the feasibility check at the two frozen endpoints.

## Judgments

**Empirical viability.** Both fixed histories fail the quasar screen. Both admit the same descriptive rescaling for these two compressions. Intersection needs no independence assumption. The nested scores share data and their cuts give no calibrated joint coverage. Actual template response, training uncertainty, cross-survey correlations and compatibility with the primary spectra remain open.

**Predictive superiority.** Unsupported for either side. The retrospective factor uses already examined summaries. A common witness confers no independent prediction or comparative score.

**Explanatory superiority.** Unsupported. Share gravity, matter, primordial preparation, calibration, linear transfer and estimator assumptions. Flat ΛCDM with its vacuum density fixed by closure recovers the same feasibility as rolling with the volume law, extra mode and transition scale. Each needs the same additional freedom if growth normalization is detached from the primary fit. Neither derives the shift. Reopen with an independently motivated transfer that predicts its size and survives a calibrated joint comparison.
