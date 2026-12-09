# 222. Does a bounded three-dimensional rearrangement leave a distant initial curvature signal?

**LV2/D42.** The plane example of note 219 changes the frequency of an extensive disturbance. Its energy contrast is not confined in all three directions. The independent publication referee proposed fixing the extrinsic curvature first to avoid tails in the inverse constraint. Test whether a single three-dimensional source and eight rescaled copies can have identical initial exterior data, identical charge and winding, and a distant Ricci response that remains finite as box volume increases at fixed background densities. A nonzero large-volume limit of the initial proper curvature difference would constitute an obstruction for this family of bounded sources. [Independent proposal](../reviews/2026-12-09-transfer/compact-curvature-and-trace-gravity.md) · [Initial equations](202-crossing-clock-compressions.md)

### Exact paired data with a common exterior

Take a flat proper cubic torus of volume V, M²>0, A,b>0, uniform positive radiation energy Eᵣ and both fluids initially normal to the slice. Fix a positive exterior dark density ρ_e and exterior label density s_e. Choose the common expanding H by 3M²H²=Eᵣ+ρ_e. Let N_e=√(A+b²s_e²) and K=−ρ_e b²s_e/N_e. Choose a smooth compact potential ψ with support in a proper ball of fixed radius, and a fixed small, nonzero amplitude absorbed into ψ. The matter density is now an output. With S=D²ψ and extrinsic curvature −H I+S the momentum constraint holds identically, and the Hamiltonian constraint requires

    ρ=ρ_e + M²[−2H tr S + ((tr S)²−tr S²)/2].

Here tr S² denotes the trace of the squared matrix. The perturbation is exactly zero outside the ball. Its signed spatial integral vanishes since the integral of a Laplacian is zero and ∫(Δψ)²=∫|D²ψ|². Its absolute integral is bounded independently of box size. Take the potential small enough that ρ>|K|/b uniformly. Inverting ρ=−KN/(b²s) gives

    s=√A |K|/[b √(b²ρ²−K²)],       N=√(A+b²s²).

These data lift to positive oriented spatial labels with total W=∫s dV, and have Q=∫Nρ dV. The construction solves the nonlinear constraints on the initial slice; the full Einstein evolution and gauge constraints still apply subsequently. The lift fixes the reference volume form globally. The comparison concerns the reduced stress, geometry and clock on the exterior; internal label names are immaterial. [Compact lift and canonical charge](175-compact-scalar-lift.md)

In the second preparation place eight disjoint half-radius copies of the bump inside a fixed bounded region, with potential ψ_j(x)=ψ(2(x−x_j))/4 in centered coordinates. The copies' Hessians take exactly the original matrix values with eight times smaller proper volume per copy. Outside them S=0. Hence the joint distribution of all six Hessian components, ρ,s,N,θ=3H−tr S and tr[(−HI+S)²] is identical on the whole torus in both preparations. Both Q and W agree exactly, as does k=Ḱ/K from the first winding derivative. No elliptic tail has to be dropped. Choose a nonconstant compact ψ with nonconstant inferred density, for example any smooth bump of sufficiently small amplitude with nonconstant Laplacian. Denote G_ψ=∫(s+N²/(b²s))|DN|² dV for the single bump. This is strictly positive and supported in its ball.

### The difference at fixed and increasing volume

The general winding evolution contains the same spatial term 2∫sN ΔN dV as in the plane computation. The other terms in the twice-differentiated identity use only the common joint distribution just listed, including the full shear norm in Raychaudhuri. Spatial rescaling multiplies |DN|² by four and preserves the total occupied volume. Thus for split minus single, with dots denoting scalar clock time,

    Δk̇=6A G_ψ/∫sN² dV.
    Δ(d²R/dτᵣ²)=−6p_e Δk̇/(M²N_e²),       p_e=K s_e/N_e<0.

The second identity is the exterior radiation-observer calculation of [note 219](219-remote-plane-curvature.md). The common exterior contains a marked point with identical local geometry, matter, all spatial derivatives, k and first proper Ricci derivative. The second proper derivative differs on every sufficiently large finite torus provided smooth developments exist. No extensive planar preparation is required.

At fixed exterior parameters G_ψ is independent of V, and ∫sN²dV=V s_e N_e²+O(1). One may instead prescribe the *same* winding and charge densities per box size. In variables (s_e,ρ_e), the map to (W/V,Q/V) is (s_e,N_eρ_e) plus V⁻¹ times a smooth bounded function independent of V for all boxes containing the construction. Its limiting Jacobian determinant is N_e>0. The implicit function theorem therefore gives adjusted exterior parameters for sufficiently large V which approach their prescribed homogeneous limits at rate O(V⁻¹). Positivity, a fixed small potential and phase-space regularity persist. In either comparison the two preparations in each pair have identical Q,W, and

    lim V ΔR″ = −36A p_∞ G_∞/(M² s_∞ N_∞⁴) > 0.

Consequently the local initial difference itself goes to zero as 1/V for this bounded rearrangement. The nonzero rescaled coefficient is not a finite residual for a single observer. This assertion is about initial proper-time derivatives. A later pulse can arrive through ordinary causal propagation. Exchanging a time limit with a large-volume limit, proving a uniform existence time, or bounding the connected action needs separate evolution and energy estimates.

**Assessment.** This family exhibits a finite-volume nonlocal response of a physical scalar from a bounded change of the initial data, and gives an explicit large-volume suppression under fixed global densities. GR supplied with the same constrained matter and entire compact preparation gives the same result. A prescribed scalar with an identical multiplier history for both preparations omits the required global adjustment. No measured signal, active signaling experiment or advantage over ΛCDM follows. The construction does not settle every finite-energy datum. To change the general locality decision, obtain a uniform finite-time bound on the winding and metric response for bounded-support data, or exhibit a regular sequence with a nonvanishing unscaled exterior observable and bounded source cost.

**Numerical check at fixed exterior densities.** In sample units A=b=M=s_e=1, ρ_e=√2 and Eᵣ=3, use the compact potential 0.004 exp[−1/(1−r²)] for r<1, zero outside. At 2048 radial cells, cubic boxes of side 8, 16 and 32 give initial ΔR″=0.0807013, 0.0100884 and 0.00126106. The corresponding VΔR″ values are 41.3191, 41.3221 and 41.3225. The code checks the exterior-subtracted energy integral and the common winding and charge corrections before comparing gradient integrals. The experiment holds the exterior fixed; the fixed-global-density sequence is the separate analytic argument above. [Radial quadrature](../experiments/bounded_curvature_source.py)
