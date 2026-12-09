# Can different bulk curvature lengths evade the transmitted-radiation bound?

**LV1/D47–D49.** The [test at 7453f77](../ROADMAP.md) reopens the [equal-curvature calculation](325-transmitted-null-stress.md) by making the two AdS curvatures independent. Their difference contributes to the junction even at zero mass. The terms involving that difference in the acceleration have no individual fixed sign. Keep all the earlier assumptions about positive tension, conserved dust, exterior patch, decreasing-radius regions and fully transmitted positive radial energy. [General asymmetric junctions with flux](https://arxiv.org/pdf/gr-qc/0308072) · [Radiation and the asymmetric Friedmann equation](https://arxiv.org/pdf/gr-qc/0408084)

## Bound the acceleration by the vacuum junction

Use K_i=ℓ_i⁻²>0, C=K_L−K_R, K̄=(K_L+K_R)/2, S₀=kσ/3 and S=S₀+kρ/3. All q_i, H and S are in inverse-length units; U_i=μ_i/R⁴, K_i and C are in inverse-length-squared units. The unsquared equation q_L+q_R=S with positive q_i and q_i²=H²+K_i−U_i gives

    d=(q_L−q_R)/2=(C−U_L+U_R)/(2S),      c=C/(2S),
    H²=S²/4−K̄+Ū+d²,                     Ū≥S|d−c|.

The inequality uses both nonnegative mass parameters. The zero-mass function at any S is h(S)=S²/4−K̄+C²/(4S²). A physical zero-dust, zero-mass flat-slicing vacuum on the chosen branch requires real H and positive roots S₀/2±C/(2S₀). Its expansion rate squared is h(S₀); the positive-root restriction gives |C|<S₀². A negative h(S₀) can enter the algebraic bound but cannot be read as a physical vacuum H².

Assume for the finite-domain bound |C|≤S₀². Then 2|c|≤S. Since d²−c²≥−2|c||d−c|, one has H²≥h(S). Differentiation gives h′(S)≥0 and h″(S)=1/2+3C²/(2S⁴)>0 for S≥S₀, hence H²≥h(S₀).

For the acceleration, differentiating the junction as in note 325 still gives Ḣ=−kρ q_L q_R/S−2(q_R U_L+q_L U_R)/S−kψ/3. Substitution yields

    ä/a = S²(1−kρ/S)/4 − K̄ − Ū + Q(d) − kψ/3,
    Q(d)=−3(S₀/S)d²+2Cd/S.

Put z=S₀/S∈(0,1]. Concavity gives Q(d)≤Q(c)+Q′(c)(d−c). The slope satisfies |Q′(c)|/S=|2−3z| |C|/S²≤|2−3z|z²≤1. On z≤2/3 the last product is at most 8/9; above 2/3 both factors are at most one. Thus the possible increase is bounded by Ū. Dropping nonpositive contributions leaves precisely the zero-mass, zero-flux acceleration at the same dust density,

    ä/a ≤ h(S)−(3/2)(S−S₀)h′(S) ≤ h(S₀).

The second inequality uses convexity and h′≥0. Accordingly ä(τ₁)/a(τ₁)≤h(S₀)≤H(τ₂)² still holds for any two included epochs on this curvature domain. The same two illustrative epochs exclude the restricted history there. The bound needs no assumed smallness of the mass or curvature asymmetry.

## Can the physical solution avoid that curvature domain forever?

Suppose R→∞, H→0, and the source is the outgoing left stream of note 325 on a tail, with finite μ_L at its start. Positive flux and nonnegative μ_L make its total mass loss finite. Then U_L→0, q_L→√K_L>0 and S→S₀. The receiver's q_R is positive and at most S. The two flux laws imply

    dμ_R = [(q_R−H)/(q_L+H)] (−dμ_L).

The factor is nonnegative and bounded on a sufficiently late exterior tail. Thus the right mass increase is finite too, and U_R→0. The unsquared junction in the limit demands S₀=√K_L+√K_R, which has |C|<S₀² and h(S₀)=0. The preceding bound then excludes any earlier accelerating epoch on the assumed branch and matter domain. Even a curvature pair initially offered without a physical flat vacuum must meet the tuned relation to produce that future. No extension to infinite time was required for the separate finite two-epoch result on the calibrated curvature domain.

This budget argument uses a one-directional stream on the tail, regular exterior transport, finite source mass, fixed positive AdS curvatures and nonnegative mass on each retained side. A source replenished by independent incoming radiation, simultaneous counterstreaming matter or a different branch has different equations or a different budget. For |C|>S₀² an arbitrary finite patch without the specified future is outside the finite-domain theorem.

**Assessment.** Unequal bulk curvature provides another constant, and transmitted radiation provides a boundary function. Neither supplies the physical rolling law or screens an independent vacuum density in this comparison. The analytic obstruction concerns a specific completion and fixed-preparation histories. Absolute empirical viability of the four-dimensional material remains open, and equal-input Einstein gravity yields identical necessary conditions. No observational likelihood or improved fit is involved.

## Removing the curvature cut

The [independent referee](../reviews/2026-12-09-transfer/transmitted-null-junction.md) supplied a shorter proof which covers the finite patch for all positive curvature constants. A direct second check uses the temporal extrinsic curvature of each shell face. In its increasing-radius normal the mixed time curvature is (A+Kᵢ+Uᵢ+J)/qᵢ, with A=ä/a and J=kψ/3. Its jump and the spatial junction give Σ(Ḣ+2Uᵢ+J)/qᵢ=−kρ. Write V(x)=Σ√(Kᵢ+x). Nonnegative masses give V(H²)≥S≥S₀. At A>0 the concave square-root tangent about qᵢ² bounds V(A) above by S+Σ(Ḣ+Uᵢ)/(2qᵢ)≤S−kρ/2≤S₀. Strict monotonicity then separates acceleration at any epoch from H² at every other. This argument covers the remaining finite-patch case without interpreting a squared vacuum root.

The same report also removes the one-direction restriction from boundedness on an expanding exterior. At fixed radius the derivative in μᵢ of Eᵢ=2μᵢ/(√Kᵢ+√(Kᵢ−Uᵢ)) is 1/√(Kᵢ−Uᵢ). At fixed mass Eᵢ decreases as the radius grows. Since qᵢ²−H²=Kᵢ−Uᵢ, the loss on the emitting side is weighted by (qᵢ+H)/√(Kᵢ−Uᵢ)≥1; the gain on the receiving side has the reciprocal factor for that side, at most one. The sum of the two Eᵢ therefore bounds μᵢ/√Kᵢ from above by its initial value **summed over both faces**. Either direction can be chosen at each time for an individual transmitted stream. Boundedness gives Uᵢ→0 as R→∞, sufficient for the original tuning argument. Individual mass convergence was used only for the fixed-direction proof. Simultaneous beams and different retained radial regions remain outside this theorem.
