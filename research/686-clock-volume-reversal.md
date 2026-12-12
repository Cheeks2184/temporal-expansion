# 686 · A finite pressure budget with reversals of total expansion

**LV2/P2.** [Protocol dc19b48](../predictions/clock-volume-reversal.md). The [684 review](../reviews/2026-12-12-transfer/clock-volume-work.md) proposed a stronger variance inequality. Reconstruct it algebraically and allow both signs of y=V′/V, using the same [fluid work equation](684-clock-volume-work.md). All integrals here use φ as time, with rates along clock normals. Define C=∫(−y)₊, S=∫σ, and D=(P_b−⟨P⟩)/ρ_b≥0. No uniform bound on a time derivative of the multiplier is needed.

## Pressure scatter

Write v=(u,x) and v_b=(w,z) with x=c and z=c_b. Put d=uw+xz and l=uw−xz. For these unit vectors

    (x−z)²=(1−d)(1+l),
    |v−v_b|²−4xz(x−z)² = 2(1−d)[l²+(1−d)(1+l)] ≥ 0.

The identities follow by expansion with u²=1−x² and w²=1−z². Both d and −l are at most one by Cauchy. Since ρ x=λ/b≤ρ_b z, multiplying by ρρ_b and averaging yields

    Var(P) ≤ ⟨(λ/b)²(x−z)²⟩ ≤ ρ_b² e/2.

This uses the constant (λ/b)z as a trial center, not the homogeneous pressure. In addition D+g_b e=⟨ρ(z²−x²)⟩/ρ_b. The difference of squares equals the sine of the angle difference times the sine of the angle sum up to sign. Its absolute value is bounded by √(1−d²). Integrating the two-component vector (d,√(1−d²)) with weight ρ/ρ_b gives first component one by 684 and norm at most 1+e. Therefore

    0 ≤ D+g_b e ≤ √(e(2+e)).

## Finite-duration comparison

Let F=e+∫ y₊(D+g_b e) include work only on expanding portions from the initial leaf. The exact energy equation implies

    F′ ≤ σ√(e/2) + (−y)₊√(e(2+e))
       ≤ [σ/2+(−y)₊] √(F(2+F)).

Differentiate arcosh(1+F+η) with η>0 and take η down to zero after integration. It follows that

    F ≤ cosh(arcosh(1+e_initial)+S/2+C)−1.

For uniform initial data and S≤.04, C≤.02 this is at most cosh(.04)−1<.000801. The target clears even allowing such reversals. At C=0 use F′≤σ√(F/2) directly to get F≤(√F_initial+S/√8)², hence .0002 from uniform launch. Net expansion between endpoints alone gives no upper bound on C.

## Short-time coefficient

At a uniform launch [178](178-compact-pressure-response.md) gives (ln N)′=g(Y−2y) and (ln N_b)′=−g y, where Y=Nθ. Thus if x=sin α and z=sin β, (α−β)′=√(g(1−g))(Y−y) since N=√A/cos α. For σ₀>0, the projection identity gives e/S²→g₀(1−g₀)/2 over a shrinking interval. Smooth coefficients give an O(Δφ³) integrated work contribution since the first variation of mean pressure at equal volume vanishes by [561](561-clock-average-stress.md). Uniform lapse, expanding data with nonconstant θ and compensated radiation are given in 178. On such smooth developments g₀=1/2 saturates the noncontracting coefficient in the limit. No optimality is asserted for the C term.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-volume-reversal.md). This is a material error budget for the same restricted sector, with no calibration of C or nonlinear S. Neither observable comparability to flat ΛCDM nor predictive or explanatory superiority follows. A constant vacuum stress has no analogous pressure variance. The geometric and sector inputs remain explicit.
