# Does the distant curvature have a unique leading coefficient?

**LV2/D42.** Keep the regulator, observer and paired preparations of [note 234](234-persistent-bounded-curvature.md). The signed bounds allow different subsequences of box volumes to approach different rescaled Ricci histories. Test convergence at the same exterior proper time on a common short interval. Hold the source profiles fixed in initial proper Cartesian coordinates, and hold the exterior data fixed or use the common O(B⁻¹) retuning of note 222. All branches have the compact-state margins and smooth surplus derivatives of note 234. The local tools are symmetric hyperbolic energy estimates and prescribed-scalar domain of dependence. [Beyer and Sarbach](https://arxiv.org/abs/gr-qc/0406003) · [Kato](https://doi.org/10.1007/BF00280740)

### Removing the box from the local comparison

Let j be either preparation and η=1/B. In scalar time retain a fixed coordinate ball D containing all initially disturbed regions and their local trial development up to the shortened common time. The exterior of each solution is exactly homogeneous there for its own scalar coefficient K, by [note 225](225-exterior-curvature-interval.md). For any of the two global-rate integrands F in note 231, its box average equals

    ⟨F⟩_B = F_e + η ∫_D (F−F_e) d³x.

Here F includes the volume Jacobian. All integrands and the fixed-volume correction are uniformly bounded. The denominator integrand is bounded below in the exterior. Consequently k_B = 2A T_e/N_e + O(η), where T_e is the trace of exterior extrinsic curvature. Uniformity holds in scalar time. The homogeneous exterior first-order evolution has smooth, locally Lipschitz coefficients in state and k. Compare it in scalar time to the limiting homogeneous constrained solution, with k₀=2A T₀/N₀. The incoming difference is O(η). Gronwall gives both exterior-state and k differences of order η on the common clock interval. Integrating K′=kK gives the same estimate for K itself.

Choose a fixed auxiliary period large enough that D has a homogeneous collar, with no wraparound during the comparison. Restrict the true solution to this fixed cell and extend periodically at the homogeneous faces. For its own prescribed k_B it solves the same local hyperbolic equations there; it need not solve a winding constraint on the auxiliary torus. For each j let the limiting local solution on that torus evolve the limiting incoming profile with prescribed k₀ and K₀. A difference energy on the fixed torus one Sobolev order below the uniform solution bound gives

    d‖δu‖/dt ≤ C(‖δu‖ + |k_B−k₀| + |K_B−K₀|).

Indeed the difference of principal matrices multiplies one derivative of the smooth comparison state; bounded surplus derivatives, Sobolev products and the direction-independent positive symmetrizer control it. Both prescribed histories enter algebraically in the lapse and metric sources; no time derivative of their difference is required in this estimate. This is the fixed-coefficient-history version of the [order-lowered estimate](231-uniform-winding-lifespan.md). Initial differences are O(η) in that norm since the smooth compact profiles depend smoothly on the common exterior retuning. Take the norm order high enough for pointwise evaluation. The local fields and their integrals on D differ by O(η). The conversion from scalar time to exterior proper time also differs by O(η), from the lapse estimate and positive lower bound. Bounded time derivatives allow all integrals below to be evaluated at a common τ.

### Coefficient from two local trials and a linear ordinary equation

Let I_j(τ)=∫_D s√γ d³x in the limiting local trial for j, using the leaf of the limiting homogeneous exterior observer. Put h_j(τ)=I_j(0)−I_j(τ). The exact winding identity in note 234 and the preceding convergence give

    a_{e,j}³ s_{e,j} = s_{e,B}(0) + η h_j(τ) + O(η²)

uniformly. Enlarging D adds a purely homogeneous contribution to I_j; its limiting density a₀³s₀ is constant, so h_j is independent of this choice. It also does not depend on the auxiliary period while the collar and pre-contact condition hold.

Write y=(a,ρ), u=a³s_e and, in exterior proper time, dy/dτ=F(y,u), R=J(y,u). Explicitly H²=(ρ+E_r(0)a⁻⁴)/(3M²), d=A/(A+b²u²a⁻⁶), F=(aH,−3Hρd), J=ρ(4−3d)/M². Use the same initial radiation density for the pair at each B. Let y₀,u₀ denote the limiting homogeneous control, with u₀=s₀(0) constant. Solve the finite-dimensional variational equation along it,

    ż = F_y z + F_u(h_eight−h_one),       z(0)=0,
    G(τ) = J_y z + J_u(h_eight−h_one).

Taylor expansion on the compact domain now gives, uniformly on the short proper interval,

    R_eight(τ) − R_one(τ) = G(τ)/B + O(B⁻²).

For the retuned sequence, first subtract the two exterior equations at the same B: their initial y and u, including any order-η retuning, agree exactly. Each full state lies O(η) from the limit, and the paired input difference is η times the difference of the h's up to O(η²). Hence Taylor remainders and changes in the derivatives F_y,F_u from their limiting values enter only at second order in the difference. Integration and the same Taylor estimate for J yield the formula. The shared retuning does not have to possess a first derivative in η. The constants refer to fixed proper units for volume and curvature. The signed lower and upper bounds of note 234 pass to G on the same shortened interval, giving positive multiples of τ² for τ>0. This argument establishes uniform convergence in values. It supplies neither the detailed numerical shape of G nor validity after causal contact.

**Interpretation.** To obtain the leading finite-volume coefficient it suffices to solve two local trial problems driven by the common homogeneous coefficient, then one linear exterior equation. The global adjustment is still required at finite B. With the identical constrained material and boundary data GR reproduces G. Empirical and explanatory superiority over ΛCDM remain open. General data with exterior constraint tails, box-dependent source scales or different incoming density limits require a new convergence argument. The [independent review](../reviews/2026-12-09-transfer/relic-minimum-and-curvature-limit.md) verifies the uniform remainder, including a common retuning without a derivative in inverse box volume.
