# Independent review of the finite radial acoustic pair

**Revision examined** `74ce16dec74a7ddc38f49fae01ce5745e32c354e`. GPT-6.2 Astra, high effort. D45 asks whether replacing the pointwise radial distance by an ideal finite acoustic separation allows the unconditional pass fraction to reach 1% on either registered mesh. I used the previously verified history generator, read the original DESI vector and covariance directly, and implemented the pair response and global exclusion independently. The known point-distance and transverse screens motivated the registration. The same measured data and simulated labels appear throughout. [Registration](../../predictions/everpresent-finite-ruler.md) · [Generator review](independent-computation.md)

**Verdict.** Accept the computed, conditional extension of D45. Zero of 4096 histories passed on each mesh. Each two-sided 95% Wilson upper endpoint is 0.09370% for the specified ensemble with the observed data fixed. This result is worth recording because the transverse screen alone admitted over 1% on both meshes. The pair prescription tests a specific way that finite radial resolution could change that decision.

## Pair geometry and domain

With ordinary photon geodesics and matter redshifts, the radial comoving coordinate in units of c/H₁₀₀ is F(z) = ∫₀ᶻ dz′/h(z′), with h = H/H₁₀₀. Write A = c/(H₁₀₀ r_d) and G(δ) = F(z + δ/2) − F(z − δ/2). An exactly radial comoving separation of one ruler requires G(δ) = 1/A. The predicted radial coordinate p = 1/δ equals A times the mean of 1/h across the segment. As its width shrinks, p/A tends to 1/h(z). Aging and expansion between emission events enter through F. Redshift symmetry of the endpoints about the chosen effective redshift is an additional modeling assumption.

For a surviving history both endpoint contributions to G′(δ) are positive, so A(p) = 1/G(1/p) increases strictly. Its physical domain ends at the first boundary z−δ/2=0 or z+δ/2=z_max. Every observed-coordinate interval used below is positive and maps to endpoints strictly inside the computed history.

## Independent whole-interval test

I integrated the piecewise-linear reciprocal h with SciPy's piecewise-polynomial antiderivative. I omitted the isotropic row, kept the released 12-by-12 marginal covariance C, and used T = 16.271041003. Profiling all radial coordinates gives the transverse quadratic using the six-row marginal covariance. Its sublevel set is an interval in A or the empty set. I widened the threshold for this computation by 10⁻⁸.

For any acceptable prediction p, Cauchy–Schwarz implies |pᵢ−yᵢ| ≤ √(T Cᵢᵢ) for every row. For each radial row I evaluated A(pᵢ) at the two ends of this measurement interval. Its image bounds every admissible inverse ruler for that row. I expanded each radial bound by 10⁻⁸ in A before intersecting the bounds with the transverse interval. A positive gap rejects the entire conditional ruler range independent of any local optimization.

| Outcome | Coarse | Refined |
| --- | ---: | ---: |
| Dynamics crashed | 2556 | 2770 |
| Transverse quadratic excludes all A | 1425 | 1219 |
| Individual radial bounds empty the intersection | 114 | 106 |
| Full covariance excludes remainder | 1 | 1 |
| Witnesses / unresolved | 0 / 0 | 0 / 0 |

The smallest positive gap between lower and upper bounds for the third row was 0.06995 coarse and 0.06455 refined. Label 100248 was the sole survivor of these necessary conditions on both meshes. For this label I bounded the residual box using monotonicity of all twelve predictions. At each interval midpoint I set r = p−y and n = C⁻¹r. Every acceptable residual x must have nᵀx / √(nᵀCn) ≤ √T. The minimum of nᵀx on the enclosing box uses the lower endpoint of each component with positive coefficient and the upper endpoint with negative coefficient. Brent inversions with absolute redshift tolerance 5 × 10⁻¹⁵ supplied the radial endpoints. For coarse A ∈ [16.27547115, 16.61093796], a single bisection gave margins above √T of 1.03520 and 0.78624. For refined A ∈ [16.29576496, 16.59531766] the undivided interval gave a margin of 0.20855. These checks cover every admissible A numerically. They provide no formal floating-point enclosure.

A separate smooth-vacuum quadrature with Ωm = 0.29746182 and a reprofiled common ruler gave χ² = 9.972969 at c/(H₀ r_d) = 29.51046 for the twelve coordinates. The registered ceiling retains its original 13-row calibration. The two stochastic meshes use paired draws, and their unequal survival rates leave the continuum law unresolved.

## Prior art and reopening

Linder studied finite redshift resolution and the consequences of rapidly varying expansion for radial BAO. DESI DR2 fits galaxy and quasar correlation multipoles estimated from weighted pairs in separation and orientation bins. The forest uses flux correlations and quasar–forest cross-correlations. The collaboration reports fitted distances at effective redshifts chosen to summarize statistical weight. These studies establish prior art both for the finite-resolution concern and for the survey measurement procedure. The numerical contribution here is the paired, fixed-ensemble stress test. [Linder, Phys. Rev. D 75, 063502](https://doi.org/10.1103/PhysRevD.75.063502) · [DESI DR2 III.1–III.3](https://arxiv.org/html/2503.14738v3#S3) · [Model-specific prior studies](literature.md)

A survey-level inference needs the distribution and weights of pair midpoints, separations and orientations for each tracer, the fiducial mapping, reconstruction and fitting response, and the corresponding forest response. Mock recovery against the released statistic would distinguish a validated transfer from an assumed smoothing rule. A new simulation law or physical prior on amplitude changes the ensemble question and needs its own registration. Neither an accelerated background nor its rare shape agreement supplies dynamics for material clocks or a universal causal speed.
