# 586 · A signed density difference for every finite helical wavelength

**LV2/P2.** [Registration 2ff537c](../predictions/clock-shear-density.md). Compare [585](585-clock-helical-shear.md) at equal n=ln(a₁a₂a₃)/3, fixed by comoving dust density. The proper-time shear coefficient in 585 cancels at leading order under this synchronization, as the [independent review](../reviews/2026-12-12-transfer/clock-helical-shear.md) notes. Test the density and mean expansion themselves. Use **local minus compact** in this note.

## Exact geometry and common driving term

Write a₁,a₂,a₃ as exp(n+ξ+β), exp(n+ξ−β), exp(n−2ξ). Let H=dn/dτ, dot denote dust proper time and prime denote d/dn. The curvature formula in 585 gives ³R=−2k² exp(4ξ−2n)sinh²(2β). The constraint is

    3H²=(ρ_d+ρ_m)/M²+3ξ̇²+β̇²+k² exp(4ξ−2n)sinh²(2β).

By symmetry ξ starts at order s² and β=sB+O(s³), for shear s at n=0. On the common homogeneous background B̈+3H_b Ḃ+4k² exp(−2n)B=0, B(0)=0, Ḃ(0)=1. Thus the geometric part of the constraint at order s² is identical on both sides, with coefficient U=Ḃ²+4k² exp(−2n)B². It is strictly positive by uniqueness and satisfies U′=−6Ḃ²−8k² exp(−2n)B². In particular exp(−6n)≤U≤exp(−2n). This uses the exact periodic geometry, without wave averaging. Coefficients below are taken before any high-frequency limit.

On each fixed finite n interval the small-s ODE solutions exist near the regular expanding orbit by continuous dependence. In the compact model ρ_d=D(n) exactly by homogeneous winding and charge. In the local model write ψ=n+s²y+O(s⁴), ln(ρ_d/D)=s²h u+O(s⁴). Define L=U/(6H_b²)>0. Relative to the unsheared orbit the coefficient in ln H is L for compact and L+Ωhu/2 for local. Here h=1−g and Ω, E, e are as in [576](576-clock-local-tracker.md). Reusing its linear state equations with z=u+3y and zero initial y,u gives

    u′=−12g z,          z′=e u−(9g+E)z−3L.

Only the field velocity in n picks up the direct −L. Dark conservation in n has no direct H dependence. L and u have units of time squared.

## A positive retarded inverse

Eliminating z gives

    u″+J u′+12ge u=36gL,        J=6+3g+E.

Set v=u′+4u. Then u′=v−4u and

    v′=−(J−4)v + [8+12g+4E−12ge]u +36gL.

The coefficient of u is positive since 0≤e≤E≤2 and 0<g<1. For g≤1/3 use 8+12g. For g>1/3 use 16−12g≥4. Both off-diagonal coefficients are nonnegative. Successive integration with positive diagonal integrating factors from zero initial data gives v>0 and then u>0 for every n>0. The argument also works for a nonnegative continuous driving term after it first contributes. In particular the coefficient is bounded between the solutions replacing U by its two exponential envelopes, independently of k. A zero driver gives exact zero.

Thus both the local density and H exceed their compact counterparts at quadratic order for every fixed positive n. The same argument works if a small additional homogeneous positive separately conserved density is added to *both* physical solutions, while the local potential remains calibrated to the original history. Then L is its first-order fractional H contribution at fixed dark density, and the comparison is first order in that extra abundance. It need not be a gravitational wave. This generalization fixes initial dark fields at the same volume and assumes isotropic stress for the added species.

**Judgments.** Conditional proved-math supporting corollary. The discrepancy survives comparison at equal ordinary density, although the earlier leading directional split cancels there. The sign is about coefficients. No uniform finite-amplitude remainder in k, measured growth effect, model preference or derivation of a calibration follows. The positive driver is supplied to both models. Recalibrating the local action separately for each changed homogeneous history would answer a different question. [Independent review](../reviews/2026-12-12-transfer/clock-shear-density.md)
