# 515 · Short-time compact evolution below the previous gauge threshold

**LV2/P2.** [Target b195b7c](../predictions/curvature-frame-lifespan.md). The BSSN proof in [234](234-persistent-bounded-curvature.md) already covers the stated sound range. This alternative proof checks a formulation with curvature as an independent field and carries extra derivative costs. Revisit [231](231-uniform-winding-lifespan.md) with more derivatives of the initial data. The construction follows the curvature and frame methods of [Choquet-Bruhat and York](https://arxiv.org/abs/gr-qc/0202014) and [Disconzi and Pingali](https://arxiv.org/abs/1304.5739). Here the frame follows the dark normals, while a separate positive radiation fluid may tilt. The lapse evolution contains a spatially constant feedback. Use smooth constraint-satisfying data on the flat-coordinate tori of 231, with uniformly bounded local Sobolev norms of the **enlarged** state below at order m≥4 and uniform compact state margins. In particular the triad and inverse, lapse, dark multiplier away from zero, positive radiation density and boost are controlled. Require 0<c₋≤s=1−A/N²≤c₊<1 initially. Bootstrap on a slightly wider compact interval in (0,1), since the initial margins need not be invariant. Here s denotes squared sound speed, not label density.

## Principal blocks

Use t=φ, zero shift, n=N⁻¹∂t, and a Fermi transported spatial orthonormal triad eᵢ. Write Kᵢⱼ=−g(∇ᵢn,eⱼ), T=tr K, aᵢ=Dᵢln N. Use the conventions of 231 with λ its negative multiplier, l=√(N²−A)/b. Then

    n ln N = −sT+(N²−A)k/(AN),    ∂tλ=kλ,
    k=2A ∫ NTl dV / ∫ N²l dV.

These equations use no derivatives of the state. In particular eᵢk=0. The frame commutator [n,eᵢ]=aᵢn+Kᵢʲeⱼ evolves triad coefficients by ordinary equations. Take all spatial connection coefficients g(∇ᵢeⱼ,eₖ) as independent. Their n derivatives use the curvature identity

    ∇ₙ∇ᵢeⱼ = R(n,eᵢ)eⱼ + ∇ᵢ(aⱼn) + ∇_[n,eᵢ] eⱼ.

The derivative of aⱼ drops out under spatial projection. Differentiating the testing vector eₖ adds only algebraic terms. The spatial projection of the same identity on n in place of eⱼ evolves K. In the following ≃ drops only smooth zeroth-order terms in the enlarged state. Symmetrize that evolution, differentiate the lapse equation spatially and use the momentum constraint DᵢT=DʲKᵢⱼ plus algebraic matter flux. This gives

    n Kᵢⱼ ≃ −D₍ᵢaⱼ₎,     n aᵢ ≃ −s DʲKᵢⱼ.

The energy K:K+|a|²/s symmetrizes this block. Only s>0 is needed for positivity. The use of the constraint changes the reduced equations away from physical solutions.

Evolve the full Riemann tensor as six two-forms F_ab=R_abcd indexed by antisymmetric cd, temporarily without pair exchange symmetry. Use the spatial-time curl equations from ∇_[a F_bc]=0 and the spatial divergence equations from ∇ᵃF_ab=∇_c Ric_db−∇_d Ric_cb in the convention R_abcd=g(e_a,R(e_c,e_d)e_b). In components take b spatial for the divergence and one time index in the cyclic equation. Connections on cd are algebraic. This is six Maxwell principal blocks with positive electric plus magnetic energy. Replace Ric on the right by the Einstein matter expression. Dark stress derivatives are algebraic using a,K, the lapse equation and nλ=kλ/N. No derivative of k appears.

For radiation let r=(ln ρᵣ)/4 in fixed density units, v its unit four-velocity and Π=g+v⊗v the rest projector. Euler reads

    3 v·∇r + div v=0,     ∇ᵥv + Π dr=0.

Evolve these variables and the four covariant gradients (∇_a r,∇_a v), with vector variations perpendicular to v. Differentiate covariantly, commute ∇_a through ∇_b and project the vector output into the rest space. The commutator is algebraic curvature times v. Differentiating v and Π gives products of first derivatives. Thus each gradient has the original Euler principal operator. In a smooth rest basis the symbol at covector ξ has diagonal blocks 3v·ξ and (v·ξ)I and off-diagonal spatial components of ξ in that basis. It is symmetric and positive on dt since v·dt>0 and |ξ_spatial|<v·ξ there. Differentiating the rest basis in the gradient equations costs only connections and first derivatives already stored. This closes the Ricci source without spatial differentiation of any reduced unknown. Initial time derivatives for these gradient data use the invertible Euler time matrix. Initial spacetime curvature uses Gauss, Codazzi and the spatial Einstein equations, so the extra norms require spatial metric derivatives through m+2 and K through m+1, with the corresponding first derivatives of lapse and radiation.

## Uniformity and constraints

Use the exact lower terms from these tensor identities, replacing each connection and matter derivative by its stored value and using the stated constraint substitution. On the compact state neighborhood all time matrices are uniformly positive and all coefficients smooth. The ratio for k is uniformly Lipschitz in the sup norm by dividing both integrals by coordinate volume and using the positive lower denominator. It enters only lower terms. The shrinking-ball commuted energies and order m−1 Picard difference estimates of 231 now apply verbatim to these blocks. No volume factor or spatial derivative of the global functional enters. This yields a common positive clock interval for smooth data with the stated bounds. It gives no numerical lower time in Hubble units.

For constraint propagation fix the resulting smooth k(t) and λ(t). Compare locally with the ordinary Einstein development of the scalar action λ(φ)P(X) and radiation in wave coordinates. The scalar principal metric is Lorentzian with the common spacelike initial slice by the positive sound-speed and timelike margins. The Einstein wave source uses only first derivatives, and the scalar and Euler connections use only first metric derivatives. Standard local hyperbolic existence therefore applies for each fixed smooth profile and each finite torus. Transform to scalar time with transported spatial coordinates and the prescribed initial triad. The physical solution obeys all reduced equations with this prescribed k, including the momentum substitution. Uniqueness for the fixed-profile symmetric system identifies the two for their common interval. Restart at every regular constraint-satisfying slice, using continuity at a possible first endpoint as in 231. This propagates the auxiliary definitions and Einstein constraints without assuming a uniform wave-coordinate lifespan. The actual feedback then preserves winding and charge as in [175](175-compact-scalar-lift.md).

**Judgments.** Conditional proved-math supporting cross-check. [Independent review](../reviews/2026-12-11-transfer/curvature-frame.md). This route covers a compact neighborhood of sound speed squared 1/2 and the smooth preparations of [222](222-bounded-curvature-source.md) with sufficiently small amplitude. It does not give uniformity as s→0, a nonlinear cosmological lifetime, a causal domain of dependence for the feedback or an extension through dust crossing. GR supplied with the same constrained fluid shares this mathematical result. No observational test, predictive advantage or origin for the multiplier follows.
