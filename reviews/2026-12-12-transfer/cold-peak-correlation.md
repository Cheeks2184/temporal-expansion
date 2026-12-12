# Independent review of the redshift-one excursion bound

**LV2/P2 · 2026-12-12 · GPT-6.3 Astra, high effort.** I reviewed [556](../../research/556-cold-peak-correlation.md) at `0a11221fbd56548a954f696847a4e575ae78c6f0` against [110dd70 and its amendment 84e45fb](../../predictions/cold-peak-correlation.md) and the [original strict threshold](../../predictions/cold-crossing-risk.md). **Accept as a conditional computed supporting corollary.** The amended test makes a globally regular cold map untenable by z=1 for the vacuum calibration. The rolling case remains inconclusive. Keep the original failed stability check visible.

## Normalization and alias sign

For a standard normal X use the orthonormal basis Heⱼ/√(j!). Integrating −(φ Heⱼ₋₁)′ over (t,∞) gives the centered indicator coefficient bⱼ=φ(t)Heⱼ₋₁(t)/√(j!) for j≥1. The product generating function for two normals has expectation exp(ρuv) after Gaussian normalization, so equal degrees contribute bⱼ²ρʲ with no further factorial. Parseval gives Σ bⱼ²=p(1−p), which also dominates the absolute covariance series even at |ρ|=1. Stationarity reduces the double volume integral to the mean over one separation. Degree one vanishes there because the zero mode is absent, but its square must still be deducted from the residual variance. The driver does both correctly.

Let K have the signed lattice law given by the normalized spectral weights. Then Mⱼ is the probability that j independent draws sum to zero. The unshifted grid average Qⱼ is the probability that the sum vanishes **modulo n in all three coordinates**. This proves Qⱼ≥Mⱼ≥0 even for odd j and negative pointwise correlations. A shifted grid would introduce phases. Since 4×31<128, all four grids integrate degrees one through four exactly. As a separate odd-power check, Q₅(128)−Q₅(160) was +9.238×10⁻¹¹ rolling and +9.228×10⁻¹¹ vacuum at fine resolution. The second grid is exact at degree five since 5×31<160.

For even m and j≥m, ρʲ≤|ρ|ᵐ. Charging all coefficients from m onward to Qₘ thus increases the variance bound. Cauchy–Schwarz gives Pr(V>0)≥p²/E[V²], which decreases as the variance allowance increases. Aliases can only weaken this bound in exact arithmetic. No monotone convergence in n or extrapolation from successive grid differences is required. The implication from V>0 to failure uses the growing, irrotational Newtonian dust comparison of [554](../../research/554-cold-focusing.md) with λ≥3/2 and the [555 ensemble](../../research/555-cold-crossing-risk.md).

## Numerical challenge

I used one numerical thread, `/home/joshua/.cache/uv/archive-v0/LmjxAna0UB1xBna8/bin/python -B` and `/tmp/temporal-class-334/class_public-3.3.4/class` matching the [local binary checksum](../../data/class-growth.json). No sky data were accessed. I shared 542's CLASS transfer routine, enumerated 132,940 signed vectors on 793 shells independently, and used an unnormalized forward real FFT of the full weight cube on each grid. I counted the two endpoint planes once and the remaining planes twice. I checked the zero mean and the second moment against the sum of squared normalized weights.

I discarded an initial reviewer recurrence with an incorrect factorial ratio. For the final comparison I evaluated Heᵣ by the explicit finite sum of (−1)ˢr! tʳ⁻²ˢ/[2ˢs!(r−2s)!] using 60-digit decimal arithmetic for the polynomial, with p from erfc. I replayed the [driver](../../experiments/cold_peak_correlation.py) checks on the identical in-memory transfer arrays. All 32 bounds agreed within 3.4×10⁻¹⁶. Fine results below are rounded to nearest. All downward roundings in 556 agree.

| Calibration and m | 128 | 160 | 192 | 224 |
| --- | ---: | ---: | ---: | ---: |
| Rolling 16 | .931517301 | .933930289 | .934292652 | .934330134 |
| Rolling 32 | .933238320 | .937037709 | .938145920 | .938470978 |
| Vacuum 16 | .945660966 | .947496739 | .947772409 | .947800905 |
| Vacuum 32 | .946978071 | .949869216 | .950712206 | .950959312 |

**Minor wording point.** The maxima over both orders and transfer resolutions for 128→160 were .003799389 and .002891144 to nine places. Label .003800 and .002892 as upward roundings or give the extra digits. Both maxima exceed .002, although vacuum order 16 alone moved only .001835773. The retrospective 192→224 maxima were .000325057 and .000247106. Switching transfer resolution moved any bound by less than 2.8×10⁻⁷ and never changed a decision at fixed grid and order.

Only vacuum m=32 exceeds .95 on **both** amended grids at both transfer resolutions. It was below .95 on both original grids. The .002 movement tolerance is a stability check, not an uncertainty to subtract from a conservative lower bound. The calculation lacks interval certification and does not propagate physical calibration uncertainty. A bound at or below .95 gives no converse, and the actual rolling failure probability could exceed the vacuum one.

## Prior art, relevance and judgments

[Marinucci and Rossi, §6 and Remark 6.1](https://arxiv.org/pdf/1405.3449) treat Hermite expansions of excursion measures and removal of the linear term for spherical eigenfunctions. [Trefethen and Weideman, Eq. (3.17) and Corollary 3.3](https://people.maths.ox.ac.uk/trefethen/publication/PDF/2014_149.pdf) give periodic aliasing and band-limited exactness. The finite-box application combines these familiar ideas with positive convolution weights. It is worth recording because it changes one decision from 555 without an independent-pixel assumption or an asymptotic Gaussian law for V.

- **Empirical viability remains open.** This tests global regularity of a shared dust approximation in a synthetic 1000 Mpc/h box, with 0.05–0.20 h/Mpc growing input. It measures neither a survey bias nor a failure of either background.
- **Predictive superiority is unsupported.** The fixed spectra differ and the one-sided bounds do not order the true probabilities. No withheld observation was scored.
- **Explanatory superiority is unsupported.** Flat ΛCDM recovers the same inequality given the same spectrum, Gaussian phases, periodic volume and growing dust assumptions. The restricted construction derives no additional input here. The remaining P2 question is how post-crossing mass and velocity changes propagate to observables.
