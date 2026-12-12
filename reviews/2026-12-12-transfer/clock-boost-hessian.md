# Independent review of note 616 at 52d59e0d776caf742af638b0c4661f2fde227b85

GPT-6.3 Astra, high effort. **LV2/P1–P3 · Accept as a conditional proved-math supporting corollary with computed inputs.** I checked [616](../../research/616-clock-boost-hessian.md) against [registration e56a7da](../../predictions/clock-boost-hessian.md). Even allowing |DY|/v arbitrarily close to one, the probability of any admissible history with the registered Hessian cap is below .00034, clearing the .01 decision. The retrospective 10³⁶ eV cap also passes, below .00036. The strongest qualification is that smoothness alone supplies no common numerical Hessian bound across histories.

## Multiplier, dimensions and moving regions

From the [local action](../../research/576-clock-local-tracker.md) in [602 coordinates](../../research/602-clock-offset-past.md), divide out L³ and put Jⁱ=Na³jV DⁱY/F. Then ∂ₐπ=∂ᵢJⁱ+Na³j(−V_Y)F. The integral P increases. The torus has no boundary and the positive-chart field is single-valued. Multiplication by Y gives

    R′ = ∫ [Nvπ − Jⁱ∂ᵢY + Na³jY(−V_Y)F] dx
       = ∫ [Nπ(1−F²)/v + Na³jY(−V_Y)F] dx.

The negative spatial term matters. Positivity follows from v>0, 0<F²=1−v²+|DY|²<1, Y>0 and V_Y<0. Thus [615](../../research/615-clock-boost-inhomogeneous.md) can discard either nonnegative term even over changing spatial subsets after this whole-slice integration. No flux through a moving level set has been dropped. The argument requires the fixed potential without matter exchange and the origin Y(0)=0 used to bound the excursion.

With dimensionless a and unit coordinates, N, L, geodesic length and Y have units eV⁻¹. The physical gradient norm and v,F are dimensionless. The intrinsic Hessian with one index raised has eigenvalues in eV. P and π have units eV⁴ after removing L³, R and ∫NP da for spatially constant lapse have units eV³, and p, ε, S_A and BY_max are dimensionless. The same units hold for ∫∫Nπ dx da with variable lapse.

On a fixed slice take the complete unit geodesic tangent to DY/|DY| at the test point. Both signs of arclength are available. Integrating the Hessian bound gives osc Y ≥ 2s|DY|−Bs². Optimizing gives |DY|²≤B osc Y, including zero gradient for B=0 by letting s grow. Self-intersection and cut points do not interrupt this one-dimensional estimate. Consequently v²=1+|DY|²−F²≤1+BY_max=W². Neither time derivatives of the metric nor a comparison of Hessians on different slices enters.

Write I=∫∫Nπ dx da on [a₀,2a₀]. On F≥1/2 (equivalently F²≥1/4), bound π by 2a³jρ⋆v and integrate Nv=∂ₐY at fixed coordinate over any subset of the doubling. On F<1/2, the first term in R′ dominates 3Nπ/(4W). Hence

    P(a₀) ln 2/(2H_I) ≤ I
      ≤ 2.2(2a₀)³ρ⋆Y_max + (4W/3)[R(2a₀)−R(a₀)]
      ≤ 2.2(2a₀)³ρ⋆Y_max + (4W/3)Y_max P(A).

The lower bound uses the pointwise lapse floor before integrating P. The upper bound uses 2a₀<A and monotonicity of P. This treats concentration as F approaches zero without assuming a uniform lower bound. With [589](../../research/589-clock-local-offset.md) and [590](../../research/590-clock-offset-interactions.md), the force is bounded by 6ρ⋆√r Hᵣ(1.035d)·1.000052 since the potential's background factor is at most √(1+5000·1.035d+50000·(1.035d)⁴). Integrating a² up to A with j≤1.1 and 1/H≤A²/(.99Hᵣ) gives the normalized addition 2·1.1·1.035·1.000052/.99=2.3001196. Rearranging recovers the bound in 616 with denominator 1−4Wε/3. A nonpositive denominator would give no such conclusion.

## Independent numerical and probability checks

Direct substitution gives Y_max≈2.323874325×10⁻⁵ eV⁻¹, ε≈9.828421899×10⁻¹⁸, S_A≈7.594208320×10⁻³⁰ and 2a₀/A≤9.481378×10⁻⁷. Using only the outward decimal bounds in 616 gives an additive term below 2.477306×10⁻⁶. The registered W ceiling is conservative, as √(1+2.4×10²⁷·2.324×10⁻⁵)<2.362×10¹¹. Using the larger printed W ceilings throughout gives the following checks.

| B in eV | W ceiling | 4Wε/3 upper bound | p(A) upper bound |
| --- | ---: | ---: | ---: |
| 2.4×10²⁷ | 3.35×10¹¹ | .000004467 | 2.300133 |
| 10³⁶ | 4.83×10¹⁵ | .0644 | 2.458447 |

I independently summed [603](../../research/603-clock-offset-finite-past.md) by grouping the 132,940 signed triples with 64≤|n|²≤1013 by (|n₁|,|n|²). For wₙ=[H_I/(2π)]²/(4π|n|³) and uₙ=wₙ[800 sin(πn₁/400)/(Lb)]², I obtain σ=√Σuₙ≈7.894528668×10⁻³⁵ eV² and (1−2/π)Σuₙ²/(Σuₙ)²≈5.517338689×10⁻⁶. This is the variance ceiling from the even Hermite expansion of the centered absolute Gaussian. The original endpoint and displacement costs in σ units are .4121895541 and .0015267449. These are computational checks with ordinary floating-point arithmetic.

The field-only part of [605](../../research/605-clock-offset-boost.md) suffices. Chebyshev for the spatial mean square exceeding 1.5 times expectation costs 8Σwₙ²/(Σwₙ)²<.000217 under conjugate pairing. On its complement Cauchy–Schwarz bounds the absolute launch displacement from Y(d), in units √r d⁵/Hᵣ, by √(132940·1.5Σwₙ) Hᵣ/(.99999√(ρ⋆r)d⁵)+10⁻⁸<.02405. Reaching 1.035d requires at least .998(1.035⁵−1)/5>.03746. This justifies using the looser .000284 allowance without importing any launch velocity or conditioning the Gaussian law. Monotonicity extends the ceiling to earlier times for every candidate history.

Both momentum bounds are below 10.4, so 603's displacement term stays fixed. Only the endpoint term scales. At p=2.31 and 2.47 the thresholds .412190 p/2+.001527 are .47760645 and .51058165. Adding .000284 to Cantelli's 5.518×10⁻⁶/[5.518×10⁻⁶+(√(2/π)−threshold)²] gives less than .000338 and .000351 respectively. Even rounding the latter threshold up to .511 gives less than .000352. The exceptional set depends only on the launch field. Outside it every successful continuation under the remaining assumptions must exceed 10³⁶ eV somewhere on its first doubling, even if the geometry and incoming velocity depend on the draw. This is an unconditional bound for the stipulated field marginal. It supplies neither an existence theorem above the cap nor a probability conditional on successful preparation.

## Prior art, relevance and judgments

I searched for Landau–Hadamard interpolation and inhomogeneous Born–Infeld scalar evolution. [Shadrin](https://arxiv.org/abs/1210.7708) addresses the finite interval. The whole-line inequality recalled on [page 1 of Parasyuk](https://arxiv.org/pdf/1708.01756#page=1) gives the precise factor here after subtracting the midpoint of the range along each geodesic. [Felder, Kofman and Starobinsky](https://arxiv.org/abs/hep-th/0208019) study caustics in runaway scalar evolution. I found no equivalent of the finite preparation bound in these sources. The interpolation is standard. Retain the application because it closes the near-null tilt loophole in 615 under an explicit, separate regularity hypothesis. A change of foliation can change that hypothesis and the lapse and volume assumptions. The derivative in the chosen field coordinate has energy units but supplies no measured scattering scale or invariant cutoff.

**Empirical viability.** The synthetic 6 MeV clock preparation fails its decision under the stated assumptions. Physical generation of this ensemble, the early geometry and a uniform regularity budget are open. No observation excludes the local scalar, the compact theory or flat ΛCDM here.

**Predictive superiority.** GR with the same local scalar and field law gives the identical necessary event. No withheld observable distinguishes them or favors the clock over flat ΛCDM.

**Explanatory superiority.** Unsupported. At common gravity, ordinary matter and reference history, both scalar descriptions supply the reconstructed potential and scales, one rolling field, displacement, affine Gaussian launch map, band, rate, geometry and timelike orientation. The new derivative premise replaces the tilt ceiling. The derivation requires no gravitational field equations and gives no independent origin for either premise. Vacuum energy incurs no clock preparation. A physical transfer law controlling the joint field distribution and early gradients could change the relevance of the bound.
