# 616 · Removing the early tilt bound with a spatial derivative test

**LV2/P1–P3.** [Protocol e56a7da](../predictions/clock-boost-hessian.md). Retain [615](615-clock-boost-inhomogeneous.md) without its tilt condition. Let B bound the operator norm of the intrinsic Hessian of Y in the physical spatial metric during the first doubling only. Since Y has dimensions of inverse energy, B is an energy. The reference 2.4×10²⁷ eV is a stress test for this derivative, with no asserted relation to the cutoff of a local effective action.

## A geometric interpolation estimate

On each compact boundaryless slice start a unit-speed geodesic along the spatial gradient at a point with gradient magnitude p>0. For the restricted function y(s), |y″|≤B, so y(s)−y(−s)≥2ps−Bs² for s≥0. Completeness allows s=p/B even past a cut point. Since 0<Y≤Y_max this gives p²≤B Y_max, with p=0 forced when B=0. This is the elementary derivative interpolation argument related to [Landau–Kolmogorov inequalities](https://arxiv.org/abs/1210.7708). It has no injectivity-radius loss. The square-root identity then gives

    v ≤ W = √(1+B Y_max)

regardless of the ratio of spatial to normal derivative.

## Split by the radicand

Use the positive multiplier R from 615. On F≥1/2 one has π≤2a³jρ⋆v. On F<1/2 the first term in R_a is Nπ(1−F²)/v≥3Nπ/(4W). Integrating the first region along normal lines and the second over the whole slab gives

    p(A) ≤ [2.3001196 + 2.2 (2a₀/A)³ ε/S_A] / [1−4Wε/3],

when the denominator is positive. Here p(A) denotes 615's normalized total momentum, unrelated to the pointwise derivative above. No uniform lower bound on F is used. If strict timelikeness fails before this argument applies, the proposed clock has already failed.

Use Y_max<2.324×10⁻⁵ eV⁻¹, ε<10⁻¹⁷, 2a₀/A<9.49×10⁻⁷ and S_A>7.59×10⁻³⁰. At the registered B, W<3.35×10¹¹ and p(A)<2.31. Even for B=10³⁶ eV, a retrospective strengthening, W<4.83×10¹⁵ and p(A)<2.47. Therefore 603's necessary T/σ is below .511 using 2.47 in place of 2. With variance ≤5.518×10⁻⁶ and mean √(2/π), the exceptional set including the launch envelope has probability below .00036. Outside that set **any** successful history under the remaining assumptions requires an intrinsic Hessian exceeding 10³⁶ eV somewhere during the first doubling. This is a necessary condition with no assertion that exceeding it is sufficient.

**Judgments.** Conditional mathematical draft pending review. The statement is covariant within the chosen slices. Refolding spacetime into different spatial slices can change the Hessian, the normal speeds and the lapse and volume hypotheses. Neither this derivative nor the ordinary spatial wave number is by itself a scattering energy. This does not exclude regular scalar dynamics or identify an empirical violation. GR with the same field and prior has the same obstruction, without predictive or explanatory gain over vacuum.
