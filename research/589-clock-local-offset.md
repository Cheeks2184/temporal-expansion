# 589 · Can the local field avoid the cusp and recover the expansion history?

**LV2/P1.** [Registration 4e9c583](../predictions/clock-local-offset.md). Use only the [local action](576-clock-local-tracker.md) with conserved dust and radiation. Initial-value sensitivity is a known issue in [tachyon cosmology](https://arxiv.org/abs/hep-th/0205003). Here the test is entry into a quantitative basin for a particular reconstructed potential. The matched state has a [singular canonical quartic](165-restricted-early-interactions.md) in the radiation limit.

## Early envelope

Write t=exp ψ for the dimensionless field label, a for physical scale factor, Hᵣ²=R/(3M²), C=ρ⋆√r, L=√r/Hᵣ. Use m≥.1ρ⋆, 0<m/R≤5000, 0<r≤.4. Let d∈[10⁻⁸,2×10⁻⁸] and select the [bounded-energy branch](579-clock-local-origin.md) with t(0)=d. Then P(0)=0, P>0 and t increases. Conservation dρ/d ln a=−3ρv² implies ρ≤ρ⋆. With V=ρ⋆g(t), g(t)=1/(1+rt⁶) here, the exact equations are

    Y_t = √r t² √g(t)/H_b(t),     Y_a = P/(a⁴ρH),
    P_a = 6a² √r t³ √g(t) H_b(t) V²/(ρH).

Bootstrap t≤2d through a=d. Both H_b(t)t²/Hᵣ and Ha²/Hᵣ lie between 1 and 1.001 since ρ⋆/R≤50000. Also 1≥ρ/ρ⋆≥g(t)>.99999. Thus

    .998 L t⁴ ≤ Y_t ≤ L t⁴,      5.98 C d a⁴ ≤ P_a ≤ 12.02 C d a⁴.

Integrating gives 1.196 C d a⁵≤P≤2.404 C d a⁵ and Y_a≤2.41 L d a³. Consequently .998(t⁵−d⁵)/5≤2.41 d a⁴/4, implying t<1.33d. This closes the bootstrap. The positive field chart and bounded momentum permit continuation to d. Since P_b(a)=C a⁶g(a), at a=d both |ln(t/a)|<.29 and |ln(P/P_b)|<.88.

## Entry and cost

Use b=max(|ln(t/a)|,|ln(P/P_b)|/2.5) from [580](580-clock-local-basin.md). Initially at d, b<.36. On d≤a≤10⁻⁶ bootstrap b≤.36. Then t≤1.44×10⁻⁶, so the same early partial derivative bounds in 580 hold everywhere on the log-state segment (in particular h<10⁻⁶ and 1.48<E≤2). On its two faces the inward rates for b are at least

    1−exp(−1.97b),       6(.999999)[1−exp(−.97b)]/2.5.

Both exceed b for 0<b≤.36 by concavity and the endpoint check. Hence b≤.36d/a≤.0072 at launch a=10⁻⁶, inside the required .04. The first inequality holds throughout this interval, the second at launch. Note 580 now gives |ln(H/H_b)|≤8.48×10⁻⁷ from launch to today. Before launch both scalar densities lie between .99999ρ⋆ and ρ⋆, so the same .001 decision holds directly.

**Judgments.** Conditional mathematical draft pending review. At fixed d the increasing homogeneous solution never encounters the cusp. It carries a new continuous initial displacement in place of the exact endpoint selection, with no new potential, force or fitted survey parameter. The bounded past prescription is a classical way to specify data at finite scale. It cannot justify arbitrarily high curvature or bound field fluctuations that sample the endpoint. The early velocity scales as a² rather than the calibrated a³, so perturbation transfer must be reconsidered. No independent empirical success, comparative predictive gain or explanation for the displacement follows. The compact model retains its separate causal obstruction.
