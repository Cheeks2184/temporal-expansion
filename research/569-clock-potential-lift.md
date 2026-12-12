# 569 · Potential dust and the integrated momentum constraint

**LV2/P2.** [Protocol 0171c80](../predictions/clock-potential-lift.md). Strengthen [566](566-clock-growing-lift.md) to dust with exact spatial four-velocity one-form on each slice. The relevant obstruction is the projection of the momentum constraint on translations. See [the conformal Killing compatibility condition, §3](https://arxiv.org/abs/1711.01042). Here dust carries momentum and the dark lapse can supply a compensating rest-density field.

## A necessary quadratic condition

Fix the initial flat metric γ₀ and coordinate measure dV₀. Use a spatial chart making the first-order scalar metric conformal. Let J=dV/dV₀, m=J ρ_rest Γ the dust mass per coordinate volume, U_i=∂_i S the dust spatial four-velocity, and Kⁱⱼ=Bⁱⱼ+τ δⁱⱼ/3 with B trace free and τ the extrinsic trace. Then J j_i=m ∂_i S. The sign convention is that of 566. For exactly conformal γ=J^(2/3)γ₀ the momentum constraint reads

    ∂_j(J Bʲᵢ)=(2/3) J ∂_i τ + m ∂_i S/M_P².

The metric derivative contracting the trace-free tensor vanishes. Its integral therefore requires, at second order,

    ∫ [(2/3) J₁ ∂_i τ₁ + m₁ ∂_i S₁/M_P²] dV₀=0.

Subscripts denote first variations. This condition even holds for a general second-order metric continuation because the discarded term J B^jk ∂_i γ_jk/2 has no quadratic contribution when γ₁ is conformal and B₀=0. The potential is single-valued, so no constant harmonic velocity can compensate it.

For a regular scalar growing seed every real scalar amplitude at wavevector k is a real multiplier of the same complex seed amplitude there. This includes the spatial metric after the scalar chart change, the density, potential and extrinsic trace. Pairing k and −k kills each integral separately for arbitrary phases across distinct waves. A negative control takes J₁=τ₁=0, m₁ proportional to cos x and S₁ proportional to sin x in a periodic coordinate. The integral along x is nonzero. These are possible linear constraint data with the trace-free curvature supplied by the linear momentum equation and the nonzero dark density chosen to compensate dust. They are not the regular adiabatic growing mode. No exact-potential family of the specified type realizes that tangent.

## Sufficiency for the finite scalar data

Take J=1+εJ₁, m=m₀+εm₁, S=εS₁ and τ=τ₀+ετ₁+c with c homogeneous. These definitions fix V and M_d exactly, maintaining positivity at small amplitude. The right side of the momentum equation has no higher powers beyond quadratic, and its mean vanishes by the condition just proved. Choose J B as a longitudinal trace-free tensor relative to γ₀. In flat coordinates use

    (LZ)_ij=∂_i Z_j+∂_j Z_i−(2/3)γ₀ij div Z.

Its divergence has symbol −|k|²I−k⊗k/3 invertible on each nonzero wave. The resulting mixed tensor is also trace free and self-adjoint in γ. It realizes the prescribed scalar first variation because a nonzero scalar trace-free harmonic has no independent divergence-free part. No homogeneous tensor or gravitational radiation is required.

Recover Γ=√(1+|dS|²_γ). The dark density demanded by the Hamiltonian equation is

    ρ_* = M_P²[R+(2/3)τ²−|B|²]/2 − m Γ/J.

Rather than prescribing the dark profile as well, write y=dU/dV for the label density, y₀=W/V. The dark relation is ρ_dark=|λ|√(A/y²+b²)/b². Eliminate λ by [170](170-restricted-charge-variance.md) with ∫y dV=W and ∫dV/y as the inverse moment. Parameterize y=y₀(1+Y)/J for mean-zero Y in dV₀. This enforces winding. At the background the Y-derivative of λ vanishes. The derivative of ρ_dark−ρ_* in the two adjustable inputs (Y,c) is

    −h ρ₀ Y − (2/3)M_P² τ₀ c,

where h=1+w>0 and τ₀=−3H≠0. It is invertible by splitting off the spatial mean. The analytic implicit function theorem in any fixed exponential Fourier algebra gives small Y,c enforcing every Hamiltonian component. Spatial derivatives of the already supplied analytic fields enter as known data. The linear constraints imply c′(0)=0 and recover the desired Y variation by uniqueness.

Since any fixed finite analytic radius can be supplied by taking ε sufficiently small, 566 gives the common regular interval. For the geodesic unit dust one-form U, contraction of dU with the dust velocity vanishes, and its Lie derivative along that velocity is zero. The initial pullback of U is exact. Flowing between slices with a position-dependent proper duration changes the pulled-back one-form by an exact differential of minus that duration. Thus all spatial periods remain zero. Here U as a dust one-form is distinct from the reference measure dU in the label formula.

**Judgments.** Conditional proved-math supporting corollary after [independent challenge](../reviews/2026-12-12-transfer/clock-potential-lift.md). The potential restriction supplies an actual obstruction to arbitrary linear preparations while admitting every finite regular scalar growing seed in this domain. No uniform amplitude follows as h approaches zero, frequency increases or the interval extends to the singular past. Other higher-order data remain choices. The lapse compensation is available in the same constrained fluid in GR. Neither a physical origin for that law nor an empirical preference over ΛCDM is established.
