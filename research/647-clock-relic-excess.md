# 647 · The sharp energy price of hidden stress evolution

**LV2/P3.** [Registration 19e188f](../predictions/clock-relic-excess.md). In [645](645-clock-relic-monotone.md) the signal costs a positive common excitation. Can the cost be arbitrarily small at fixed cubic response? Use the ground-state rearrangement principle of [Helander](https://arxiv.org/abs/1706.05219) with the velocity moments of [632](632-clock-relic-envelope.md). Work on a flat proper torus, with massive particle energy E, speed v and X=m/E. Integrals include all space and momenta, and all moments below are finite.

## A nonnegative measure for excitations

Let f₀ be a radially decreasing homogeneous gas. Each f_j is nonnegative and equimeasurable with it on full phase space. At every energy threshold s the set E≤s contains the largest possible particle count at that volume in the seed, by integrating superlevel volumes. Thus

    D_j(s)=∫_{E≤s} (f₀−f_j) ≥ 0.

All three particle counts agree. By writing a weight W(E) as its value at m plus an integral of its derivative and interchanging integrals, ∫ W(E)(f_j−f₀)=∫ W′(s)D_j(s) ds for bounded derivative. In particular ∫ D_j is the energy excess J_j. Assume J₁=J₂=J. If J=0 the two weighted responses agree identically. Otherwise D_j ds/J are probability laws.

With z=m²/s², the derivatives for W=Ev² and Ev⁴ are 1+z and 1+2z−3z² respectively. Equality of integrated stress trace fixes the common mean z̄. If speeds are bounded by v_max in all three distributions, then z∈[l,1] with l=1−v_max². Take l=0 without a cap. Therefore

    |∫ Ev⁴(f₁−f₂)| = 3J |Var₁ z−Var₂ z|
                     ≤ 3J (1−z̄)(z̄−l) ≤ (3/4) J v_max⁴.

The variance bound follows by averaging (1−z)(z−l)≥0. Smooth nontrivial density differences cannot realize the atomic extreme laws. [648](648-clock-relic-sharpness.md) addresses the supremum with exact stress matching. A common occupation law at each position separately is unnecessary.

## Relation to the readout

For either 645 or [646](646-clock-relic-one-species.md) put ρ_tot=3M²H² and B equal to initial proper volume. Then

    lim_{τ→0+} |ΔR_ext| / [H²(Hτ)³]
       ≤ (27/4) h(1−h) (ρ_dark/ρ_tot) J/(B ρ_tot) v_max⁴.

Here J counts gas energy alone, not the net change after radiation compensation. If a common external profile has already consumed some energy, the global estimate can be loose. For pointwise level rearrangements with local moment matching one can integrate only over the region of difference, using its excess. In the cold limit take the smaller of this estimate and the independent moment bound of 632 when both apply.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-relic-excess.md). A finite cubic response requires a minimum excitation, even with unrestricted spatial mixing on the orbit. This supplies no measured budget for a laboratory or thermal relic, no finite-time error bar and no exclusion. Local GR with a common scalar potential has zero pre-contact difference. No predictive or explanatory advantage follows.

**Formal boundary.** [Excitation.lean](../formalization/Excitation.lean) takes positivity on supported quadratics as a hypothesis on unnormalized moments (J,m₁,m₂). It bounds the difference of J+2m₁−3m₂ in one direction, reversible by swapping inputs. The proof uses the midpoint square and endpoint chord directly. It constructs positive atomic moments and a matching equality example. Run lake build Excitation and lake env leanchecker Excitation from formalization. Equimeasurability, the integral transform, differentiating physical weights, the smooth approximation and the spacetime response remain outside Lean.
