# 494 · A density reset with gravitating free-streaming radiation

**LV2/P1.** Does a compensated density change retain the [493](493-gravitating-gradient-reset.md) suppression when the radiation can carry shear? The velocity counterexample in [410](410-free-streaming-compensation.md) disallows replacing a free-streaming hierarchy by a perfect fluid indiscriminately. Bound the *difference solution* without a multipole cutoff. Keep 493's background and t=Kᵣ. Give an arbitrary constant fraction f of the radiation to massless collisionless particles, with the remainder ideal. Work with regular scalar angular data and the [450](450-collisionless-clock-margin.md) Einstein and brightness conventions. This is a linear classical initial-value comparison, without a collision era.

At t=u≤1/2 change d by D≠0, preserve both ordinary velocities and the dark velocity, change each present radiation density contrast by −FD/ρᵣ, and keep every multipole ℓ≥2 unchanged. F is the dark enthalpy. Thus all initial metric differences vanish including the initial slip. No constraint on the amplitude D from the growing state is needed for the transfer bound. Absent species may be dropped.

## Metric and radiation bounds

Let L=α₀D(u/t)³, so L′=7L for prime d/d ln t. Divide all ordinary and metric differences by L. Denote normalized Φ by P, slip by S, Ψ by U=P−S, each brightness monopole minus 4Φ by B, each ℋθ/k² by w and their weighted mean by wᵣ. Define Tℓ=ΔFℓ/(t²L) for collisionless ℓ≥2. Use V,Y for the scaled dark differences of 493, K=t√(1−β), h=α/α₀. From the momentum and slip constraints, continuity, Euler and angular streaming,

    P′ = −8P + S + 2(1−β)wᵣ + hV/2,       S=3f T₂,
    B′ = −7B − (4/3)K² w,
    w′ = (−8+e)w + B/4 + 2P − S − t²T₂/2,
    T₂′ = −9T₂ + (8/15)(1−β)wν − (3/5)K T₃,
    Tℓ′ = −9Tℓ + K[ℓTℓ₋₁−(ℓ+1)Tℓ₊₁]/(2ℓ+1),   ℓ≥3.

Omit the T₂/2 shear term for photons only. The t² in the slip denominator is exact since (1−β)/K²=1/t². The initial B is −s^(3/2)/3 with s=1/(1+x). The other displayed variables start at zero. The Hamiltonian constraint propagates by separate stress conservation and the Einstein identity. The equation for P uses the momentum constraint, with ΔΦ′/L=P′+7P.

Set M=sup max(|V|,|Y|)≥1. The following bounds are invariant:

    |P|≤0.2M,    |B|≤0.5M,    |w|≤0.25M,    supℓ≥2 |Tℓ|≤0.02M.

Indeed the largest forcing at each face in units of M is at most 0.06+0.5+0.5, 1/3, 0.125+0.4+0.06+0.01, and max(0.25·8/15+0.012,0.02), respectively. Each is strictly below its damping there. The infinite tail has bounded nearest-neighbor streaming operator of row norm ≤1 on bounded sequences. The integrated equations with diagonal damping give the same strict margins in the sup norm, so no maximizing multipole is needed. For u>0 the system is a bounded linear ODE on each finite log interval.

## Dark transport

It follows that |U|≤0.26M and |P′+7P|≤1.26M. The extra terms in the scaled V and Y equations are α₀U and α₀[4U+3(P′+7P)], bounded by α₀M and 7α₀M. Hence the same two forcing estimates of 493 hold. They give M<1.001 and the same deviation below 0.00111 from the test pair in the sum of the two absolute errors. For the Weyl potential W=(Φ+Ψ)/2 this implies

    −0.231 < ΔI(1)/(D u³) < −0.141,
    |ΔW(1)| ≤ 0.231 α₀(1) |D| u³.

The nonzero coefficient applies at fixed density displacement, independent of the collisionless fraction. If D is of order u² with a nonvanishing leading coefficient, the fifth power follows. No uniform bound on a free initial quadrupole or a relative velocity reset follows. Such data change these initial values.

**Judgments.** Conditional proved-math supporting corollary with independent review. A physically common compensated density launch need not fail just because a velocity launch failed a different approximation. Matter inputs and radiation hierarchy are shared with GR. No observed agreement, predictive victory or explanatory reduction is inferred. Next bound D itself for the finite-abundance regular mode with arbitrary f.

[Independent derivation, numerical challenge and scope](../reviews/2026-12-11-transfer/collisionless-reset.md)
