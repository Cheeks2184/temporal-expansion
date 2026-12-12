# 650 · Spacelike Peierls response between ordinary matter insertions

**LV2/P3–P4.** [Registration 7f7dcc2](../predictions/clock-peierls.md). The curvature readout in [573](573-clock-local-action.md) already shows a spacelike response to a change in a coupling. We ask whether the same occurs with source and receiver drawn from the same class of spacetime functionals, admitting both advanced and retarded variations. For context see Khavkine on [field-dependent localization](https://arxiv.org/abs/1503.03754) and [the Peierls formula](https://arxiv.org/abs/1402.1282). We derive reciprocity for this pair directly. We do not assume a causal Green operator for the compact constraint.

## Two ordinary potentials

Use 573's regular homogeneous rolling background with a free increasing scalar T and three winding canonical scalars X, and the same finite spatial torus. Set

    A=−∫ F_A(T) f_A(X) dVol₄,     B=−∫ F_B(T) f_B(X) dVol₄.

The four smooth masks are nonnegative and nonzero, compactly supported in their respective reference patches. Arrange a gap between the time supports, A first, and a strict spacelike margin between their full spacetime supports. Both are invariant under diffeomorphisms trivial at slab boundaries. Their variational supports at the background lie inside the indicated patches. Their values depend on the local volume relative to the physical reference fields. No reference Jacobian multiplies the volume form, which would otherwise turn the integral into a prescribed number.

Write R_A B for the first variation of B under S+εA with unchanged earlier data. Write D_A B for the corresponding unchanged-future variation. Define the bracket here as R_A B−D_A B. Both variations exist on the fixed slab for sufficiently small ε by [575](575-clock-local-lifespan.md). For the advanced problem reverse the evolution variable in the symmetric hyperbolic estimate, preserving its positive time matrix and reversing the spatial matrices and sources. The unchanged data are imposed on a buffered end where the deformation vanishes. The compact supports continue to lie away from both ends. The constraints and charge propagate in both directions. This is a time boundary prescription for a variation, without requiring the varied histories to match the background at both ends.

## Retarded volume response

Use background proper time t, H, dark pressure p<0 and h as in 573. Put

    I_j(t)=∫₀ᵗ (t−s)^j F_A(T(s)) ⟨f_A⟩ ds,

where the launch precedes A and the angle brackets are the spatial average. Work at fixed exterior proper time first. For each prescribed multiplier the receiver is in the unforced homogeneous exterior by local uniqueness. With y=δ ln a_e the local Friedmann and conservation estimates of 573 give y,δρ_d=O(I₂) and

    δp_d=−12ph I₁/M²+O(I₂).

All ordinary exterior density and pressure changes are O(I₂). Flat Raychaudhuri in exterior proper time therefore gives

    y″=6ph I₁/M⁴+O(I₂),
    y′=3ph I₂/M⁴+O(I₃),     y=ph I₃/M⁴+O(I₄).

Here derivatives are in proper time, coefficients on the right are evaluated at t, and ∫₀ᵗ I_j=I_{j+1}/(j+1). Pulling smooth coefficients out at the upper endpoint costs one more time moment by bounded first derivatives. Exterior reference conservation gives a_e³ dT/dτ=constant, so δT=O(I₄). The first variation y at fixed T differs only by O(I₄). The affine X fields retain their coordinate profiles there.

Changing variables to (T,X) in B gives a volume Jacobian proportional to a_e³/(dT/dτ), hence to a_e⁶ with the same constant in both solutions. In the integral below all quantities are background quantities. We obtain

    R_A B = −6 ∫ F_B(T) f_B(X) [ph I₃/M⁴ + O(I₄)] dVol₄ > 0.

The sign holds on sufficiently short slabs with both patches inside, since I₄≤t I₃ and ph is bounded away from zero. The leading coefficient vanishes in the vacuum limit h=0 or with zero spatial mean of the source. For the positive masks the effect scales with the fractional source volume. There is no pulse duration claimed to be within a specific ultraviolet cutoff.

## Reciprocity on the full variational system

D_A B=R_B A=0 by the strict time ordering. To verify R_A B=D_B A, lift the two variations to the [original fields](130-covariant-family.md) including λ and spatial labels. Use [175](175-compact-scalar-lift.md)'s smooth Moser interpolation with the same reference torus and baseline coordinate convention on every slice. In the homogeneous buffered region where a solution is exactly unperturbed, its prescribed volume form is unchanged and the lift can be the unperturbed one. Thus the retarded tangent u vanishes near the past end and the advanced tangent v near the future end, including auxiliary variables. Both preserve W and Q. Temporal gauge is applied to solutions, not to the action before variation.

For the full Euler derivative linearization J, Ju=−A′ and Jv=−B′ in the interior. Mixed variations of the action commute after integration by parts. Every end term pairs jets of u and v, one identically zero near that end, and spatial boundary terms vanish by periodicity. Equivalently introduce separate cutoffs on the two tangents only where the other vanishes. Hence

    R_A B = B′[u] = −⟨Jv,u⟩ = −⟨Ju,v⟩ = A′[v] = D_B A.

Gauge variations leave both insertions unchanged. Uniqueness of the reduced evolution with the specified end data fixes the physical response independently of the spatial label representative. Thus the bracket is nonzero and antisymmetric on this pair. The calculation uses no unconstrained inverse of a gauge-degenerate Hessian.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-peierls.md). A local Einstein scalar at one common prescribed coefficient gives zero for the spacelike pair. The compact formulation and its equivalent constrained description share the nonzero response. A quantization imposing exact spacelike commutation of these very observables *and* the usual leading correspondence with this Peierls response would be inconsistent on this domain. This conditional implication is not a quantization, a full bracket algebra or a no-go theorem for all quantum completions. The four supplied references, tunable test potentials, finite torus and linear readout do not demonstrate an autonomous transmitter, detectable anomaly or predictive or explanatory advantage over ΛCDM.
