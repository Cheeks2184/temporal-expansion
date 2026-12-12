# 563 · Intrinsic curvature can reverse the volume response

**LV2/P2–P3.** [Registration 58a191a](../predictions/clock-curvature-response.md). Keep [562](562-clock-volume-acceleration.md)'s average normal time T, compact data, normal dust, initially uniform umbilic expansion and the same V,W,Q,M_d. Only the spatial metric class changes. See [Buchert](https://arxiv.org/abs/gr-qc/0102049) for averaging with lapse gradients and [the Einstein constraints](https://arxiv.org/abs/2106.15027) for context. Use intrinsic scalar curvature R of the initial three-metric, with positive round-sphere convention.

The total density is now M_P²(3H²+R/2). The integrated mass condition shifts H²−H₀² to ρ₀E/(3M_P²)−R̄/6. The normal Ricci source gains R/4 at fixed H and pressure. Thus the formula of 562, using the actual H in its variance term, acquires precisely

    −overline[(α²−1)R]/12.

In particular a uniform lapse cancels the mean intrinsic curvature dependence at this instant. The lapse weighting of the variable part matters.

## Exact square and a family that attains it

Let the spatial metric be exp(2ζ) times a periodic Euclidean metric, adjusted to the required V. With flat derivatives marked 0,

    R=exp(−2ζ)[−4 Δ₀ζ−2|∇₀ζ|²],    R̄=2 overline(|∇ζ|²).

The second identity follows by integrating with the proper measure exp(3ζ)d³x. More generally integration with weight F gives overline(FR)=overline(2F|∇ζ|²+4∇F·∇ζ). Hence the two gradient and curvature terms together equal

    overline[(1+α²)|∇ζ|²]/6 − overline[|∇α+α∇ζ|²]/3.

Choose ζ=c+ε cos(kx) on a fixed cube, c normalizing volume. Set N=C exp(−ζ), making the square vanish exactly. This choice is attainable at fixed winding. Invert the lapse law for u=v/(V/W),

    1/u=√(N²−A) V/(bW).

Choose C by overline(1/u)=1. At ε=0 this gives the regular homogeneous N₀>√A. The derivative of the average with respect to C is strictly positive there, so the solution persists smoothly for small ε and C=N₀+O(ε²). The label form dU=(W/V)dV/u is positive of integral W. For this one-coordinate example its normalized cumulative integral in x gives the required degree-one label coordinate with the other two unchanged. The multiplier is fixed by charge. Choose H by the integrated equation and dust density by the local Hamiltonian constraint. The momentum constraint holds because H is spatially constant and dust and dark matter source no normal flux on this leaf. For each fixed finite k these data stay positive for sufficiently small ε if M_d>0.

## Sign at finite wavelength

Take the unperturbed metric to have volume V. Then α=1−ε cos(kx)+O(ε²) and u=1+ε cos(kx)/g+O(ε²), with g=−w_hom>0. At fixed k the gradient contribution is k² ε²/6+O(ε³). From 561, E=h ε²/(4g)+O(ε³), D=1+h ε²/(2g²)+O(ε³) and ⟨s⟩=1+h ε²/(4g)+O(ε³). With the corrected proper pressure weight of 562, B=⟨s/u⟩=1+(1+h/2)ε²/(2g)+O(ε³). Thus B/(D⟨s⟩²)−1=(g−h−gh/2)ε²/(2g²)+O(ε³). This adds ρ₀/(4M_P²) to the coefficient in the original draft 4f76a1d. Therefore

    Δ[(d²a_V/dT²)/a_V] / ε²
      → k²/6 − 3H₀²/4 + ρ₀/(4M_P²) − (ρ₀ h/M_P²)[7/(24g)+1/8].

All k are proper wavenumbers in the unperturbed metric. The right-hand side is positive for sufficiently large finite lattice k. Choose such a k first and only then shrink ε. This order keeps the curvature load compatible with positive dust. No divergence of curvature or breakdown of the clock is needed. The negative sign for flat profiles and the positive sign here can both occur with identical homogeneous comparison parameters. Neither sign has been established for a growing adiabatic history.

**Judgments.** Conditional proved-math supporting corollary after [the coefficient objection](../reviews/2026-12-12-transfer/clock-curvature-response.md) and [independent recheck](../reviews/2026-12-12-transfer/corrected-pressure-weight.md). This is a counterexample to universal suppression of initial volume acceleration by the restricted material in this averaging convention. It supplies no late acceleration mechanism or direct luminosity-distance prediction. Einstein gravity with the same material and initial profile gives the same result. A physical cutoff and dynamical selection of curvature and clock profiles would be needed to apply the sign to an observed band.
