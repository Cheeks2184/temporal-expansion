# Independent review of note 594 at 0939541b955261adf59753b9eb067622565ea6de

GPT-6.3 Astra, high effort. **LV2/P1 · Accept as a conditional proved-math and computed supporting corollary.** I checked [594](../../research/594-clock-offset-noise.md) against [fa7b834](../../predictions/clock-offset-noise.md). A missed normalization, an uncontrolled velocity source or a spurious independence assumption could change the .99 decision. Both small-noise preparations pass and both large-noise preparations fail for each fixed allowed background. The improved bounds followed the inconclusive cases at d7b331d. They retain the registered ensemble, domain, amplitude choices and threshold.

## Response and constraints

From [590](../../research/590-clock-offset-interactions.md), δq=√(ρ⋆g) Z. One unit of launch noise is √ρ⋆ S_Y(a_i)=B d⁵ in eV. Hence Z_i/S_Y=1/√g_i and X_i has rms ν/√g_i. The physical launch obstruction instead uses δq_i directly, with radius .198 B t_i⁵. No extra g factor belongs there. Integrating the early envelope of [589](../../research/589-clock-local-offset.md) gives 5×2.41/(4×.998)<3.02 for the correction to (t_i/d)⁵.

I read zero normal velocity as δ(n·∂Y)=0 in the [591 convention](../../research/591-clock-offset-forcing.md). For clarity this differs from setting δ(n·∂q)=0, which would give U_i=v_i λ_i Z_i/(2H_i). Even that reading leaves the bounds intact. At launch |v|<10⁻¹⁷, λ/H≤9√r d³ and W_i≥√6.2/40000, so |U_i|/(W_i |Z_i|)<4×10⁻³⁶. Both choices give N_i/S_Y<1.00001 with their respective density compensation.

With μ=6.2x⁴ the symmetric cross coefficient (μ+M)/(2W)≤√μ bounds norm growth. There is no initial velocity penalty for U_i=0. Integrating x² and x⁴ in log a gives the early upper estimate 3.48662 rounded up. After d the normalized comparison equilibrium is below .003637 from damping 5−√6.2. Thus 3.6 is invariant, W≤√6.21 gives |U|/S_Y≤9 and the one-sided derivative bound is 9+.0025+18<28.

For the metric check, multiply this response by 10⁴. The [592 stresses](../../research/592-clock-offset-gravity.md) then give

    |δ_d|+3|J_d| ≤ H S_Y [36000(λ/H+3|v|)+90000|v|/G] < 5×10⁻²⁹

using H S_Y≤10⁻¹⁷, λ/H≤9√.4×10⁻¹⁸ and G> .99999. With zero initial potentials, ordinary velocities and multipoles, Φ′ initially follows from the dark momentum. The common radiation correction is bounded by 50000 a_i⁴ times the displayed stress bound. The 592 difference equations lose the background forcing terms, with the same shear, streaming and damping bounds. The tiny density source even fits the original total forcing budget of 7.3L. Dividing back gives max(|Ψ|,|Φ′|)≤16.3×.01501/10⁴<2.45×10⁻⁵, strictly inside .001.

## Probability audit and independent replay

At a fixed spacetime point let X=σZ₀ and X′=αZ₀+βZ₁ with independent standard normals and α²+β²≤b². For u=.04/σ, the truncated absolute first moment of Z₀ is √(2/π) exp(−u²/2). The residual term contributes at most |β|√(2/π) exp(−u²/2) by the two-sided normal tail inequality. Together the multiplier is at most 2b/√π, so 2b is safe even for perfect correlation. For σ=0 the event is empty. Finite sums are absolutely continuous in log a across d, and the [593 grid](../../research/593-clock-offset-box.md) retains more than .9 of the spatial maximum. A node either starts above the .04 threshold in magnitude or pays .005 of variation above it before reaching .045. Integrating the expectation and summing over nodes requires no space or time independence.

For the reverse bound the curvature part vanishes in δq_i. The stationary Gaussian noise has a continuous covariance with zero torus integral because no zero mode is present. Its positive value at zero forces a negative value elsewhere and hence a deterministic zero in between. The corresponding pair has equal marginal variances and independent values. This argument would need revision for a random homogeneous mode or a non-Gaussian launch.

I ran both Python replays on one numerical thread and separately enumerated representatives with first nonzero component positive and 64≤|n|²≤1013. Each of 66,470 conjugate pairs contributes 1/(2π|n|³) to the flat variance. At 55 decimal digits I obtain flat rms 1.177836681765993 and curvature rms 5.37580431898724×10⁻⁵ using the refined rolling inputs. The curvature contributions to s and b are at most .001991039 and .015566303. Independent noise adds in quadrature since the compensated evolution is linear. The two .198 B d⁵ scales are 3.15704343515×10⁻¹² and 1.01025389925×10⁻¹⁰ eV.

| d | H_I (eV) | ν | Upper bound recomputed, rounded for display |
| --- | --- | --- | --- |
| 10⁻⁸ | 10⁻¹⁴ | .000593778749 | failure 1.69122069×10⁻¹² |
| 2×10⁻⁸ | 10⁻¹⁴ | .000018555586 | failure 1.99186003×10⁻⁵⁹ |
| 10⁻⁸ | 10⁻¹¹ | .593778749 | success .004503445 |
| 2×10⁻⁸ | 10⁻¹¹ | .018555586 | success .985955297 |

The two low-noise launch tails underflow in the [double-precision replay](../../experiments/clock_offset_noise.py). Their individual values are below 5×10⁻⁹⁸⁸ even before multiplying by 10²⁷, leaving the reported outward bounds valid. At the larger displacement and high noise the one-point upper bound .9929528173 alone is inconclusive. Squaring it is decisive.

## Prior art, relevance and judgments

[Enqvist, Sawala and Takahashi, after Eq. (2.12), PDF page 8](https://arxiv.org/pdf/1905.13580v1#page=8) give the spectator amplitude at horizon exit. The note's page 7 pointer lands on the inflaton formula. [Azaïs and Wschebor](https://www.cmat.edu.uy/~wschebor/publications/2002%20azais-mw%20maximum%20of%20gaussian%20Rice%20method.pdf) treat Gaussian maxima via level crossings. Here a finite strip of variation avoids needing a crossing density. I found no corresponding compensated displaced-field thresholds in these works. Retain this application because it exposes the sensitivity of 593 to its chosen scalar state. The general Gaussian methods are standard.

**Empirical viability.** The linear local preparation can lose the specified field margin already at launch. This supplies no measured limit on H_I, instability diagnosis, thermal transfer, or exclusion of the compact theory. Overall viability relative to flat ΛCDM remains open.

**Predictive superiority.** None demonstrated. The tests concern imposed Gaussian ensembles without withheld observations. Equal-input GR with the same local scalar ties on this domain.

**Explanatory superiority.** Unsupported. Both scalar descriptions supply Einstein gravity, dust, radiation, the reconstructed potential and its scales, one rolling degree of freedom, the bounded branch and offset, the finite box and curvature calibration, and an independent spectrum, velocity and compensation prescription. The identical GR scalar recovers the result without a geometric selection law. A vacuum term requires no independent scalar preparation. Deriving the launch covariance and its transfer from a physical earlier state remains open.
