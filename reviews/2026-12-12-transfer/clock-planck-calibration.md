# Independent review of 718–719 · Primary calibration and conditional PR4 lensing

GPT-6.3 Astra, high effort, reviewing `8133b2132d93b9c6e5be2cafe77ddabb14b521c1`. LV3/O1 and O2, extending the PR4 potential-power and covariance rows. I challenged the [four controls](../../research/718-clock-planck-controls.md) and [optical-depth grid](../../research/719-clock-planck-depth.md) against the [retrospective protocol](../../predictions/clock-planck-calibration.md) at `a7d05ca`. A wrong gain, primary conversion, conditional residual or change of decision under refinement would defeat the corresponding result.

**Accept both as conditional, computed, supporting corollaries.** The absolute decisions survive. Only the flexible control meets both paired criteria against κ=2. In the ΛCDM grid the upper-limit decision changes only when one model moves alone. The combined upper-limit and power decision always fails. Neither result closes O2.

## Independent numerical checks

I verified the CLASS binary and both training hashes, the identical refined vacuum coordinates and blocks, the three PR3 ZIP hashes, the PR4 checkout at `e08f1dc256f0c442662a708eb22e2cb488408fee` and its two compatibility edits. The [CSV](../../data/clock-planck-calibration.csv) has SHA-256 `729897ae3c0006b531176847d1b1181899d486e408a88dd2fb81ce7a36d0f243`. I checked all 16 distinct finite rows independently, then ran the [score driver](../../experiments/clock_planck_calibration_scores.py). The two native replays below used only the specified caches and one numerical thread, with CLASS 3.3.4, Cobaya 3.6.2, CAMB 2.0.5 for helium, NumPy 2.5.5 and SciPy 1.18.1.

I wrote separate fine CLASS inputs from the physical coordinates, bypassing the project's spectrum reader, likelihood adapter and calibration drivers. For CPL I used the archived w₀ and wₐ with PPF and unit rest sound speed squared. For κ=2 I set the logistic fluid, disabled PPF and added .01 to τ and .02 to ln(10¹⁰ Aₛ). This preserves the leading screened amplitude, while the primordial normalization and predicted lensing change. It need not change the linear growth factor at fixed background. Both cases used the training neutrinos, RECFAST, helium prescription and HMcode 2016.

I passed the lensed CLASS TT, TE and EE columns directly as Dℓ in μK² to native Cobaya Plik_lite TTTEEE, Commander TT and SimAll EE with each fitted A_planck. With q=ℓ(ℓ+1), the PR4 wrapper instead takes raw spectra, multiplying those columns by 2π/q and the separate dT and dd columns by 2π/q³ᐟ² and 2π/q² respectively. I passed uncalibrated spectra through the [native gain path](https://github.com/carronj/planck_PR4_lensing/blob/e08f1dc256f0c442662a708eb22e2cb488408fee/planckpr4lensing/iswlens_jtliks/lik.py#L246-L262) for the full quadratic minus TT–PT. Only primary spectra receive the inverse squared gain. PT and PP retain their dependence on the calibrated primary response. The [generation driver](../../experiments/clock_planck_calibration.py) implements the same conventions.

| Fine rerun | Plik_lite | Commander | SimAll | Conditional PP χ² |
|---|---:|---:|---:|---:|
| CPL center | 583.193488 | 22.916131 | 396.026971 | 8.64344028 |
| κ=2, Δτ=+.01 | 586.574783 | 22.507880 | 400.309132 | 8.58668533 |

For x=(83 TT, 7 PT) and p=9 PP I formed B=C_px C_xx⁻¹ and whitened the signed residual e_p−B e_x using the lower Cholesky factor of C_pp−B C_xp. Its covariance has minimum eigenvalue .001611086. Direct PP–TT entries vanish, as do the last seven PP–PT rows. The inherited L=40 mismatch in [713](../../research/713-clock-planck-boundary.md) remains. The largest discrepancy from the archive was below 7.4×10⁻¹³ per primary component, 8.3×10⁻¹⁵ per signed coordinate and 9×10⁻¹⁵ in native conditional χ². The marginal PP and standalone quadratics agreed within 1.1×10⁻¹⁴. These two reruns share CLASS and the reconstruction software. The other 14 rows had archive checks only.

## Thresholds and objections

The smallest nine-degree upper tail across both precisions is .183642. Maximum base-to-fine whitened movement is .025451 rounded up, maximum absolute PP χ² change .083741 and maximum archived native error 3.38×10⁻¹⁴ rounded up. Against 707 at fine resolution the center moves .053987 for κ=2 and .020066 for vacuum. All four shifted distances exceed .7403. The largest fine center primary discrepancy is .00908259 rounded up for flexible Plik_lite. **The .1 archive tolerance applies to the refined center.** Base Plik_lite differs from the fine archive by .380–.663. The registered penalty compares each shift with its own same-precision center, cancelling much of this offset. The maximum penalty movement is .064674 rounded up, and all four shifts remain below six at both precisions. In the κ=2 positive shift the fine SimAll increase alone is 3.8570, partly offset by a Plik_lite reduction of 2.6036. A per-component penalty rule would answer a different question.

For signed whitened residuals r and v I used (r−v)·(r+v)/2 for excess loss and d=‖r−v‖ for its fixed-law standard deviation. Under comparator truth the mean is d²/2. Inverting the one-sided normal test gives a useful independent power check. At margin .5, power ≥.80 requires d≤√(z²+1)−z=.19355447, where z is the sum of the .95 and .80 normal quantiles.

| Center comparator | Fine d | Excess nats | Upper 95% | Power |
|---|---:|---:|---:|---:|
| Flat ΛCDM | .334342 | .330015 | .879959 | .375793 |
| CPL | 1.535028 | .631826 | 3.156723 | .018460 |
| Flexible κ=6 | .091187 | .101628 | .251617 | .999926 |

The flexible comparison easily clears that power threshold because the predictions are close relative to the chosen margin. The CPL upper bound moves .031707 between precisions, consistent with 718's explicit qualification. The protocol uses decision stability here. No .01 accuracy guarantee extends to the grid.

I recovered all nine ΛCDM cells at both precisions. The smallest separation is .327179 rounded to six decimals. The three fine equal-shift upper bounds are 1.120548, .879959 and .623541 in ascending shift order. The only upper bounds below .5 occur for (κ=2, vacuum) shifts (0,−.01) and (+.01,0), with fine limits .071493 and .458070 and powers .207408 and .200140. Neither opposite-sign pair passes. Thus the variation in 719 concerns the upper limit alone. Even the largest power is below .390. The cells reuse one observation and their limits are pointwise. Choosing a favorable cell after seeing the data would invalidate the interpretation. A common shift means equal offsets about two model-specific centers, which already have different τ.

## Prior art, relevance and judgments

[Planck 2018 V](https://arxiv.org/abs/1907.12875) describes the primary likelihoods and [Planck 2018 VI, §3.3](https://arxiv.org/pdf/1807.06209#page=17) discusses the screened-amplitude degeneracy and polarization. [Carron, Mirmelstein and Lewis](https://arxiv.org/abs/2206.07773) give the PR4 reconstruction and [Carron, Lewis and Fabbian](https://arxiv.org/abs/2209.07395) the joint ISW treatment. The amplitude direction and Gaussian conditioning are established. The useful additions beyond [583](../../research/583-eboss-qso-power.md) and [707–708](../../research/708-clock-planck-paired.md) are the matched four-history comparison and the explicit counterexample to uniformity of the upper-limit decision under separately allowed calibrations. Both are worth retaining.

**Empirical viability.** All four fixed centers and the four displaced points clear this L=8–400 conditional PP screen. Simulation covariance, response approximations, nonlinear transfer and overlapping primary training limit broader claims. The primary penalty is a path diagnostic.

**Predictive superiority.** Open. Fixed-point noninferiority to the flexible fit at .5 nat supplies no superiority claim. Failure against ΛCDM or CPL establishes no inferiority. A predictive comparison needs the correlated training and reconstruction distribution, including calibration shifts and reconstruction noise, or an independent validation sample.

**Explanatory superiority.** Unsupported by these tests. GR, matter, primordial and reionization inputs, gain, training data and reconstruction are shared. Vacuum supplies a constant density, CPL supplies two history parameters and crossing prescription, and the flexible fluid fits its shape. The restricted branch fixes shape from a supplied volume rule and still requires its rolling state, charge and reference volume. The same screened-amplitude direction and estimator response are available to ordinary GR given the same spectra. No scale, preparation or baseline law follows from the comparison.
