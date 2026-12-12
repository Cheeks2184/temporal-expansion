# 575 · Smooth developments through the entire localized experiment

**LV2/P3.** [Registration a0170ce](../predictions/clock-local-lifespan.md). For [573](573-clock-local-action.md) and [574](574-clock-local-input.md) fix the torus, smooth interactions, incoming profiles, positive cone buffers and a closed dark-clock interval inside a regular homogeneous solution at zero parameters. Include a buffer beyond readout. Require a compact range inside 0<1−A/N²<1, K<0, positive volume and a regular reference chart throughout. This note permits small enough coupling and input after fixing those choices. It does not require pulse duration below the lifespan of a large-data estimate evaluated with unscaled force derivatives.

## Reduced equations

Use the first-order enlargement and symmetrizer of [234](234-persistent-bounded-curvature.md), based on [Beyer and Sarbach](https://arxiv.org/abs/gr-qc/0406003). Keep zero shift and the clock time gauge, using a slightly wider compact neighborhood for the evolution. Replace radiation by the reference and spectator multiplet. For each canonical scalar Y use its value, π=nY and dᵢ=∂ᵢY. For a circle coordinate evolve its periodic difference from the degree-one linear map, including the known constant slope in d. With lapse N, spatial metric γ and n the normal, the principal terms are

    ∂φ π ≃ N γⁱʲ ∂ᵢ dⱼ,     ∂φ dᵢ ≃ N ∂ᵢ π,     ∂φ Y = Nπ.

The energy π²+γⁱʲdᵢdⱼ plus the squared periodic value symmetrizes the block. The omitted terms contain first metric variables, connection, lapse gradient, extrinsic curvature and smooth potential derivatives. Evolve d by N∂ᵢπ+Nπaᵢ with independent lapse gradient aᵢ. The lapse-gradient defect obeys a homogeneous ODE, and the d defect has derivative Nπ times that defect, so both remain zero. All matter stress, including the sources in the geometric constraint additions, is algebraic. The principal blocks thus remain a direct sum. For the state U including K use the winding rate

    k=−2A ∫Nsθ dV / ∫N²s dV,       s=√(N²−A)/b,       ∂φ K=kK.

On the chosen neighborhood each integral is a smooth functional of the first-order state. The denominator stays away from zero. In Hʲ for integer j≥3 the integrands have bounded derivatives of any fixed order on bounded subsets with the stated margins, by the Sobolev product and composition estimates. Spatial differentiation of k vanishes. The source in the lapse gradient equation involves k but no time derivative of k. Thus the usual iteration for symmetric hyperbolic systems with a smooth source applies as in [231](231-uniform-winding-lifespan.md), including the difference estimate one derivative lower. See [Kato](https://doi.org/10.1007/BF00280740) for the local framework.

## Reaching readout and taking two variations

Write U₀ for the smooth reference at zero parameters and work at integer order m≥10 on the fixed torus. On a bootstrap ball of radius one about U₀ in Hᵐ, reduced if necessary for pointwise margins, the difference W=U−U₀ obeys the symmetric linear principal operator with coefficients at U. Its right hand side includes the coefficient difference times ∂U₀, bounded in Hᵐ by C‖W‖ₘ since U₀ is smooth. The interaction source is bounded there by C|ε|. The commuted energy and equivalence of norms give

    sup_{0≤s≤t} ‖W(s)‖ₘ ≤ C_T (‖W(0)‖ₘ+|ε|),       t≤T,

where T here denotes slab duration in clock coordinates. Constants include derivatives of the fixed pulse and the symmetrizer. The incoming norm is O(|α|) by the positive square root in 574. Choose the parameters so the bound stays strictly inside the bootstrap ball. The local iteration then restarts with a uniform positive step on this fixed slab. Higher finite Sobolev estimates propagate by tame energy bounds. In particular the admissible neighborhood may shrink when the pulse is shortened, but the mixed coefficient is evaluated at zero for each *fixed* pulse.

For clarity, write the normalized equation as U′=Bⁱ(U)∂ᵢU+S(U,ε). For a parameter direction i the first variation Vᵢ obeys the same principal equation with lower term DB[Vᵢ]∂U+DS[(Vᵢ,εᵢ)]. Its Hᵐ⁻¹ estimate is uniform. For two directions i,j, the second variation has the identical linear operator and additional forcing

    DB[Vᵢ]∂Vⱼ + DB[Vⱼ]∂Vᵢ + D²B[Vᵢ,Vⱼ]∂U
      + D²S[(Vᵢ,εᵢ),(Vⱼ,εⱼ)],

where the spatial contractions are implicit. This is bounded in Hᵐ⁻². These are actual parameter derivatives. Indeed first differences of U are Lipschitz in Hᵐ⁻¹ by subtraction. Taylor expansion of the divided equation leaves O(step) residual in Hᵐ⁻² against the first variational equation, including the product of a coefficient increment with a derivative of the quotient. The same subtraction gives Lipschitz first variations in Hᵐ⁻². Dividing their equation leaves O(step) residual in Hᵐ⁻³ against the second equation. Initial remainders have the same bounds by smoothness. The energy estimate gives convergence at those orders and subtraction gives continuity of second variations in Hᵐ⁻³. These losses suffice for joint twice continuous spacetime and parameter differentiation by the equations and embedding. No differentiability in the top norm is claimed.

## Physical solution

As in 231 freeze the resulting smooth k and K history. The local Einstein and prescribed-coefficient scalar system has the same dark lapse equation in scalar coordinates. Ordinary wave equations have light characteristics and the dark scalar is strictly hyperbolic with subluminal cone. The local physical Cauchy development from exact constraints therefore solves the same enlarged equations. Uniqueness, restarted from each regular slice and closed by continuity, propagates the constraints. Winding is preserved by the ratio defining k, charge by conservation as in [175](175-compact-scalar-lift.md), and smooth labels exist there with freely adjustable final names. The initial label map can be shared by fixing its pullback at launch. The ordinary reference map stays invertible near the readout by the inverse function theorem and the fixed buffers. Use the Einstein trace, algebraic in the first-order state, for R. Composition with the inverse chart is twice continuously differentiable in the two parameters. This closes the differentiability hypothesis for the smooth fixed-slab examples.

**Judgments.** Conditional proved-math supporting corollary. See the [independent lifespan audit](../reviews/2026-12-12-transfer/clock-local-lifespan.md). The same local argument applies with prescribed coefficient and ordinary canonical matter. Global response is the physical issue, separate from well-posedness in the preferred slicing. No empirical test, better prediction or scale derivation follows. Constants give no numerical device sensitivity, cutoff guarantee, nonlinear structure bound or late-time extension.
