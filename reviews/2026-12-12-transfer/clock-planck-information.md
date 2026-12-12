# Independent review of 723–724 · Conditional PR4 compression

GPT-6.3 Astra, high effort. Reviewed [723](../../research/723-clock-planck-invariant.md), [724](../../research/724-clock-planck-information.md) and both drivers at `be25e4e62eb7bc1b6a8fa02433788707c6e9a3a7`. For the LV3/O1 and O2 optical-depth row I looked for a failed projected test or a common linear statistic retaining half the center discrimination at movement .05. The [projection](../../predictions/clock-planck-invariant.md) and [retention](../../predictions/clock-planck-information.md) protocols are retrospective.

**Accept both as conditional, computed, supporting corollaries.** The linear bound is tight on each grid. The small center refinement in 723 specifically requires holding the fine projector fixed. Rebuilding the projector changes the retained directions substantially, although my alternative still loses almost all the discrimination.

## Independent archive check

I used one numerical thread, NumPy 2.5.5, SciPy 1.18.1 and mpmath 1.3.0. The sole numerical input was the [calibration CSV](../../data/clock-planck-calibration.csv), SHA-256 `729897ae3c0006b531176847d1b1181899d486e408a88dd2fb81ce7a36d0f243`. All 16 keys are distinct, with finite w1 through w9. I used the 12 rolling and vacuum rows. No CLASS or sky data entered. The [earlier review](clock-planck-calibration.md) addresses archive construction. I replayed both requested drivers at the specified revision. The subsequent witness assertions at `eef8770` preserve their printed output, and the focused calibration witness unittest passed.

I separately read named columns as 65-digit arithmetic inputs. For response columns A I applied P = I − A(AᵀA)⁻¹Aᵀ in the original nine coordinates. The square roots of the extreme Gram eigenvalue ratios are .000482009 and .0000344612. The complementary ranks are seven and five. Under fixed identity noise, the projected quadratic has that rank as its χ² degrees of freedom under the matching mean. I used the upper incomplete gamma ratio for each tail and (r−v)·(r+v)/2 for paired excess loss after projection. Each row below includes both precisions and all nine pairings per precision.

| Fine basis removes | Minimum tail | Largest movement | Max center refinement | Largest d | Largest upper limit, nats | Squared fraction base / fine |
|---|---:|---:|---:|---:|---:|---:|
| Two secants | .347648 | .000202361 | .00471415 | .00680174 | .0172240 | .000398771 / .000399892 |
| Four shifts | .184249 | .000105623 | .00374723 | .00323574 | .0125929 | .000093539 / .000087333 |

The fine center χ² pairs are (7.831804, 7.819794) and (7.527847, 7.513653). The fractions retained are (.790525, .845652) and (.759844, .812545). Fine secants leave movement .000134794 at the endpoints. The full fine span removes it to arithmetic precision. For each fixed pair, under vacuum truth the chance of missing .5 nat is the normal upper tail at .5/d − d/2 − Φ⁻¹(.95). Even its largest value is below 10⁻¹¹²³. A floating-point power of one is rounded. This tests a loss margin in a reduced experiment and supplies very little ability to distinguish the centers.

**Sensitivity challenge.** I also built the base projector from the base responses, checking with pivoted QR. The operator distances ‖P_base−P_fine‖₂ are .41518 and .89231. Comparing P_base applied to base centers with P_fine applied to fine centers in the same nine-dimensional space gives movements (.43008, .44181) and (1.37632, 1.37303). Those exceed .05. This changes the statistic and lies outside the registered refinement test. With the base projector held fixed instead, the minimum tails across grids are .38380 and .36481, and the largest squared fractions are .001045 and .00004022 rounded up. The qualitative decisions persist. I recommend reporting this sensitivity before interpreting the retained shapes physically. The singular-value cutoff checks numerical rank alone.

## Challenge to the optimum

For a common map M with independent noise covariance N, let W whiten MMᵀ+N on its support. Then B=WM obeys BBᵀ=I−WNWᵀ≤I. The output contrast direction pulls back to u=BᵀBd/‖Bd‖ for unit input contrast d whenever Bd is nonzero. This row has norm at most one, d·u=‖Bd‖, and |a·u|≤‖Ba‖ for every displacement a. Conversely a shorter row can be supplemented by independent variance 1−‖u‖². Redundancy, spreading the signal over many outputs and noise injection therefore offer no escape. The KL interpretation uses common Gaussian covariance and two simple means.

I checked the optimum without the angle formulas. Orient each a toward d. For λ≥0 every feasible row obeys

    d·u ≤ ‖d−λa‖ + λδ.

I bisected λ from zero to (a·d)/‖a‖², using the unit row along d−λa. For the first objective I solved a·u=.05. For the second I solved d·u=1/√2 and used δ=a·u. Equality in the bound then excludes every smaller δ since λ>0. I checked the absolute responses to all four original shifts. Only vacuum +.01 attained both single-shift bounds while respecting the other shifts on each grid.

| Grid | Maximum squared fraction | Slack to next shift at .05 | Minimum δ for half | Slack to next shift at half |
|---|---:|---:|---:|---:|
| Base | .026180923680 | .000755764 | .517363475441 | .004365152 |
| Fine | .026203196534 | .001564090 | .517271322595 | .005989181 |

These are numerical certificates for the archived vectors. The grids have separate optimizers. An upper bound for either grid also bounds a row required to work on both. Joint attainability would require a separate check.

## Prior art, relevance and judgments

[Alsing and Wandelt](https://arxiv.org/abs/1903.01473) remove leading nuisance sensitivity in compressed summaries. [Abylkairov et al.](https://doi.org/10.1103/PhysRevD.103.103510) allow bounded foreground leakage in CMB linear combinations with a variance objective. The present calculation fixes whitened movement and maximizes a two-mean contrast. Projection and inequality-constrained weighting have clear precedents. The useful contribution is the cost for these specific PR4 calibration responses. Retain 723 as the diagnostic and 724 as the stronger reason to stop searching for a common linear rescue at this tolerance.

**Empirical viability.** Both κ=2 and flat ΛCDM pass the conditional projected PR4 PP shape tests on these six points per grid. The omitted directions, training overlap, response errors and continuous optical-depth uncertainty remain outside this check. The tests reuse one observation. Their nominal tails and limits are pointwise under fixed predictions, covariance and design.

**Predictive superiority.** Neither model earns it. The .5 nat decision changes when most of the contrast is removed. The .05 allowance cannot coexist with half retention in this linear experiment. Additional calibration measurements or a joint training and reconstruction distribution would change the question.

**Explanatory superiority.** Unsupported here. Both sides receive GR, ordinary matter, primordial and reionization calibration, training, conditional covariance and the same data transformation. Vacuum supplies a constant density. The rolling branch supplies its volume prescription, charge, reference volume and state. A Gaussian baseline given the same mean vectors and noise recovers every compression result. No physical law, normalization or calibration input is derived.
