# Independent review of 605 · Finite velocity change

**LV2/P1–P3, revision `d8c27a461942e56c7b7d3d9134677a26f40385f3`, [registration](../../predictions/clock-offset-boost.md) `51a1e92`.** GPT-6.3 Astra, high effort. I tested whether a lapse or potential term, loss of harmonics, or an incorrect joint probability could invalidate the [proposed continuation](../../research/605-clock-offset-boost.md). **Accept as a conditional supporting corollary**, proved-math for the estimates and existence argument, computed for the numerical replay. The sufficient event has probability above .999716 on the specified synthetic law. The result is worth retaining because it isolates the role of the velocity prescription in [604](../../research/604-clock-offset-backward.md). It gives neither a necessary boost nor a dynamical selection rule.

## Flux and normalization

Write p = ∇Y/(La), F² = 1+|p|²−v², v = Y_a/N. Varying −Na³VF after removing L³ gives

    ∂ₐ(a³Vv/F) = (Na²/L) div(Vp/F) − Na³ V_Y F.

The note's verbal flux a²Vp/(LF) is per unit proper time. For the a derivative it carries N, constant in space here. I recommend stating this explicitly. Expanding V on both sides produces −Na³V_Y[F+(v²−|p|²)/F] = −Na³V_Y/F. Thus the cancellation uses the actual gradient relation. It need not hold for arbitrary auxiliary fields. From Y_t = √r t⁴√g/(HᵣW) and V = ρ⋆g I get −V_Y/V = 6√r Hᵣ t√g W.

Now a³v/F = b³S U and p = SG/x. Solving the algebraic relation yields F² = (1+S²G·G/x²)/(1+S²U²/x⁶) on the positive branch. With D = b∇/(LHᵣ) the reduced equations are

    U_x = x² D·(G/F) + 6x⁴ (t/d)√g W/F,
    Z_x = (b/d)⁴ UF/x²,       G_x = D(UF)/x².

In particular G−(d/b)⁴DZ is constant and initially zero. Fourier projection commutes with D on both equations, so the relation survives every common cutoff. The coefficient W belongs to the reconstructed potential even on this exact radiation metric.

## Independent probability check

I ran `python3 -B -m experiments.clock_offset_boost` and separately counted nonnegative integer triples with squared length 64 through 1013, weighting by 2 for each nonzero coordinate. Both checks used one numerical thread. I get 132940 signed modes. For k = 2π|n| and T_j = Σ kʲ over this shell, the field and per-component gradient variances before the Y conversion are respectively A²2π²T₋₃ and A²2π²T₋₁/(3L²b²), with A = H_I/(2π) from the 6 MeV, c=3 prescription. With h=.6716280741178966, L=1000/(h×6.39493×10⁻³⁰) eV⁻¹, division of the rms values by √V(t_i) times Y₀ and S respectively gives .00005385258 and .17998762, rounded up. The correction from g(t_i) is negligible at this precision. The displacement of the mean in Z is at most 3.02(b/d)⁴/5 by [589](../../research/589-clock-local-offset.md).

The two signs share one exponential power for each circular Gaussian pair. Parseval therefore gives relative variance 2T₂ⱼ/Tⱼ² for j = −3, −1. At 1.5 times expectation the two Chebyshev costs are .000216042315 and .000067406410 rounded up. At a maximizing point project G onto its direction there. The scalar spatial supremum is then |G|ₘₐₓ, and the nearest grid point retains at least 1−96π/4000 of it by coordinate Bernstein bounds. The event at a grid point concerns the vector norm, avoiding any independence assumption about the chosen direction. Cubic symmetry and Gaussianity give the Maxwell tail at z = 9.19493479, costing 2.07782×10⁻⁷ after the union bound. The three unrounded costs sum to .000283656506 rounded up.

The common Cauchy–Schwarz lift is exp(.05)√(1.5×132940). It gives .02535024 for the noise in Z and 147.17275 for G using the stated rms ceilings. At launch U = (v/S)(1+S²G·G−v²)^(−1/2). Even though v is constant, U generally has infinitely many modes. The radicand perturbation in the weighted norm is below 10⁻⁵⁰ and 2.39998≤v/S≤2.4002 suffices. Projecting the *resulting* U for the proof recovers the prescribed velocity in the limit.

## Analytic estimate and limit

For |u|≤.5, |t|≤1.5^.2 d. The [590](../../research/590-clock-offset-interactions.md) coefficients give |W²−1|<.000109 and |rt⁶|<10⁻⁴⁶. The principal square roots thus give |√g/W−1|<.001. With E(u)=5Z(u)−u this bounds E′, so on the Wiener ball .16 the composition has Lipschitz constant at most .001/(1−.32) and ‖5Z−E(u)‖≤.15−.0005 log(.68)<.150193. This proves inverse control for spatially varying fields. There ‖t/d−1‖≤1−.84^.2<.03427, ‖W²−1‖<.000104 and the source multiplier differs from unity by less than .04.

Put q=|2πn|/200. Subadditivity of q gives the product rule inequality for the q-weighted first moment, including vector contractions. With S²=7.12×10⁻⁵⁷, even using 10⁻⁵⁵ instead, the two quadratic radicand corrections are each bounded by 10⁻⁵⁵×200²/.3⁶<5.49×10⁻⁴⁸. Their first moments are each ≤10⁻⁵⁵×400 M₁/.3⁶. Absolute binomial derivatives then readily give the stated 10⁻⁴⁰ M₁ allowance for each square-root ratio. The sum of flux first moments is below 2M₁ when M₁>0 and vanishes otherwise. Independently 200b/(LHᵣ)=6.224659×10⁻⁶ rounded up. Thus the shrinking weight beats the differentiated fluxes with coefficient −.001+2×.00000623/.09<0 in backward time. The source gives

    M ≤ 148+2.401+6.24(1−.3⁵)/5 < 151.646,
    change from integrating Z_x ≤ (.005)⁴×201×(1/.3−1) < 2.94×10⁻⁷.

These are uniform in the cutoff. On any radius below .0493 an intermediate radius absorbs a spatial derivative, giving equicontinuity in time and uniformly summable tails. A subsequence converges there, and an additional arbitrarily small radius loss passes derivatives through the integrated equations. Analytic compositions converge by the same majorants. Fatou recovers the endpoint weighted bound. Reality follows from conjugate symmetry, and repeated differentiation gives smoothness. This constructs at least one solution without stochastic assumptions on the generated harmonics. The .0007 loss is a budget in the normalized exponent, not a measurement of the maximal analytic radius.

## Timelikeness and cost

Maximizing q exp(−.0493q) gives a flux derivative ceiling .00934422. Using .0094 instead yields |G|≤1.821934 and |U−1.2(1+x⁵)|≤.052134. The minimum of x⁻²+x³ is at x⁵=2/3 and exceeds 1.96. Even reducing the leading velocity by a factor .955 leaves UF/x²>2.24 after the tiny F correction. Hence v>|p| and Q stays strictly positive. In fact at A the normalized momentum P(A)/(ρ⋆√r d A⁵) = ∫gU dx_space/.3⁵ exceeds .99999[1.2(1+.3⁵)−.053]/.3⁵ > 473. This explicitly violates the ceiling 2 of [603](../../research/603-clock-offset-finite-past.md) and explains why the finite solution poses no contradiction.

For fixed launch Y,p let w be the original speed. The exact fractional change in normal energy is

    √[1+3w²/(1+|p|²−4w²)]−1 ≤ 1.5w²/(1−4w²) < 3S².

Its leading term is 1.5w² with uniform O(S⁴) remainder on this event. The speed-dependent energy above the same zero-speed configuration grows by a factor 4+O(S²). The tiny total fractional cost therefore says little about how the required momentum would be generated.

## Prior art and judgments

[Shiu and Wasserman](https://arxiv.org/abs/hep-th/0205003v5) discuss initial-state sensitivity for cosmological tachyon matter. [Guo and Titi](https://arxiv.org/abs/1301.0137v2) give periodic wave analyticity estimates using exponential Fourier ℓ¹ weights. [Fournodavlos](https://arxiv.org/abs/2104.03771v2) shows how a smooth scalar can lose its timelike fluid interpretation in a different Einstein system. I found no direct result giving this finite-interval probability for this potential and law. The contribution is the quantitative application of known methods to the registered change of state.

* **Empirical viability remains open.** The fixed radiation torus admits the specified local scalar preparation. No Einstein constraints, plasma transfer, measurement or comparison of absolute residuals with flat ΛCDM enters.
* **Predictive superiority is unsupported.** The registered .99 mathematical criterion passes. The field law and doubled velocity were imposed. GR supplied with the same scalar, metric and data gives an exact tie. There is no withheld observation here.
* **Explanatory superiority is unsupported.** The local scalar requires the reconstructed potential and its scales, the positive chart, displaced background, noise band, amplitude and velocity choice. Equal-input GR reproduces the argument term by term. Flat ΛCDM requires no rolling clock state. A physical calculation selecting the momentum and correlated field data on a constraint-compatible slice could change this assessment. The original compact theory has separate equations.
