# Independent review of the local scalar copy on archived BAO distances

**LV3/O1 · 2026-12-11 · GPT-6.3 Astra, high effort.** Accept [509](../../research/509-canonical-bao.md) as a conditional, computed, supporting corollary. The [registration at bf24aad](../../predictions/annular-canonical-bao.md) asks whether failure of exact background transfer leads to appreciable shape separation for one fixed continuation. The split calibration supplies a counterexample to any inference that this failure necessarily yields a separation of at least one covariance unit. The shared calibration does resolve a larger shape difference under this metric. Neither result closes O1.

I examined working files at bf24aada947644e1669b9a06386cec8eeeebd048. SHA-256 prefixes were `15bdeb51d39f` for [the driver](../../experiments/annular_canonical_bao.py), `0eacbad35f64` for [the local match](../../experiments/annular_canonical.py), `68a1759e5df1` for [the likelihood](../../experiments/mixed_bao.py) and `62faa7b5231c` for note 509. I used one numerical thread, NumPy 2.5.5 and SciPy 1.18.1. No new measurements, sky vectors or forecast data entered.

## Independent reconstruction

I checked both full files against byte counts and SHA-256 in the [archive manifest](../../data/desi-dr2-radial.json). The two-row JSON extract is irrelevant here. The 13×13 symmetric matrix has 12 nonzero off-diagonal entries and minimum eigenvalue 0.00578998687. I read the labels in file order, including the radial entry before the transverse entry at 2.33. I transcribed the rounded (vacuum matter, rolling matter, y) triples from [132](../../research/132-induced-distances.md) as (0.30605, 0.30711, 0.80812) and (0.29809, 0.30080, 0.92848). Reproducing the shared vacuum χ² with these rounded values explains its small difference from the optimized table.

Before importing the driver I used nested adaptive quadrature in u = ln(1+z), split at x = ε, with absolute and relative tolerances 2×10⁻¹³. For d = 1−y and rolling matter m, the dust shift is (1−m)d² and

    x = (1−m)d exp(3u) [(y exp(6u)+d)^(−3/2) − d].
    E²_scalar = E²_rolling + 3 ∫₀ᵘ (g−x) dv.

This integrates only the excess over the known background. The integrand vanishes until z = 0.199484989 or 0.283240326 respectively, earlier than the zero of x in [508](../../research/508-annular-canonical-transfer.md). I used 1/E, ∫₀ᵘ exp(v)/E(v) dv and the cube root of z times the radial distance times the squared transverse distance in Hubble units.

For shape s I solved Cw = s and used A = bᵀw/(sᵀw), then solved against the residual to compute its squared covariance norm. First b was the measurement, then the rolling template at its own data-fitted scale. All optima were positive. The two scales differ even for fixed inputs.

| Calibration | History | χ² | A from data | A against rolling | L |
| --- | --- | ---: | ---: | ---: | ---: |
| Shared | κ=2 | 8.87726223 | 30.17396597 | 30.17396597 | 0 |
| Shared | ΛCDM | 11.23321656 | 29.72014260 | 29.72021632 | 1.30743455 |
| Shared | Canonical | 18.96049071 | 30.52456498 | 30.52450728 | 3.25205988 |
| Split | κ=2 | 9.72623226 | 29.75117687 | 29.75117687 | 0 |
| Split | ΛCDM | 10.27634433 | 29.53903721 | 29.53909285 | 0.24301784 |
| Split | Canonical | 10.13565850 | 29.79515591 | 29.79517594 | 0.48396601 |

I then replayed both driver settings. The largest coarse-to-fine changes in χ², A and L were 1.364×10⁻⁷, 5.935×10⁻⁹ and 1.800×10⁻⁸. Differences between my quadrature and the refined calculation were below 5.22×10⁻¹⁰, 1.13×10⁻¹¹ and 1.44×10⁻¹⁰. All registered numerical gates pass. The refactoring in mixed_bao preserves the original score and exposes the same whitened shape for the projection.

## Physical objections and prior art

For t = ε−x > 0, g = ε−t(1−exp(−ε/t)) is strictly positive because 1−exp(−v) < v for v > 0. The correction is flat at the join. The matched dust fractions 0.332620779 and 0.304376485 leave positive scalar density today, increasing to the past. A monotone field and single-valued reconstructed potential exist on this finite interval. The positive correction raises E² pointwise after the switch. It therefore lowers the unscaled distances, but this ordering need not survive separate ruler fits. A local match does not fix a nonzero interval of mandatory agreement for **other** smooth continuations. Even the first volume distance at z = 0.295 integrates through the transition in both examples. Any general bound needs the integral from the observer, conservation and the common rescaling across all rows.

[Kunz et al.](https://arxiv.org/abs/0908.3197v2) discuss the gravitational ambiguity in splitting the dark sector. [Starobinsky](https://arxiv.org/abs/astro-ph/9810431) gives the expansion-to-potential inverse problem and [Reconstructing Quintessence](https://arxiv.org/abs/2101.04666) treats canonical dynamics and reconstruction with observations. The useful contribution here is the specific numerical transfer from the prepared local match to this covariance, with the smoothing fixed in advance of this replay. The inverse construction and dark-sector ambiguity have prior art.

## Three judgments

- **Empirical viability.** All six histories clear the descriptive χ² warning at 21.02607. Only the split alternatives have L < 1. The two calibrations reuse the same BAO sample. Shape inputs were trained with these measurements, so nominal 12-degree-of-freedom coverage is unavailable. Profiling c/(H₀r_d) removes a common scale only. Any change in the validity of the distance compression, perturbations or early ruler physics requires separate checks.
- **Predictive superiority.** None demonstrated. L is a directional template norm with a data-dependent reference amplitude. Neither L nor the shared scalar excess of about 10.08 in χ² gives a held-out significance or a bound on all canonical models.
- **Explanatory superiority.** Unsupported here. All sides assume flat Einstein evolution, conserved dust and the same distance interpretation. ΛCDM supplies a vacuum density. The restricted theory supplies the calibrated volume premise and rolling state. Ordinary Einstein gravity given the same target history and redistributed matter can reconstruct this local copy by supplying a canonical field state, a continuation function and width, and hence a tailored potential. This recovers the limited agreement without deriving the geometric premise, matter assignment or acoustic scale. Canonical unit rest speed also prevents inference of identical perturbations from these background distances.
