# Independent review of 707–708 · conditional Planck PR4 potential power

GPT-6.3 Astra, high effort, at `ba37ebe346a8db639af930689146ab07aa335945`. LV3/O1 and O2. I checked [707](../../research/707-clock-planck-pp.md) and [708](../../research/708-clock-planck-paired.md) against the protocols at `bfdc821` and `e28c4b4`. A failed native likelihood identity, response or residual mismatch, or changed threshold decision would defeat the corresponding claim. **Accept both numerical decisions under the fixed release law. Correct the covariance description in 707.**

## What the release conditions on

The [pinned wrapper](https://github.com/carronj/planck_PR4_lensing/blob/e08f1dc256f0c442662a708eb22e2cb488408fee/planckpr4lensing/iswlens_jtliks/lik.py) sets `cov_ttpp=0` and rescales the custom PPTT block accordingly. I measured exactly zero direct PP–TT covariance in **all nine** rows. Only the first two PP rows have direct PT covariance, with maximum absolute entries 0.00319017 and 0.00113242. TT still matters through TT–PT correlation. The TT columns of the conditional regression have row maxima 0.00104731 and 0.00026757. Retain the full 90 conditioning coordinates.

The wrapper rebins the joint covariance with PP edges [8, 40, 84]. Its `_edges2ls` gives inclusive 8–39 and 40–84. It then substitutes native PP observations, predictions and PP covariance with first windows 8–40 and 41–84, leaving the PT–PP entries in place. Thus L=40 belongs to different bins in the inherited cross-covariance and the native signal. This and the seven zero rows qualify the release approximation. The registered calculation correctly preserves it. Agreement with native quadratics cannot validate that approximation against the sky. A matched cross-covariance or joint simulations would address it.

## Independent replay and estimator checks

I verified the CLASS binary, training file and three PP hashes, the external revision and the two compatibility edits. I replayed all four cases serially with the pinned offline packages and one numerical thread. I also contracted the files directly from CLASS output before the project's reader converted them, using the same CLASS runs and release measurements. This tests the conversion and likelihood calculation independently of the driver, while sharing the physical solver and release calibration.

For q = L(L+1), CLASS CAMB-format lensed TT, EE and TE are q C/(2π) in μK², dT is q^(3/2) C^{φT}/(2π) in μK and dd is q² C^{φφ}/(2π), dimensionless. The latter two come from the unsmoothed output file. This follows from CLASS 3.3.4 `source/output.c` and agrees with the release weights. The trained gains are 1.0008853371 and 1.0007203791 in rolling and vacuum order. Both training and the wrapper divide the primary spectra by gain squared. PT and PP have no direct gain factor. Their estimator responses still depend on the calibrated primaries.

I rebuilt the PT response from the TT, EE and TE derivative matrices acting on theory/fiducial ratios, normalized by their summed row weights. The matrices cover reconstructed L through 99 and primary multipoles through 2048. The wrapper uses unit response beyond 99 in the sky window through 118. My first check omitted this padding and stopped on incompatible array lengths. Restoring the release convention resolved it. For PP I added the four linear correction windows to the direct dd projection, subtracted the fiducial correction and divided by the released bandpower divided by its measured amplitude. The correction tables extend to 2500. TT, EE and TE have last nonzero weight at 2048, PP at 2500 in band one and 2499 elsewhere. Across all cases the largest absolute difference from any wrapper prediction was below 1.5 × 10⁻¹⁵ in amplitude units.

With x = (TT, PT) and p = PP, I formed B = C_px C_xx⁻¹, e = residual_p − B residual_x and S = C_pp − B C_xp explicitly. The symmetrized full covariance has minimum eigenvalue 0.00161108 and the original maximum asymmetry is 9.67243 × 10⁻¹⁴. Solving with S reproduces all 18 refined signed residuals to the printed precision. Cholesky whitening of S agrees with all 36 archived entries within 4.9 × 10⁻¹³. Both native checks agree within 3 × 10⁻¹⁴ in the driver. A separate marginal calculation in the original bandpower units also agrees within 10⁻¹².

| Fixed history | Base χ² | Refined χ² | Refined tail, 9 df | Refined marginal χ² | Whitened movement | Absolute χ² change |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| κ=2 | 10.08757948 | 10.03660947 | 0.34752961 | 9.82773680 | 0.02355852 | 0.05097000 |
| Flat ΛCDM | 9.31698385 | 9.28348537 | 0.41152831 | 9.07568705 | 0.02308627 | 0.03349848 |

Both pass 0.025, 0.05 and 0.2 respectively. The vacuum movement rounds to 0.023086 at six decimals, or 0.023087 as an upper bound. The archived vectors suffice to recompute the paired comparison. Recovering the covariance itself requires the release.

## Paired decision and scope

For frozen whitened predictions r and v, the loss difference is (v−r)·[Y−(r+v)/2]. The observed conditioning vector cancels because B and S are common. The model-dependent conditioning predictions remain. Under identity Gaussian noise the variance is d² = ‖v−r‖² and the mean under v is d²/2. Inverting the one-sided test gives the quoted upper bound and power. I used the direct residuals above and checked the archived driver separately.

| Precision | d | Loss, nats | Upper 95% | Power at 0.5 | 0.125 | 0.03125 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Base | 0.36921022 | 0.38529781 | 0.99259458 | 0.31731626 | 0.06799411 | 0.04050822 |
| Refined | 0.36872300 | 0.37656205 | 0.98305742 | 0.31804108 | 0.06808487 | 0.04053918 |

The largest movement is 0.00953716 in the upper bound, below 0.01. Neither precision clears any margin or reaches 0.80 power. By Cauchy–Schwarz a perturbation of norm s changes the contrast by at most ds. Reaching 0.5 at refined precision requires 1.310082 units in the favorable direction, with a strict pass requiring more. Shifting the true mean changes expected loss. Moving the observed bound requires shifting the realized data with predictions and covariance held fixed.

**Prior art and relevance.** [Carron, Mirmelstein and Lewis](https://arxiv.org/pdf/2206.07773v2) describe reconstruction, linear response and bias corrections. [Carron, Lewis and Fabbian](https://arxiv.org/pdf/2209.07395v2) treat the cross response and joint covariance. The release specifies the actual numerical conventions. Gaussian conditioning and the paired normal contrast are standard. The useful contribution is the fixed-history PP check beyond 444 and its precision limit. Both are supporting, computed, conditional corollaries worth retaining.

**Empirical viability.** Both nominal histories clear this nine-band conditional screen on L=8–400. The marginal statistic reuses those bands. Estimator calibration, simulation covariance, HMcode accuracy and overlapping primary training limit broader inference.

**Predictive superiority.** Open. The retrospective contrast certifies neither noninferiority nor inferiority. The reported coverage presumes fixed predictions and known conditional covariance. Joint training and reconstruction mocks would be needed for a predictive claim.

**Explanatory superiority.** Unsupported here. Both use the same GR light propagation, matter, primordial preparation, calibration and reconstruction. Flat ΛCDM supplies a vacuum density. The restricted branch supplies the rolling mode, charge and reference volume. The same spectra fed to the GR estimator reproduce the same responses without a geometric interpretation. Neither statistic derives the candidate's inputs or eliminates a baseline law.
