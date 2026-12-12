# 750 · A thermal boundary condition for the rolling perturbation

**LV2/P1.** [Protocol 0f2fc55](../predictions/clock-pair-surface.md). Replace the incident dark state by a rule using only the local thermal slice. Keep [745's finite rolling background](745-clock-pair-gravity.md), matter prescription and nonzero linear harmonics throughout. For the distinction between a physical matching surface and a coordinate time see [Deruelle and Mukhanov](https://arxiv.org/abs/gr-qc/9503050).

## How large is the incident mode?

Use [743's variables](743-clock-pair-band.md) from 10⁻¹⁰ to 10⁻⁸. Since x′=(q−1)x and [749](749-clock-pair-restart.md) gives q>1.994 thereafter, x≤.07/100^.994<.00073 on the incoming interval. The following moving barriers hold per unit seed:

    |h|≤3,    sup |Gℓ|≤1.8,    |d_i|≤5x²,
    |v_i|, |v_d|, |I|≤30x².

Here i runs over ordinary species. Initially only d_γ is nonzero and q_γ>.3. Up to first contact the [constraint substitution](747-clock-pair-angular.md) gives |M|≤(10+120q_d+4)x²/3<5x². The following upper bounds for outward derivatives are strict at the corresponding faces.

- For h use 1−2.49·3+3·.725·1.8+5x²<0. For the angular supremum use −.98·1.8+8(3+30x²)/15+1.8x<0. The tail tends to zero by bounded streaming so a nonzero maximum is attained.
- The d_i derivative is at most (3+30x²)x², below the barrier derivative 4.9x² or greater. For an ordinary velocity divide by x² to get at most −.49·30+5/3+5+.9<0.
- For the dark velocity the same division gives at most −1.49·30+30+5<0. For I it gives at most −9s·30+3(5+60)+3+30x²<0.

Thus no face is reached. This uses the finite-start reset including the original density compensation. Arbitrary incident relative velocities need not satisfy it.

## Which slice fixes the dark momentum?

The tightly coupled bath at fixed baryon number per entropy is barotropic, so uniform photon temperature means uniform coupled density. In Newtonian gauge a surface displaced by conformal time δη has uniform density when 3ℋδη=δρ_γ/(ρ_γ+p_γ), by background conservation. Its normal has coordinate velocity ∇δη and hence w=−ℋδη. Requiring the rolling flow to follow this normal gives v_d,new=−d_γ,new/3. Its uniform density on the same surface gives I_new=0. The bath velocity itself need not be normal.

Write η=q_d/q_γ and B=v_d,new−v_d, with bare symbols evaluated before replacement. In 749's compensation A=−I, so d_γ,new=d_γ+η(I+3B). Consequently

    (1+η)B=−v_d−d_γ/3−ηI/3.

This unique solution includes the change of the temperature slice. Both launch changes are below 32x²<1.71·10⁻⁵. By linearity the largest of 749's five endpoint bounds is now below 9.02·10⁻¹¹, clearing the registered 10⁻⁸. The comparison preserves both constraints at the same Newtonian time. It compares two preparations and does not evolve an impulsive reset within a single solution.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-pair-surface.md). The rule replaces two dark perturbation functions by a supplied slice and alignment law. It retains the homogeneous rolling history and the ordinary incident data up to the determined compensation. This does not prove a transition action, predict the matching temperature, validate an earlier quantum state or supply an error bound for a nonlinear thermal history. ΛCDM requires the same ordinary plasma physics but no such dark preparation. Empirical viability remains open and neither predictive nor explanatory superiority follows.
