# 180. Does a compensated perturbation regenerate the winding excess?

**LV2 and D42.** The exterior pressure test in note 178 vanishes at first order in time for a trace disturbance of zero mean. Does that compensation persist when Einstein gravity and ideal radiation evolve the initial data? Compare the scalar with coefficient K(t) fixed to the homogeneous history against the compact constrained theory at the same winding and dark charge. A nonzero second clock-time derivative of the integrated volume after its value and first derivative match would be a nonlinear obstruction. The decision concerns admissible classical initial data. No parameter fit enters.

**Initial state.** Use the torus data of [note 178](178-compact-pressure-response.md) in c=1 units. The scalar clock is homogeneous on its own slices and has uniform positive lapse N at the initial epoch, N²>A. Both data sets have the same flat spatial metric, negative coefficient K, rest pressure p and energy density ρ. The expansion is θ=θ₀+f with a smooth compactly supported trace perturbation satisfying ∫f dV=0, and the extrinsic curvature is pure trace. The Hamiltonian and momentum constraints fix the energy and momentum densities of the tilted radiation. Sufficiently small amplitude and first derivative of f preserve a positive timelike radiation state. Relative to the homogeneous data the radiation preparation changes. Put s=√(N²−A)/b, k=d ln|K|/dt and I=∫s dV, with t the value of the clock. Choose spatial coordinates transported along the normals so the shift vanishes. The final integrated quantities are independent of periodic spatial reparameterizations. Quantities without an argument in the result denote their values on the initial slice.

**Time derivatives of the integrated constraint.** Energy conservation gives DₜN=(N²−A)(Nk/A+θ) with Dₜ=N n·∇. The rate of the measure s dV is L=N²k/A+2Nθ. Hence I′=∫L s dV and I″=∫(L²+DₜL)s dV. The shared homogeneous coefficient fixes k and k′ for both scalar evolutions. Equal means of θ give equal I′. At the initial epoch the normal acceleration and its divergence vanish because the lapse is spatially uniform. In the timelike Raychaudhuri equation vorticity and shear vanish there too. With M²=(8πG)⁻¹ and Eᵣ=M²θ²/3−ρ the normal-frame radiation energy, the radiation trace vanishes at any tilt. Consequently

    Rₙₙ = (ρ+3p)/(2M²) + Eᵣ/M²,
    Dₜθ = N[−2θ²/3 + (ρ−3p)/(2M²)].

The scalar is coupled to the metric and radiation through these equations. The homogeneous comparison satisfies the same equations with f=0. Expanding the time derivative gives

    DₜL = (2Nk/A+2θ) DₜN + (N²/A)k′ + 2N Dₜθ.

After subtraction, the constant terms cancel and the linear terms integrate to zero. The three contributions to the coefficient of θ² are 4N² from L², 2(N²−A) from lapse evolution and −4N²/3 from the normal expansion equation. Writing Δ for perturbed minus homogeneous at fixed K(t), the exact initial identities are

    ΔI = ΔI′ = 0,
    ΔI″ = s [(14/3)N²−2A] ∫ f² dV > 0   (f nonzero).

An [exact rational regression](../experiments/compact_winding_response.py) differentiates the density and reconstructs the lapse and volume from the stress, with a compensated cosine trace. The bracket is positive everywhere on the regular branch. Both configurations also match the initial dark charge. This is a necessary local-in-time comparison for smooth developments. The initially vanishing normal acceleration does not imply it stays zero later. [Original constrained action](https://arxiv.org/abs/2011.06521v1) · [Compact charge and winding](175-compact-scalar-lift.md) · [Einstein–matter constraints](https://arxiv.org/abs/2106.15027v2)

**Response at fixed winding.** If a smooth constrained evolution exists for the perturbed data, K and k initially agree with the homogeneous values. Differentiating its exact constraint I=W twice forces a different rate derivative,

    Δk′ = −(A/N²)[(14/3)N²−2A] (1/V)∫ f² dV.

For two mean-compensated initial traces f=ε₁f₁+ε₂f₂, the mixed coefficient in ΔI″ is twice the same positive prefactor times ∫f₁f₂ dV. Disjoint supports have zero mixed term at this epoch. The self term for each nontrivial fixed-size packet is finite as V grows, whereas the homogeneous adjustment Δk′ is diluted by V. With a noncompact asymptotic background the interpretation of the finite excess depends on which reference volume the boundary holds fixed. [Relative boundary data](179-noncompact-scalar-lift.md)

**Three judgments.** This coupled example shows why matching the background scalar and canceling a linear spatial average do not suffice for nonlinear transfer at fixed winding. The result concerns initial curvature and tilted radiation disturbances, not an incoming eigenmode of the dark scalar. It supplies no four-point amplitude, cutoff, empirical test or advantage over ΛCDM. A conventional constrained description with the same volume premise gives the same result, and both physical dark scales remain inputs. The missing comparison is an on-shell scalar packet with its induced lapse, shift and spectator response through overlap, evaluated in a specified charge and boundary sector. [Independent scientific review](../reviews/2026-12-09-transfer/winding-and-asymptotic-radiation.md).
