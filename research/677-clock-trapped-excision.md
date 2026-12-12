# 677 · Excision loses information even at fixed volume, charge and winding

**LV2/P3.** [Registration 146b96c](../predictions/clock-trapped-excision.md). Combine [178](178-compact-pressure-response.md)'s multiplier law with a uniform-clock variant suggested in the [review of 674](../reviews/2026-12-12-transfer/clock-trapped-data.md). The concern is predictive closure of the exterior equations, not uniqueness for complete Cauchy data. For the distinction between causal cones and spatially extended constraints see [Nesterov](https://arxiv.org/abs/2505.13548).

## Two interiors with identical stress

Use the spherical constraints of [674](674-clock-trapped-data.md) with uniform s=s₀, K and N. Set m=H²R³/2+χ(R) r_s B(R/r_s)/2. Choose B zero through y=1/4 and one from y=1/2, smooth and nondecreasing, where y=R/r_s. The cutoff χ is unchanged. The positive dust and flat exterior tests of 674 still apply. Choose U negative and constant −3 through the rise of B and up to y=2. Taper from zero before the rise where B=0 and interpolate to HR beyond y=2. This gives Γ²=1+U²−2m/R>0 for sufficiently small r_s. The sphere y=3/4 is strictly future trapped and the outer simple marginal zero near y=1 remains.

In a smaller closed subinterval of 0<y<1/4 where U=0 and B=0, replace U by ±α f(R) for a fixed nonnegative smooth nonzero bump supported in the interior. These two choices have exactly the same Γ²=1+α²f²−H²R² there. The momentum constraint remains zero separately by the derivative form of the extrinsic curvature, and the Hamiltonian constraint depends on m alone. Thus the spatial metric, normal velocities of both materials, pointwise stress and lapse agree on the entire leaf. Only the extrinsic curvature inside the ball differs. The pair also has identical total proper dust mass. This mass need not equal its homogeneous value.

For bounded α the volume defect tends to zero as in 674. In a fixed fresh outer annulus with m=H²R³/2, vary U from HR by a common small bump. The integral of dV has nonzero derivative since ∂_U Γ⁻¹=−HR there initially. Restore the original torus volume exactly by this single change, even in α. Then W and Q automatically agree with the homogeneous values. The same positive spatial-label Jacobian and the same label map work for the pair. No nonuniform transonic profile is being matched here.

## A derivative visible outside

Let Δ mean plus minus minus. The expansion is θ=U'+2U/R. Its proper integral difference is

    Δ∫θ dV=8πα ∫ (R²f)' / √(1+α²f²−H²R²) dR.

At α=0 the derivative is −8πH²∫ R³f/(1−H²R²)^(3/2) dR<0 by parts. The measure matters: replacing Γ by one would erase this effect. Fix r_s first, then a sufficiently small positive α. With φ the clock coordinate and V the common volume, [178](178-compact-pressure-response.md) gives

    Δk = Δ∂_φ ln|K| = −2A Δ∫θ dV/(N V)>0.

Pick any initially comoving dust observer in the common homogeneous exterior. At launch the observer's proper derivative is n, the common unit normal. The dust energy derivative is the same by conservation, as is the dark density derivative −(ρ_d+p_d)θ. But Δ(np_d)=2p_d Δk/N. Consequently the four-dimensional scalar curvature obeys

    Δ(n RicciScalar)=−6p_d Δk/(M² N)>0.

This is a difference in a necessary first jet of any smooth development. It uses no crossing of a metric or acoustic characteristic from the excised region. In the local prescribed-coefficient comparator with the same initial K and a shared derivative, the difference vanishes. The same local initial constraints and matter data work there.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-trapped-excision.md). Retaining the entire exterior, the collar, the induced three-metric and stress everywhere and the two conserved numbers still does not give the exterior derivative. Even a boundary flux inferred solely from identical local collar data cannot supply this difference. A prescription retaining the interior expansion integral would distinguish the pair. The argument does not exclude alternative closures with additional data, demonstrate freedom after a common past, identify an event horizon, or predict a measurable signal. No observational or explanatory advantage follows.
