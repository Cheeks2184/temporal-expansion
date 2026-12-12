# 716 · The mean field forced by winding on tilted slices

**LV2/P1 and P2.** [Protocol 0ec8130](../predictions/clock-quartet-winding.md). Use [715](715-clock-quartet-nonlinear.md)'s prescribed radiation metric, coordinates and launch. Work at the level of Taylor coefficients in an amplitude ε in the leading rolling equations. Retain the compact constraints in [170](170-restricted-charge-variance.md) and [699](699-clock-quartet-launch.md). See also [Nesterov](https://arxiv.org/abs/2505.13548) on the nonlocal multiplier. The calculation tests repeated momenta, where 699's distinct-derivative cancellation is unavailable.

## Which measure survives?

Write the dimensionless field z=(q−q⋆)/Dᵢ with background t⁵. The metric is Hᵢ⁻²t² times Minkowski and q=√ρ⋆ ψ up to an additive constant and higher rolling corrections. In the leading problem xᵢ=raᵢ⁶ tends to zero at fixed finite t and bounded normalized derivatives. For a clock value z=s⁵ write its graph t=T(s,X), increasing with spacelike leaves. The physical normal velocity is

    U=√xᵢ z_t √(1−|∇T|²)/(5T)

to leading order. Proper volume carries the same square root multiplying T³. Thus the root cancels in dV/U, and √(1−U²) in the winding is one at this order. In coordinate averages over the torus the normalized winding is exactly, in this limiting system,

    ⟨5T⁴/z_t⟩=1,    or    ∂_s⟨T⁵⟩=5s⁴.

The constant in ⟨T⁵⟩−s⁵ is free until launch is specified. Holding it zero independently of the preparation would impose an extra condition.

For clarity the charge does not authorize fixing the potential to its homogeneous function. In 170, Av²/b²=U²/(1−U²) with v there a volume ratio. The reconstructed tension divided by ρ⋆=Q_charge/(bW) is 1−xᵢ A(z) to first rolling order, where

    A(z)=⟨T² z_t (1−|∇T|²)⟩/5.

Here T is evaluated on level z. The tilt survives in this flux. At fixed multiplier function the canonical limiting equation is

    ∂_t(t² z_t)−t²Δz=25t⁴ A_z(z).

The factor is ρ⋆xᵢ/(Dᵢ²Hᵢ²)=25. For the homogeneous profile A=t⁶ this gives 30t⁵ on both sides. Integrating the equation between neighboring level graphs gives ∂_z(5A)=25 A_z⟨T⁴/z_t⟩, consistent with winding. Equivalently, if the forcing is initially treated as an unknown function of level, this identity recovers its required value from the flux. Endpoint corrections to the coordinate q at relative order xᵢ drop out of the limiting kinetic term.

## Repeated-mode coefficient

Write z=t⁵+εF+ε²J+…, ⟨F⟩=0 and m(t)=⟨J⟩, m(1)=0. These are coefficients, with no second-derivative factorial in J. Assume a smooth jet across launch for inversion, or extend the coefficient equations slightly to both sides. Using T=s−εF(s)/(5s⁴)+… in T⁵=s⁵−εF(T)−ε²J(T)+… yields

    m(t)=⟨F(t) F′(t)⟩/(5t⁴)−⟨F(1) F′(1)⟩/5.

At first order the multiplier correction vanishes at fixed level by zero mean. Thus F obeys 715's linearized field equation. At second order the unknown change in A_z at fixed level is purely homogeneous. It can be chosen from the mean equation with this m and inverted through z=t⁵. The nonzero harmonics solve the same forced linear equations as the local comparator given matching nonzero data, because evaluating that change on perturbed levels only matters at third order. The flux identity then fixes the additive constant of A by its launch flux. This constructs a formal jet, without an existence or remainder estimate for the full constrained evolution.

Let d=F/t⁵ and u=F′/(5t⁴). At launch, using periodicity,

    m′(1)=5⟨u²⟩−6⟨du⟩+1.2⟨d²⟩−⟨|∇d|²⟩/5.

This generally differs from the local zero second-order velocity. It is positive for pure velocity data and negative for u=.6d with nonzero d. In the independent equal-variance ensemble the cross term has zero expectation, so the expected derivative is positive by the initial wavenumber bound. No universal realization sign follows.

## Uniform mean budget

With N=132940 real degrees and point variance σ²<.002754² from [714](714-clock-quartet-survey-band.md), the launch energy E=⟨d²+u²⟩ has mean 2σ² and variance 4σ⁴/N by independent Gaussian squares. Chebyshev gives probability below .00001 of exceeding .00004. Modewise contraction in 714 gives E(t)≤E(1)/t². Therefore

    |m(t)|/t⁵ = |⟨du⟩(t)−t⁻⁵⟨du⟩(1)| ≤ E(1).

This passes .001 uniformly to t=10⁴ at the coefficient level. The identity uses coordinate averages at fixed radiation time, distinct from the tilted proper mean of energy.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-quartet-winding.md). The compact formulation determines a homogeneous correction absent with fixed local potential and zero second-order data. Allowing an adjusted local source and launch can reproduce the same jet. Neither calculation derives the preparation or dark scales. No empirical, predictive or explanatory preference follows. The missing step is finite-amplitude feedback of this multiplier into nonzero modes and gravity. The local finite-amplitude estimate in 715 cannot be imported unchanged.
