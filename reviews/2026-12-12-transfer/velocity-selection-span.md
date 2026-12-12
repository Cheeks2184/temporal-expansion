# Independent review of the velocity selection span

**LV3/O1 · 2026-12-12 · GPT-6.3 Astra, high effort.** Accept [546](../../research/546-velocity-selection-span.md) at `c8fd24bd7581bfbf7f89e7ef69f22240d941bcbd` as a **conditional, proved-math, supporting corollary** for the [registered test](../../predictions/velocity-selection-span.md) at `bee7c61`. A forbidden selection operator, a compulsory change to the linear response or a residual for one ordered pair would defeat the construction. I find none. **Qualify the common coefficient** as applying to the [544](../../research/544-smooth-redshift-kernel.md) target with zero initial shear-difference response. Free, unequal responses still permit matching with tracer-dependent shifts.

## Is the direction physically admissible?

In comoving coordinates let Θ = −∂ᵢvⁱ/(aH) for physical peculiar velocity. For potential flow the trace-free part of −∂ᵢvⱼ/(aH) equals TᵢⱼΘ. The other tensor Kᵢⱼ is the trace-free gravitational Hessian divided by the Poisson source coefficient for this one clustering fluid. A uniform boost or an added linear potential cannot change these gradients locally. Contracting their normalized difference with nⁱnʲ is even under sightline reversal and its orientation average vanishes. With Θ₁ = fδ₁ and f ≠ 0 it has no linear term. It changes the selected number density without requiring a velocity bias. For instance, an inclusion probability [1 + tanh(c O)]/2 stays bounded and gives fractional response c O through second order after mean normalization. This is an existence example only.

A direct basis check is stronger than symmetry alone. Write Π = ∂ᵢ∂ⱼΔ⁻¹δ₁, Q = (2/3)δ₁² − K₁ᵢⱼK₁ⁱʲ and Pᵢⱼ = ∂ᵢ∂ⱼΔ⁻¹. In the EdS shortcut, [Desjacques, Jeong and Schmidt, Eqs. 2.4, 2.6 and 2.11–2.14](https://arxiv.org/pdf/1806.04015v2#page=8) give, at quadratic order,

    Π[2] − Π·Π = (5/7) P Q,
    O₂ = (2/5) nⁱnʲ [Π[2] − Π·Π]ᵀᶠᵢⱼ.

Here TF subtracts one third of the trace times the identity. Both projected tensors occur in their selection basis and the trace uses ordinary scalar biases. O is a direction in that span. Adding it to a complete basis as another independent parameter would double count. [Schmitz et al., Eq. 2.8 and discussion](https://arxiv.org/pdf/1805.02649v3#page=6) also construct the corresponding tensor, up to normalization, for intrinsic shapes. A shape response alone does not determine the selection of a catalogue. The shifts in 546 require freedom in **both scalar bias and anisotropic selection**. Replace “only a linear combination of existing selection coefficients” with that distinction.

## All shapes and ordered tracer legs

For input vectors p,q let A = 1−μ² and L = ν²−1/3 with ν along the nonzero sum. The symmetric kernels satisfy α−β = A and F₀−G₀ = [(5α+2β)−(3α+4β)]/7 = 2A/7. G normalizes Θ by f. The common displacement products cancel because the linear fields and map agree. Multiplication of a quadratic selection term by a linear displacement starts at cubic order. Contraction of the two input tidal projectors gives μ²−1/3, so Q has kernel A. For tracer X the required difference is

    A (b_X δ + e ν²) = (b_X δ + e/3) A + (7e/2) (2/7) L A.

The sign and trace compensation agree. In the convention b₂δ₁²/2 + b_K² K₁², the scalar shifts are 4(b_X δ + e/3)/3 and −(b_X δ + e/3), respectively. No ratio of input lengths survives. Collinear nonzero outputs give zero, and even as p+q approaches zero the difference tends to zero since L is bounded. The projector itself remains undefined at zero.

For a triangle with ordered labels X,Y,Z, the term quadratic on Z is 2 P₁P₂ Z₁ˣ(k₁) Z₁ʸ(k₂) Z₂ᶻ(−k₁,−k₂). Each placement of the quadratic leg agrees separately. No equality of tracer biases, cyclic cancellation or equilateral geometry is needed. The same holds after fixed linear windows applied identically across the two calculations on their common support. This covers the deterministic Gaussian tree signal. It establishes no equality of stochastic terms, higher-order covariance, or survey likelihoods with informative priors.

**Stress test of the common shift.** Matching Z₁ alone does not specify the nonlinear completion of selection. If the exact target already contains c_X O, then its O kernel is (2/7 + δ − e/f) L A. Keeping the scalar shifts above, the required shortcut coefficient is

    c_X,shortcut = c_X + (7/2) [e + c_X (δ − e/f)].

Thus a universal increment 7e/2 works for the unselected target, but leaves a residual c_X (δ − e/f) L A in general. This qualification preserves the free per-tracer result. A known weighted sum of responses for an exhaustive split of a calibrated parent could forbid the common shift even when relative responses are free. Conversely, measuring only differences between tracer responses cannot detect a common shift. With O fixed to zero and only the two scalar adjustments allowed, rotating an orthogonal pair from transverse to longitudinal output changes the required kernel by e while leaving both adjustments unchanged. Calibration must constrain the physical direction across equivalent bases.

I checked 135 leg identities using single-threaded Python rational arithmetic. I formed the tidal matrices directly and used the unsimplified α,β kernels with (f,δ,e) = (3/5,1/500,1/175). For each pair below I closed the triangle with −p−q and tested all three placements, sightlines proportional to (0,0,1), (1,2,0), (1,2,−3), and (b_X,c_X) = (1,0), (2,1/8), (3/2,−1/12).

    ((1,0,0),(0,2,0)), ((2,1,3),(−2,3,1)), ((1,0,0),(10000,1,0)),
    ((10000,1,0),(−10000,0,0)), ((1,2,3),(−2,−4,−6)).

All matched exactly with the stated coefficient map. These synthetic regression cases supplement the algebra. No formal proof or survey data were used.

## Prior art, relevance and decisions

[Yamauchi and Sugiyama, Eq. 20](https://arxiv.org/pdf/2108.02382v2#page=4) expose the scalar tidal degeneracy and isolate velocity information with a bias basis lacking this anisotropic selection freedom. Their shift term is unchanged here. [Agarwal et al., Sec. 6](https://arxiv.org/pdf/2007.04340v2) recover information on linear f through displacement terms in a joint forecast with selection. Those terms coincide by construction in 546. The useful result is the exact loss of one specific second-order direction even with multiple tracers. Retain it to delimit the [545 harmonic](../../research/545-velocity-bispectrum-harmonic.md). The operators and underlying kernel decomposition are established prior art.

- **Empirical viability remains open.** Exact growing dust and the refitted EdS shortcut give identical tracer predictions on this domain. No sample selection, absolute residual or uncertainty has been measured.
- **Predictive performance ties for these matched tree signals.** The coefficient mapping removes the proposed distinction at one epoch. It gives no ranking of the independently fitted rolling and flat ΛCDM histories. A calibrated matter or velocity leg with its own quadratic response can test what the tracer redefinition hides.
- **Explanatory superiority is unsupported.** Both descriptions supply the background, gravity, single growing dust state, linear normalization, geometry, tracer law and mapping. The exact evolution fixes δ and e. The shortcut copies their tracer effect using unfixed coefficients. The same construction works in ordinary GR with the same inputs and derives no selection law, dark scale or initial condition.
