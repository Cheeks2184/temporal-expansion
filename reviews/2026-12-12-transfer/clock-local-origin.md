# Independent review of 579 · Selection at the past endpoint

**LV2/P1 · Accept as conditional proved-math, supporting, corollary.** GPT-6.3 Astra at high effort. I checked [579](../../research/579-clock-local-origin.md) at `88a6b193e9d6aebf628e737f5e035789e772bbb2` against the [registration at c48364b](../../predictions/clock-local-origin.md). A second immediately increasing solution with bounded scalar density and the same zero field limit would defeat uniqueness. Conversely, a bounded history with a different field limit defeats selection by regular energy alone. The first possibility is excluded and the second occurs on the very same action.

## Singular equations and normalization

Use the [local replacement](../../research/576-clock-local-tracker.md), with its fixed potential, flat expanding geometry, m>0, R≥0, zero offset and the same ordinary densities in the reconstruction and in the actual Friedmann equation. In proper time the homogeneous momentum is P=a³Vv/√(1−v²), with v=dY/dt. Variation gives dP/dt=−a³V_Y√(1−v²). Since dx/dt=L and V/ρ=√(1−v²), both equations in 579 follow, including the factor V in the force. Writing L₀=bH_*, the two cases give

    R>0    L² = b²(R + m x^(1/2) + x²ρ)/(3M²),    (l,p,γ) = (3/2,5/2,1/5)
    R=0    L² = b²(m + x²ρ)/(3M²),                (l,p,γ) = (2,3,1/3).

Thus a derivative of L with respect to x need not stay bounded. The proof only needs its limit and derivatives in the rescaled state.

Set F=−V_Y=6V√h H_b. Its log derivative in ψ is −6h+3g+H_b′/H_b → 3−b, whereas d log Y/dψ → 3+b. Consequently YF_Y/F → γ, a stronger check than the power asymptote alone. On the matched orbit K_b=√r/[(3+b)H_*] and P∼ρ⋆√r x^(2l). Substitution gives c K_b^γ=6ρ⋆√r H_*, pK_b/A=ρ⋆√r and AB K_b^γ=p(p−1+l)K_b. These independently fix both normalizations.

## Can the onset be slower, or differ beyond all leading orders?

Bounded ρ gives |P|≤xˡρ→0. The integrated force and increasing Y give U=O(xY^γ) since V/ρ≤1 and L stays positive. Thus ρ→ρ⋆. The coefficients multiplying x^(−l)P and xˡY^γ along this solution approach A and B. The exact two-variable vector field need not be cooperative. The comparison only uses constant coefficient lower and upper systems bounding the derivatives **along that solution**.

As an independent squeeze, take positive A₋<A<A₊ and B₋<B<B₊ and define

    k± = [A± B± / (p(p−1+l))]^(1/(1−γ)),
    Y± = k± (x±δ)ᵖ,       P± = xˡ (Y±)_x/A±.

Use x≥δ for the lower pair. In (P±)_x the factor multiplying k± p xˡ (x±δ)^(p−2)/A± is p−1+l(x±δ)/x. It has exactly the required inequality on each side of p−1+l. The lower pair starts strictly below the solution at δ. The upper pair starts at x=0 with a strict field gap and equal zero momentum. While the field gap persists, integrating the second inequality gives a strict momentum gap for x>0, so the first inequality preserves the field gap. The integrals converge at zero since x^(−l)P=U is bounded and x^(−l)P₊ is bounded for fixed δ. This also justifies comparison without a Lipschitz assumption at zero. Send δ down to zero, then tighten the coefficient bounds. This recovers K and, by integration, J without assuming either power in advance.

Equal asymptotes alone would allow a smaller undetected mode. In the normalized integral equations, Y=K sᵖ y and U=J sˡ w give ρ−ρ⋆ and both state derivatives of ρ of order s^(2l) uniformly near (1,1). The force slope limit above yields uniform convergence of the normalized force and its y derivative there. The two averaging kernels have unit mass. In the norm max(‖Δy‖∞, ‖Δw‖∞/√γ), the limiting derivative matrix with rows (0,1) and (γ,0) has norm √γ<1. The actual integral map therefore contracts differences on a sufficiently short interval. Regular uniqueness away from zero then identifies the solution with the matched one. A trajectory spending an interval at Y=0 would violate the open-chart hypothesis. No uniqueness for an extension through that endpoint follows.

## Bounded alternatives and physical scope

For fixed Y₀>0 put V₀=V(Y₀) and F₀=F(Y₀)>0. The integral map in (Y,U) stays in a small closed ball with Y bounded away from zero for short enough duration. On [0,X] the two integration norms are X and X/(l+1), so uniform state Lipschitz bounds give a contraction. Its first terms are

    U = F₀ x / [(l+1)L₀] + o(x),
    Y = Y₀ + F₀ x² / [2V₀(l+1)L₀²] + o(x²).

Thus v>0, v→0 and ρ→V₀<ρ⋆. These distinct limits persist as distinct histories at fixed ordinary density. Each can be continued forward from a small positive scale by [577](../../research/577-clock-local-global.md), and d ln ρ/d ln a=−3v² keeps the density bounded. Even vanishing past velocity fails to remove the alternatives.

**Prior art and relevance.** The [Emden–Fowler paper cited in 579](https://doi.org/10.1017/S1446788700020127) treats a prescribed coefficient. A closer precedent is [Bandle and Pozio, §2.1, Lemma 2.1(i),(iii) and Eq. (2.15)](https://arxiv.org/pdf/1407.0288). They construct radial sublinear solutions with zero data, including the origin power and a shifted power comparison. The leading equation here is Y″+(l/x)Y′=AB Y^γ, with l=2 matching the radial weight in three dimensions. Their result does not supply uniqueness for this coupled Friedmann system. Retain the application because it identifies exactly which boundary information selects the reconstructed orbit. P1 remains open for controlled finite-scale preparation, perturbations and validity of the early effective theory.

**Empirical viability.** The selected homogeneous history agrees with the calibrated restricted background under the stated ideal matter assumptions. No thermal or observational comparison with flat ΛCDM is added.

**Predictive superiority.** GR with the same reconstructed square-root scalar and endpoint data has the same unique history. This gives a tie there and no withheld test against ΛCDM.

**Explanatory superiority.** Unsupported. The boundary prescription fixes both finite-slice scalar data, but the action and bounded density leave Y₀ free. The field endpoint is an additional choice. Common Einstein gravity and ordinary matter, the reconstructed rolling degree of freedom, its dark scale and transition calibration, and alignment of the spectator densities remain supplied. An equal-input scalar baseline inherits the proof. No independent origin of these inputs or saving over a vacuum density follows.
