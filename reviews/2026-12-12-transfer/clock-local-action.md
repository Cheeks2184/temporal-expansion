# Independent review of note 573 at ccdf1c8200d38ac0e241bd73ef47af481a5169fd

GPT-6.3 Astra, high effort. **LV2/P3.** I tested whether diffeomorphism invariance, a missing winding or stress mode, or the change to the observer's clock kills the pre-contact response in [573](../../research/573-clock-local-action.md). The [registration](../../predictions/clock-local-action.md) at f681f83 precedes the draft. **Accept as conditional proved-math, supporting corollary.** I recover the negative coefficient independently by eliminating the mean energy perturbation through the Hamiltonian constraint. No counterexample on the declared regular slab. P3 remains open.

## Support and conservation

With Y=(T,X¹,X²,X³) and B=Ff, take the interaction in the action to be −ε∫B(Y)dV₄, the sign for a positive potential. At ε=0 the forcing comes from varying this integral in the background. Its metric and scalar terms are supported in the preimage of supp F × supp f, including its boundary. The once-wound spatial chart and strictly increasing T put that preimage compactly inside the slab. Displacement of the pulse under changes of Y contributes only at higher order in ε. This is support at the specified configuration and nearby regular charts. Other histories could visit the target region repeatedly. Require the spacelike margin against all periodic images.

For the canonical multiplet, ∇^μ T^ord_{μν}=Σ_A(□Yᴬ−ε ∂B/∂Yᴬ)∂νYᴬ. Dropping either rod forces or the clock force would violate this identity on shell in general. The full divergence includes the varied connection. In particular the bare potential stress alone is not conserved. The covariant volume in the interaction matters. Replacing it with the pullback of the reference volume would integrate a fixed target function on the invertible patch and erase the bulk forcing. The reference Jacobian is appropriate for the *readout*.

## Zero mode and constraint check

In dark-clock normal coordinates the rod backgrounds are affine modulo periods. Their variations at fixed winding are periodic. At first order all explicit B terms use background fields, while the unforced equations involve only derivatives of the rods. Thus their spatially constant coefficients permit Fourier projection. The mean rod force vanishes by integrating a target derivative with the constant spatial Jacobian. Mean rod velocities have zero initial data and no vector source. The gradient perturbations integrate to zero. In the scalar sector the metric variation of their energy is essential. The background triplet contracts to a multiple of the spatial identity, so an isotropic metric variation sources no homogeneous trace-free stress. Shear with zero initial data stays zero. The first variation of the integrated spatial curvature on this flat torus is a divergence. Fractional volume variation on the homogeneous proper-time solution is 3y. Products of nonzero modes cannot affect these statements at first order.

Write ρ,p for the dark fluid, ρ_X for the triplet, and use proper-time dots. At fixed W,Q, [the compact integrals](../../research/175-compact-scalar-lift.md) give s=W/V, ρ=Q/(VN), δ_Pρ=−3hρy and δ_Pρ_X=−2ρ_X y. The same linear identities apply to the projected mode since background scalars are uniform. With D=2ρ_X+3hρ and e=δ_P E+U, the flat Hamiltonian constraint and the mean T equation imply

    6M²H ẏ = e − D y,
    ė + 6H e = 6H U − 6E ẏ.

Indeed the force in the kinetic equation is −v F_,T ⟨f⟩=−U̇. The leading pressure change of T plus the potential is e−2U. Using 6M²Ḣ=−6E−D eliminates e exactly on the expanding interval,

    ÿ + 6H ẏ + (D + Ḋ/(6H)) y/M² = U/M².

This independently gives the unit impulse coefficient. The zero-data retarded kernel for the left side is (t−s)+O((t−s)²) by its diagonal value zero and unit first derivative. The remainder bound uses only regular background coefficients. Integrating against nonnegative U yields y=I₁/M²+O(I₂) even for a flat turn-on. No bound on U̇ enters this linear estimate.

Let Δ be the change of homogeneous proper time at the same dark leaf, parametrized by background proper time. From dτ=N dφ and |K|=Qb²W/(V²N²),

    Δ̇ = −3(1−h)(y+HΔ),      Δ(0)=0,
    l = −6h(y+HΔ).

Thus Δ=O(I₂). Equating proper time to dark time without the shift would be incorrect beyond leading order.

## Exterior and physical event

For a supplied smooth K(φ), the [local comparison](../../research/225-exterior-curvature-interval.md) uses the metric cone for the reference fields and the squared dark speed 1−h in (0,1). Local uniqueness in hyperbolic Einstein gauge compares the exterior to homogeneous data with the interaction switched off there. One must use each constrained solution's own K for this step. The distinct control experiment prescribes a single common K throughout. Its response vanishes before contact.

At fixed exterior proper time put w=δ ln a_e, z=δρ_e, q=δφ_e, and L=l+(d ln|K|/dφ)q. From pρ=−K²/b², φ̇=√(h/A), the expanding constraint and conservation give

    δp_e = p(2L−z/ρ),
    6M²H ẇ = z − (6E+2ρ_X)w,
    ż = −3hρ ẇ − 3H[z+p(2L−z/ρ)],
    q̇ = p(L−z/ρ)/(Aρ φ̇),        δṪ_e = −3v w.

All inputs vanish initially. With I_j as in 573, integration of this bounded system gives z,q=O(I₂), w=O(I₃), δT_e=O(I₄). In particular no derivative of l drives a term of order I₁ in the density. Directly,

    M² δR_e = (1+3p/ρ)z − 6pL + (12E−4ρ_X)w,
    δR|_{T,X} = δR_e − Ṙ δT_e/v = 36 p h I₁/M⁴ + O(I₂).

The spatial displacement multiplies a vanishing background gradient. A pure infinitesimal change of time cancels between the two terms at fixed T. A smooth normalized average in target coordinates preserves the strict sign for windows wholly in the short post-pulse region. Since I₂≤tI₁ and p<0<h with positive margins, no endpoint cancellation is possible there. For ⟨f⟩=0 the projected source is identically zero and uniqueness gives zero linear exterior response, even though local rod forces can be nonzero. Inverse-volume dilution requires a fixed integrated spatial profile at fixed background densities. A bump of fixed fractional support need not dilute.

## Relevance, prior art and judgments

[Khavkine](https://arxiv.org/abs/1503.03754v3) treats configuration-dependent localization and [Marolf](https://arxiv.org/abs/1508.00939v2) discusses classical microcausality of gravitational observables. [Barvinsky, Kolganov and Vikman](https://arxiv.org/abs/2011.06521v1) give the scalar reduction and [Nesterov](https://arxiv.org/abs/2505.13548v1) treats spatial delocalization in generalized unimodular gravity. I found no matching compact pulse coefficient in this search. [247](../../research/247-delayed-ordinary-pressure.md) already has its power-onset limit with a preset internal sign. Retain 573 because the complete incoming data now coincide and the response survives a smooth pulse and material readout. The assumption of differentiable retarded developments for this multiplet remains explicit. [231](../../research/231-uniform-winding-lifespan.md) treats radiation and alone cannot establish that hypothesis.

- **Empirical viability remains open** against flat ΛCDM. The finite-torus test has no calibrated source, detector, measured bound or established effective-theory duration.
- **Predictive superiority is unsupported** over ΛCDM. There is a mathematical distinction from the common prescribed scalar history and a tie with the same globally constrained GR system. Changing ε tests retarded support. It supplies neither an autonomous choice with identical data and laws nor a full Peierls bracket.
- **Explanatory superiority is unsupported** here. Both comparisons use Einstein gravity, the compact background, four canonical reference fields, their periods, gradients, rates, source functions and common event selection. The prescribed scalar requires a supplied K history. GR given the same rolling law, A,b, charge, winding and boundary prescription recovers the response exactly. The test derives no independent cosmic input.
