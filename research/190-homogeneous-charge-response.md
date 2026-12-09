# 190. Does the homogeneous winding response have a null direction at fixed clock charge?

**LV2, D42.** In the connected-action calculation a packet of fixed physical size can shift a homogeneous coefficient by order inverse volume. A term linear in that shift in an extensive action could survive. Test two specified homogeneous boundary problems before transferring this argument to a packet. A null direction in the winding response on a regular finite clock interval would obstruct a unique causal adjustment. A nonzero first multiplier variation at fixed canonical charge and prescribed spatial geometry would obstruct stationary cancellation in that ensemble. This is a classical calculation with no validation data.

## Fixed initial charge in clock time

Use the expanding flat FLRW torus, common Einstein mass M, a single ideal radiation component at rest and the regular square-root scalar of [note 175](175-compact-scalar-lift.md). Prime denotes time measured by the increasing scalar clock. Let V denote proper volume, I the integrated scalar measure on the slice, s=I/V, and N the proper time per unit clock time. The physical constants A,b and the spatial winding W are positive. For a homogeneous trial scalar with coefficient K(t)<0, define q=A/N². Conservation of scalar stress and radiation entropy, the Friedmann constraint, and the square-root constitutive equations give

    N² = A+b²s²,       ρ = −KN/(b²s),       ρ+p = qρ,
    V′/V = y = N√[3(ρ+E)/M²],       ρ′/ρ = −qy,       E=Eᵢ(Vᵢ/V)⁴ᐟ³.

On the timelike branch scalar stress conservation gives the scalar equation since the clock derivative never vanishes. Take Vᵢ and Eᵢ fixed. The initial canonical momentum of the clock in the original constrained system includes the spatial-label term. On a trial scalar slice the corresponding initial condition is

    Q = −Kᵢ[W + AVᵢ/(b²sᵢ)].

It follows by differentiating the homogeneous action before imposing winding, as in [note 189](189-compact-clock-charge.md). It equals NρV on the reference solution I=W. Off that surface the two expressions differ by K(I−W). Prescribing a profile K(t) in the trial scalar equations does not conserve this canonical combination in the interior, where its derivative is K′(I−W). Only its initial value is fixed in this test.

The equations allow either I(t) or K(t) as the input. With I given, take s=I/V, use the stated N, and integrate (V,ρ). The initial Kᵢ follows from Q and Iᵢ, and the constitutive law gives ρᵢ. At subsequent times recover K=−b²sρ/N. Conversely, with K given, solve the initial charge equation for sᵢ, compute ρᵢ, and set

    r=−K/(bρ),       N=√[A/(1−r²)],       I=(V√A/b) r/√(1−r²).

Integrating the same two evolution equations with these substitutions recovers I(t). For trial profiles sufficiently close to a regular reference, the initial solution has sᵢ>0 and 0<r<1 throughout the finite interval. Ordinary uniqueness makes the constructions mutually inverse. If the incoming state also fixes Iᵢ=W, the allowed K perturbations vanish initially. The construction permits initial variations to display the role of the canonical charge.

For clarity, linearize about I=W. Write u=δln I, h=δln(−K), v=δln V, d=δlnρ and f=ρ/(ρ+E). Set z=u−v. The linear maps are specified by

    h = d+qz,       v′=y[(1−q)z + (fd−4(1−f)v/3)/2],
    d′=−qv′+2yq(1−q)z,       vᵢ=dᵢ=0.

Indeed the initial charge condition gives hᵢ=qᵢuᵢ and the dark constitutive law gives dᵢ=0. For prescribed u insert z=u−v. For prescribed h insert z=(h−d)/q and recover u=v+z. With bounded background coefficients and q bounded away from zero on a compact interval, both are linear initial-value ODEs forced by the undifferentiated input. Gronwall bounds the output sup norm by a finite constant times the input sup norm. In particular there is no homogeneous kernel on this space of histories. The fractional response is independent of the reference box size at fixed densities, Q/Vᵢ and W/Vᵢ. The constants need not be uniform toward the early endpoint q→0. Holding NρV fixed on trial initial slices would give hᵢ=(2qᵢ−1)uᵢ, creating a spurious degeneracy at qᵢ=1/2 for the canonical problem.

## Fixed-charge variational check in proper time

Here the independent variable is matter proper time τ, the multiplier λ(τ) is varied as an independent field, and the homogeneous spatial volume history V(τ) is prescribed during that variation. The clock field is cyclic. Eliminate its velocity at fixed momentum Q by subtracting Q times the clock endpoint displacement from the action. The resulting dark Routhian (the Lagrangian after this partial Legendre transform) is −H with

    H(Q,V,λ) = √[(Q+λW)²/A + λ²V²/b²],
    ∂²H/∂λ² = Q²V²/(Ab²H³) > 0.

The positive Hamiltonian is the branch with λ<0 and future clock motion Q+λW>0 near the stationary solution. The derivative vanishes at λ*=−QW/(W²+AV²/b²), and H*=QV/√(AV²+b²W²). Differentiating H with respect to Q recovers the clock velocity 1/N there. The first variation in λ vanishes pointwise, including for time-dependent prescribed V. Holding Q,W,V proportional to box size B makes H and its second derivative proportional to B near λ*. Over a bounded proper-time interval, an O(1/B) shift in λ around λ*(Q,V) at the same prescribed geometry therefore changes the homogeneous dark Routh action by O(1/B). The linear extensive term cancels in this variational problem. A variation of V contributes separately through ∂H/∂V, even at stationarity.

The charge endpoint term matters. Undoing the Legendre transform adds Q times the clock displacement, whose variation can be finite if Q is extensive and the displacement changes by O(1/B). A fixed final clock or fixed final gravitational geometry requires compatible endpoint data. The clock-time initial-value inverse above supplies no two-endpoint inverse for gravity. A localized state also carries inhomogeneous scalar, radiation and metric stresses. The homogeneous Routh calculation does not evaluate those contributions or their connected four-leg subtraction.

**Standing and next test.** The causal homogeneous inverse and the fixed-geometry stationary cancellation are limited steps toward domain control. Empirical viability and predictive superiority over ΛCDM receive no observational test. The conventional constrained scalar shares the charge and label boundary term and gives both derivations with the same inputs. Explanatory superiority over that baseline remains unsupported. To change the physical-cutoff judgment, specify normalized incoming modes, the proper gravitational and clock boundary terms, and compute the mixed four-leg action including the perturbed volume and radiation. The constrained reduction and nonlocal Hamiltonian formulation are prior art. Independent review of the boundary and ensemble qualifications is required. [Barvinsky, Kolganov and Vikman](https://arxiv.org/abs/2011.06521v1) · [Nesterov](https://arxiv.org/abs/2505.13548v1) · [Finite-volume control](188-finite-time-volume-response.md)

The [independent referee](../reviews/2026-12-09-transfer/homogeneous-charge-response.md) recovers both inverses for smooth trial scalar histories and their bounded linear extension to continuous forcing. Two endpoint counterexamples sharpen the result. At fixed geometry the stationary charge action is linear in Q, so every Q>0 gives exactly the same clock displacement. In the coupled initial-value equations a positive winding pulse just before the final slice changes its volume even if the winding has returned to its original value. The causal inverse cannot impose that additional final condition.
