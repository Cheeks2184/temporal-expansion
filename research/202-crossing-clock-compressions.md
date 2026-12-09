# 202. Which metric data accompany two crossing dark compressions?

**LV2, D42.** Can two localized, differently oriented dark compressions satisfy the Einstein and dark constraints with the same initially uniform radiation as the homogeneous reference? A failure at the initial surface would obstruct this preparation. A mixed metric response absent in the plane solution would identify a term that a four-leg calculation must carry. The baseline is the same constrained matter in ADM gravity. The plane data and lapse-only counterexample give two checks. This is a classical initial-value calculation. [Plane preparation](187-plane-dark-compression.md) · [Lapse-only counterexample](../reviews/2026-12-09-transfer/localized-lapse-action.md)

## Common physical inputs and dark energy

Use units c=1, M²=1/(8πG), and a connected rectangular flat proper torus of volume V. On a constant-clock leaf choose smooth label density s=dU/dV>0, with mean s₀=W/V and charge Q>0. Fix A,b>0 and choose the expanding sign. Radiation is an ideal fluid initially normal to the leaf with uniform energy Eᵣ>0. There is no freely specified incoming tensor shear in this construction. All averages below use proper volume. These are common inputs to the compared formulations. Introduce y=s/s₀ and x=A/(b²s₀²)>0. The regular lapse, multiplier and dark density follow from the winding and clock charge:

    N²=A+b²s²,    λ=−b²Q / ∫(N²/s)dV,    ρ=−λ N/(b²s).

A smooth degree-one spatial label map exists by the equal-volume construction of note 175. The algebraic clock law and the initial spatial Euler equation hold for any such s. Both fluids carry zero normal-frame momentum. Write ρ₀ for the homogeneous dark density at the same Q,W,V. Then

    ⟨ρ⟩/ρ₀ = √(1+x) ⟨√(1+x/y²)⟩ / (1+x⟨1/y⟩) ≥ 1.

The scalar product of (1,√x) and (1,√x/y) is at most the product of their lengths pointwise. Equality requires y=1 everywhere. For y=1+εf with ⟨f⟩=0 the ratio is 1+ε²x⟨f²⟩/[2(1+x)²]+O(ε³). The mean excess is O(1/V) for a fixed compensated profile of bounded support and amplitude bounded away from y=0 at fixed background densities. Its integrated energy can stay finite. This estimate compares initial proper energies in a common sector. [Charge identity](170-restricted-charge-variance.md) · [Label lift](175-compact-scalar-lift.md)

## Solving the constraints

Prescribe the intrinsic flat metric and set the mixed extrinsic curvature to Kⁱⱼ=−Hδⁱⱼ+DⁱDⱼu, with constant H>0 and a periodic mean-zero u. Here D is the flat proper derivative, K is negative on an expanding homogeneous leaf, and the initial shift can be set to zero. The momentum constraint holds pointwise because divergence of the Hessian equals the gradient of its trace. The Hamiltonian constraint is

    (Eᵣ+ρ)/M² = 3H²−2H Δu + [(Δu)²−|D²u|²]/2.

On a periodic flat torus two integrations by parts equate the integrals of the two quadratic terms. Thus H²=(Eᵣ+⟨ρ⟩)/(3M²) exactly and the mean normal expansion is 3H. The energy inequality bounds this expansion from below by the matched homogeneous value. The intrinsic volume expansion in clock time includes the nonuniform lapse as well.

For existence near uniform data, subtract the mean equation. The nonlinear map from mean-zero periodic functions in the Hölder space C^{2,α} to mean-zero C^{0,α} functions (0<α<1) has derivative −2H₀Δ at u=0. It is an isomorphism on each fixed torus. The implicit function theorem gives a unique small solution within this Hessian ansatz for all sufficiently small smooth density contrasts. The choice removes free tensor data. The inverse and the smallness neighborhood can depend on the box. No uniform infinite-volume existence estimate follows. For one plane direction the Hessian has rank one and the quadratic invariant vanishes pointwise, recovering note 187 exactly. This extends the initial construction to smooth localized profiles without choosing radiation to cancel the dark density. [York on the initial constraints](https://doi.org/10.1103/PhysRevD.13.1532) · [Generalized unimodular scalar reduction](https://arxiv.org/abs/2011.06521v1)

## Mixed response and its interpretation

Take y=1+εf+ηg for two nonzero plane harmonics on the torus with nonopposed, nonparallel wavevectors k,l. Define d_f=Δ∂εu and d_g=Δ∂ηu at zero amplitudes. Then d_f=−∂ερ/(2H₀M²), and similarly for g. Both H derivatives vanish to first order. The first Hessian for f is d_f times the projector along k. The mixed derivative of the quadratic invariant including its factor of one half is therefore

    d_f d_g [1−(k·l)²/(|k|²|l|²)].

Writing θ=−tr K, the mixed correction to its *fluctuating part* is

    2H₀ ∂ε∂η(θ−⟨θ⟩) = ∂ε∂η(ρ−⟨ρ⟩)/M² − d_f d_g sin²(angle).

The product has zero spatial mean for these distinct harmonics. This geometric contribution survives subtracting each compression alone. It is largest in angular weight for perpendicular waves and vanishes for parallel waves. For a packet one superposes the linear Hessians before contracting the two tensors. The resulting inverse Laplacians can give metric tails outside the packet. The density-only large-volume estimate above gives no tail bound for the metric.

The compressions are physical initial perturbations. Two states with different proper dark density profiles can have the same intrinsic metric, radiation density and radiation velocity. At short wavelengths these data excite standing pressure disturbances as in note 187. A local interpretation requires wavelength ≪ packet width ≪ H₀⁻¹ and a regular effective theory at that wavelength. Harmonic tests of the initial equation do not require this hierarchy. The mixed trace is an initial constraint response; evolving a travelling packet, fixing its canonical normalization, and computing a connected four-leg action require further equations. In particular the angular factor here is not the cross section or a correction factor to the contact in note 171.

**Judgments.** The regular fixed-sector action admits these data on each fixed torus, with the stated restriction on contrast. Empirical adequacy and the physical early cutoff remain open. There is no withheld observation. Equivalent constrained-scalar data give the same initial stress and geometry. Neither dark scale, the constraint itself, nor a vacuum selection follows from the ADM construction. Next compute the trace-free tidal response and radiation acceleration in the subsequent overlap, retaining the metric tail and charge endpoint in the connected variation.

[Independent energy identity and ordinary-GR comparison](../reviews/2026-12-09-transfer/crossing-and-exceptionality.md) · [Fourier constraint replay](../experiments/crossing_clock_constraints.py). For grid sizes 17³ and 25³, the maximum absolute mixed-response discrepancy was below 5.3×10⁻⁷ at mixed-difference step 0.001 for the three directions tested. The numerical calculation checks the stated ansatz in dimensionless units.
