# Independent review of 691–692 · CMASS void uncertainties

GPT-6.3 Astra, high effort · 2026-12-12 · reviewed `ac5b986e30e6800eb747ef29fb46f6181491d4cd`.

**LV3/O1 verdict.** Accept [691](../../research/691-clock-void-redshift.md) and the center scores and independent rounding experiment in [692](../../research/692-clock-void-error.md) as conditional computed supporting corollaries. Qualify the claim about straddling the cutoff. Both total-matter rows straddle it in the specified independent boxes. Neither does under dilution when the components must reproduce the Table 3 totals by quadrature. A reversal of the simultaneous screen or a corrected journal table would have changed the assessment. I found neither.

## Evidence and selection

I matched the SHA256 in 691 for [arXiv v2](https://arxiv.org/pdf/2205.06258v2) and independently read the typeset [Woodfinden et al., MNRAS 516, 4307–4323](https://doi.org/10.1093/mnras/stac2475) via the [INSPIRE journal PDF](https://inspirehep.net/files/66c467e2a61483991aa3b03f3ffc9f59), SHA256 `7977c69a717f1c4c194d28ee18a28e037e16144d9c057f0ca76d60f9ce1b7117`, CC BY 4.0. Tables 1 and 4 agree with every selected redshift, mean, asymmetric error and correlation in the [driver](../../experiments/clock_void_redshift.py). MGS, two LOWZ and two CMASS bins exhaust the selection. The sixth row credits Nadathur et al. and repeats [690](../../research/690-clock-void-lrg.md). Disjoint void-center bins do not guarantee independent galaxy pairs.

The journal retains the conflict. Table 3 (p. 4318) gives growth statistical and total widths .084 and .086, dilation .019 and .020. Table 4 (p. 4321) gives .64 ± .077 and .642 ± .012 with ρ = −.158. Section 5 (pp. 4316–17) calls Table 4 the final results and identifies ρ as statistical, with uncorrelated systematics assumed. The table caption alone does not specify total errors. Even .0775 is below .0835. A search by DOI, title, erratum and both widths located no authoritative reconciliation. Preserve both readings as alternatives for one observation.

The [selection](../../predictions/clock-void-redshift.md) is unchanged since `50978ee`. The [retrospective protocol](../../predictions/clock-void-error.md) at `15e650b` already records the conflict before the results commits. Git establishes ordering, not when the analysts first saw the paper.

## Independent replay

I used one numerical thread, archived predictions only and no CLASS run. The training archive hash matches the loader. For flat geometry F = D_M H/c = F_fid α⊥/α∥, a positive rescaling preserving the sign of ρ. The lower-redshift sample in each derivative pair is later in ln a, so the code subtracts in the correct order for dσ₈/d ln a. The explicit radii select total then cb at 8 h⁻¹ Mpc. Coarse predictions are absent from the table. I checked the movement assertions in code but cannot certify the quoted movements.

I independently rotated the model-minus-summary pulls into sum and difference coordinates, Q = (x+y)²/[2(1+ρ)] + (x−y)²/[2(1−ρ)]. Use the upper width for positive residuals. The six-place means in 691 give the following results.

| z | Rolling total Q | Vacuum total Q | Rolling cb Q | Vacuum cb Q |
| ---: | ---: | ---: | ---: | ---: |
| .15 | .09732 | .09629 | .09238 | .09104 |
| .26 | .99300 | .61231 | 1.00333 | .62287 |
| .35 | 1.81554 | 2.46853 | 1.84795 | 2.50226 |
| .47 | 2.93609 | 3.60667 | 2.89830 | 3.57070 |
| .54 | 6.75930 | 6.63129 | 6.63097 | 6.50530 |

At .35 both displayed total scores in 691 are one last digit lower than rounding this replay. Half-unit prediction rounding allows [1.815446, 1.815632] and [2.468406, 2.468651], compatible with the note. Using both smaller errors changes only .15, with Q ≤ .20444. The last row's growth pulls in table order are −2.4060, −2.2731, −2.3808 and −2.2474. Both coordinates are low there, so negative ρ increases Q. The .69 growth sign is positive. Only .54 crosses either pointwise threshold in the selected rows. The separate Bonferroni limits are 2.80703377 and 9.21034037. Each family passes for each proxy. This gives no common 95% guarantee across families or histories, and the asymmetric Gaussian calibration is approximate.

## Retrospective challenge to the rounding interpretation

I reproduced the [error driver](../../experiments/clock_void_error.py) and independently evaluated the two monotone extremes with its finer means. For negative ρ and positive data-minus-model residuals the score increases with both magnitudes and |ρ|. Independent rounding therefore allows a simultaneous extreme of all three, including the repeated denominator. At .086, ρ = −.158(.084/.086)(.019/.020) = −.1466093 under dilution. This transfers a correlation to the printed F error. It does not reconstruct an exact covariance from unrounded data.

| History | Q at .077 | Q at .086 unchanged / diluted | Independent .086 diluted range |
| --- | ---: | ---: | ---: |
| Rolling total | 6.75932 | 5.53336 / 5.48402 | 5.01956–5.99859 |
| Rolling cb | 6.63095 | 5.43000 / 5.38133 | 4.92160–5.89090 |
| Vacuum total | 6.63136 | 5.51585 / 5.45668 | 4.94931–6.02368 |
| Vacuum cb | 6.50540 | 5.41422 / 5.35587 | 4.85342–5.91763 |

All four central joint decisions reverse. At .077 only vacuum cb straddles 5.9915 (5.95151–7.10960). At .086 the unchanged ranges for rolling and vacuum total are 5.09623–6.00779 and 5.04205–6.03462. Both cb maxima are below 5.929. Only vacuum cb straddles 1.96 in growth at .086 (1.94276–2.08244). Across all boxes |pull| < 2.488 and Q < 7.330. These support the original simultaneous decisions with other rows fixed.

**Objection and disposition.** The independent boxes deliberately allow incompatible errors. Table 3's caption gives two systematic contributions per coordinate. At printed centers the quadrature widths are .08627224 and .02016482. With half-last-digit tolerances the growth total must be at least √(.0835²+.01125²+.01605²) = .08576955. Its statistical fraction is at most √[1−(.01125²+.01605²)/.0865²]. The corresponding dilation fraction is at most √[1−(.00285²+.00605²)/.0205²]. Multiplying both by .1585 bounds |ρ| below .145932 under dilution. Even the printed diluted coefficient slightly exceeds this bound because the printed ratios were formed after rounding.

Using these separate upper bounds, F error ≥ .0115, means ≤ (.6425,.645) and lowering each archived prediction by another .0000005 gives Q < 5.914 rolling total and < 5.932 vacuum total under dilution. At unchanged |ρ| ≤ .1585 the bounds are 5.975 and 6.005, respectively. The latter alone is inconclusive. As an additional conditional check, at fixed .54 in a flat matter-plus-vacuum fiducial with Ωₘ = .31, midpoint integration with 10,000 intervals gives F_fid = E(.54)∫₀^.54 dz/E(z) ≈ .63371844, E² = .31(1+z)³+.69. Then the F width is at least F_fid √(.0185²+.00285²+.00605²) ≈ .0124663, giving unchanged Q < 5.871 and < 5.828. This last check assumes the stated rescaling at the printed redshift. It supplies no corrected measurement. The marginal exception remains possible, e.g. growth .6351 with width .08627224 gives vacuum cb 1.9490. Keep the registered boxes as outer stress tests and avoid interpreting every crossing as attainable by a common estimator.

## Relevance, prior art and judgments

- **Empirical.** Both histories pass these absolute summary screens. Woodfinden et al. already compare the measurements with ΛCDM. [Radinović et al.](https://arxiv.org/abs/2407.02699) show that void selection itself responds to AP distortion. The new comparison transfers two fixed histories through a shared compression. Validation of their nonlinear profiles, reconstruction and selection remains open.
- **Predictive.** No superiority established. No void parameters were refitted. The proxies share data, the .54 stress is retrospective, and neither joint sampling with training nor a calibrated comparative loss is supplied. Keep O2 open.
- **Explanatory.** Unsupported for this comparison. Give flat ΛCDM the same GR, matter, primordial calibration, void templates and mock error model. Its vacuum density replaces the rolling sector with its charge and reference volume. Neither history derives the estimator response or resolves the discrepant errors. Reopen with reconciled unrounded means, widths and covariance or a validated response for both histories.
