# Independent review of the 6dFGSv velocity comparison

**LV3/O1 · 2026-12-11 · GPT-6.3 Astra, high effort.** Accept [523](../../research/523-sixdf-velocity.md) as a supporting, conditional computation. No blocking finding. Both refined endpoints clear the retrospective [screen](../../predictions/sixdf-velocity-summary.md). The largest separation is 0.0594 of the smaller quoted width. The survey response remains unverified, so O1 stays open.

I checked registration `0bc6ad44a81b1cf68f071b46ecba02be2eb71887` and the following working files by SHA-256 as the branch advanced through `7d4b2ae`. I used no BOSS observations or archive.

| File | SHA-256 |
| --- | --- |
| [Velocity driver](../../experiments/sixdf_velocity_summary.py) | `55f4ec80baf0f0cae75fcdb37ae19552fbd39e76171d67ff67df1dec0462ada0` |
| [Shared spectra](../../experiments/boss_primary_growth.py) | `ef61557d32114706facd70b3320a0db58d78225c1e1184d716715028fde6ea07` |
| [Manifest](../../data/sixdf-velocity-summary.json) | `7550663126bed8c54f719a8d4f5b3ab2a1fa09e5a23e4f0de40f93c86b4a6747` |
| [Working note](../../research/523-sixdf-velocity.md) | `d8fd72f112fd4223621fe4278fe09b9c017f7c1de7f387f67339bed477aea4f9` |

## What the paper establishes

The supplied [Johnson et al. v2 PDF](https://arxiv.org/pdf/1404.3799v2) is dated 7 October 2014 and matches the manifest digest. The [journal issue](https://doi.org/10.1093/mnras/stu1615) is dated 11 November 2014. Table 3, final row, columns 2–3 gives ML 0.424 and median 0.428 with limits [0.360, 0.507] for 6dFGSv alone. Section 5.1 places 34% posterior mass on either side of the median within these limits. The widths have no guaranteed Gaussian interpretation. Section 2 describes 8,896 Fundamental Plane galaxies with CMB-frame cz below 16,120 km/s. Zero redshift is the spectrum evaluation convention in Eq. (3), distinct from the galaxies' redshifts.

Sections 3.2–3.5 and 5.4 model the covariance of gridded magnitude fluctuations. Equation (27) rescales the fiducial velocity-divergence power by the squared growth-amplitude ratio, with one amplitude across the range for the last row. The reference uses GR and Planck ΛCDM with Ωm = 0.3175, Ωb = 0.0489, σ₈ = 0.8344, nₛ = 0.9624, w = −1 and H₀ = 67 km/s/Mpc. The velocity calculation uses velMPTbreeze, pair geometry and grid damping. Section 5.4 mentions 10 h⁻¹ Mpc smoothing in its discussion of combining samples. Avoid assuming the separate §5.2 smoothing choice of 20 h⁻¹ Mpc for this row.

The single-survey fit varies fσ₈ and σᵥ. Section 5.2 gives 0–1000 km/s for all σᵥ priors. Sections 3.6 and 5 describe marginalizing a Gaussian magnitude offset of width 0.2. The general uniform-prior statement in §3.1 supplies no numerical bounds for the single growth rate. The flat [0,100] prior in §5.3 concerns power amplitudes. Transformed through A ∝ (fσ₈)² it would weight positive fσ₈ linearly. Table 3 gives no reason to impose that transformed prior. Section 4 supports truncation near 0.15 h/Mpc. Section 5.2 gives 0.0005–0.15 h/Mpc for its integral, while the §5.3 bins span 0.005–0.15 h/Mpc. Section 5.4 does not resolve the exact lower limit for the single amplitude. The note preserves that ambiguity correctly.

## Replay and numerical challenge

I ran the driver serially using the requested Python with `-B`, OMP, OpenBLAS and MKL each set to one, and CLASS 3.3.4 matching [primary_matching](../../data/class-growth.json). The refined coordinates come from the pinned training archive. Since ln a = −ln(1+z), the sampled offsets are 0, −h, −2h and the backward sign is correct. The common radius in CLASS units is 8 H₀/68 for H₀ expressed in km/s/Mpc. All residuals use 0.068. The maximum coarse-to-fine fractional shift was 0.00033634 against a tolerance of 0.002.

| Power and radius | Rolling | Flat ΛCDM | Signed widths in that order | Separation |
| --- | ---: | ---: | ---: | ---: |
| Cold plus baryons, own | 0.41466569 | 0.41546345 | −0.19609, −0.18436 | 0.01173 |
| Total, own | 0.41296265 | 0.41376035 | −0.22114, −0.20941 | 0.01173 |
| Cold plus baryons, common | 0.41821168 | 0.41417429 | −0.14395, −0.20332 | 0.05937 |

I reran CLASS with the same inputs and independently integrated in physical Mpc using Simpson quadrature in k, a sine/cosine top hat and a quadratic interpolant in ln a. All fractional differences were below 5.3×10⁻⁶. Extending the output list to five equally spaced ln a samples through −0.020 and differentiating a quartic gave at most 0.000378 fractional change relative to the registered fine result. Most of that shift was already present using only the first three points of the extended output. The small endpoint contrast is sensitive to the requested output range. The weak-resolution decision survives. These checks share one solver and do not establish a bound on its physical error.

## Relevance, objections and judgments

[Adams & Blake (2017)](https://arxiv.org/abs/1706.05205) model the density–velocity cross-covariance and [Adams & Blake (2020)](https://arxiv.org/abs/2004.06399) extend this to joint redshift-space and velocity inference. Both reuse 6dF data. Count this application to the two fitted points as a useful corollary. Neither those studies nor the five bins supply independent repeats here.

**Empirical viability.** Both points pass a descriptive comparison to the published compression. For scale-dependent growth, the rms derivative weights modes with density power and a squared spherical window extending past the velocity cutoff. The survey fits an amplitude to a projected velocity covariance. Reopen absolute coverage with a validated velocity template and window, nonlinear corrections, zero-point and dispersion treatment, physical initial modes and training uncertainty including overlap.

**Predictive superiority.** Unsupported. The exercise is retrospective, the separation is weak and even its direction changes at fixed physical radius. That third row probes sensitivity to a changed observable.

**Explanatory superiority.** Unsupported by this comparison. With the same gravity, primordial spectrum inputs, species, initial-mode prescription and distance calibration, flat ΛCDM obtains the same screen outcome using vacuum closure. The restricted branch adds its rolling law and fitted present coordinate. Neither derives the primordial normalization or the velocity estimator calibration.
