# 681 · What a contracting interior can cost at finite precision

**LV2/P3.** [Registration 38f143f](../predictions/clock-interior-budget.md). Work on regular compact solutions before breakdown. [Inhomogeneous tachyon collapse](https://doi.org/10.1103/PhysRevD.80.023515) provides context for the fluid limit. The issue here is the multiplier of the fixed winding theory. Keep the entire winding W and charge Q, including their initial interior contributions. Drop only the current interior contribution to the kinetic momentum. This map estimates the stress given exact exterior canonical data on a leaf. It does not yet give an evolution algorithm.

## A bound independent of maximum density

Write λ=−K>0, s=√(N²−A)/b, ρ=λN/(b²s), p=−λs/N. From [175](175-compact-scalar-lift.md) the positive kinetic momentum per proper volume is

    j=Nρ−λs=Aρ/N,    J=∫j dV,    Q=J+λW.

This j is the clock momentum from the kinetic action before the topological shift. On the exterior part of a clock leaf the kinetic momentum density divided by the spatial volume density supplies j. The full shifted momentum instead supplies Nρ and would incorrectly give zero for the multiplier estimate even with no excision. No lapse or time derivative of λ need be supplied independently. The identity j≤√A ρ≤Nρ is pointwise.

Let I be the image of a fixed launch set under the clock normal flow. Use φ as time, L=dV/dV₀ along that flow and dot for the transported derivative. Then L̇=NθL and energy conservation implies

    (ρL)˙=−p L̇,     (jL)˙=−λ̇ s L.

The second identity follows by differentiating j=Aλ/(b²s) with [178](178-compact-pressure-response.md). Equivalently (jL)²+Aλ²L²/b²=A(ρL)². The first equation and p<0 show that pointwise nonexpansion throughout I suffices for

    0 ≤ J_I ≤ √A ∫_I ρ dV ≤ √A ∫_I₀ ρ₀ dV₀ ≤ Q_I₀ := ∫_I₀ N₀ρ₀ dV₀.

No lower bound on L or the sound speed, bound on λ̇, or uniform upper density enters. Q_I₀ labels a launch budget, not a separately conserved charge. In homogeneous contraction at uniform lapse on each leaf j/(Nρ)=1−c_s² tends to one as the volume shrinks at fixed winding and charge. Thus a small current proper volume alone would be insufficient.

More generally put B(φ)=∫max(Nθ,0)dφ on each normal from launch. Since −p≤ρ, the upper bound becomes ∫_I₀ exp(B) N₀ρ₀ dV₀. It also covers any excision contained within such a transported set by positivity. For a boundary sweeping in new normals one must enlarge the initial set or include incoming flux. A future trapped sphere controls null expansions of its area, not the sign of θ throughout its interior.

## The instantaneous map and its conditioning

Given exact exterior j and volume, use λ_hat=(Q−J_ext)/W. Write ε=Q_I₀/Q in the contracting case and η=λW/Q=1−J/Q. Then

    0 ≤ (λ_hat−λ) W/Q = J_I/Q ≤ ε,
    1 ≤ λ_hat/λ ≤ 1+ε/η.

A relative bound using only exterior inputs is λ_hat/λ≤(1−ε Q/(W λ_hat))⁻¹ when the denominator is positive. A small absolute error can matter near η=0. In homogeneous cosmology η=c_s². At fixed positive j the local inversion gives

    ρ²=j²/A+λ²/b²,    N=Aρ/j,    |p|=λ²/(b²ρ),    c_s=λ/(bρ).

The logarithmic derivatives with respect to λ are c_s² for ρ and N, 2−c_s² for |p| and 1−c_s² for c_s. Thus density, lapse and speed increase by factors at most 1+ε/η and pressure magnitude by at most its square. In particular ε/η≤.004 suffices for a one percent instantaneous test of all four. The substitution is a diagnostic evaluated on the exact data. Merely replacing the stress without adjusting the Einstein constraint would generally violate it.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-interior-budget.md). This bounds a finite error despite [678](678-clock-trapped-memory.md)'s exact obstruction. Supplying new exterior canonical data on every leaf is stronger than knowing the launch exterior. The estimates provide neither a common lifespan nor a bound on amplification by the exterior dynamics. They give no prescription beyond a singular slice, observational constraint, relative predictive advantage or explanatory saving. Local GR with a prescribed scalar coefficient needs no analogous interior sum.
