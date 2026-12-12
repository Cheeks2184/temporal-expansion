# 504 · Which kinetic information controls the fourth-order pressure?

**LV2/P3.** Generalize the [radiation counterexample](503-annular-free-streaming.md) to initially isotropic, spatially uniform, collisionless species of fixed mass on the plateau. Test whether the extra term is determined by their initial energy, pressure and leading anisotropic stress alone. Use the dust orthonormal frame and the [massive covariant hierarchy](https://arxiv.org/abs/astro-ph/0203507) as physical context. Work directly with moments of the Liouville equation. Assume smooth distributions with sufficient decay and regularity for differentiation and integration by parts. The preparation applies on an open set of the launch slice, before any crossing or boundary signal.

Let p be momentum magnitude, ε=√(m²+p²), l the unit direction and D=p∂p. Write ⟨w⟩ for the initial integral of w f₀ against p²dp times a common normalization, averaging angles to one. For general f let M_w be the corresponding moment. Its energy and pressure weights are ε and P/3 respectively, with P=Dε=p²/ε. Define

    A_w = ⟨(3+D)w⟩/3,     Q_w = ⟨(3+D)Dw⟩/15.

The expansion source in Ṁ_w is −θ times the instantaneous A_w. The shear source is −σ contracted with the trace-free angular moment of Dw. To see this, in a spatially parallel frame at the event the redshift term in ∂τ f is (θδᵢⱼ/3+σᵢⱼ)pʲ∂_{pᵢ}f. Integration by parts in the three momentum coordinates gives these two terms. The streaming term is minus the spatial divergence of the moment with vector weight w(p/ε)l, using the spatial covariant derivative. Dust acceleration and vorticity vanish.

At first order f₁=H Df₀ is isotropic, H=θ/3 initially. The first anisotropy is −(Df₀) Eᵢⱼlⁱlʲ τ²/2, using the electric Weyl tensor E of [499](499-expanding-compensated-annulus.md). Thus the trace-free directional moment of Dw starts at Q_w E τ² by angular integration. The order-three dipole from streaming this term is proportional at every p to div E=0. The isotropic coefficients through order two have no spatial gradients. Other terms acting at this order preserve even parity. Therefore the weighted flux is O(τ⁴), and its divergence cannot contribute through fourth order. The shear stress can affect later shear coefficients, but the leading σ=−Eτ and uniform Ricci focusing and spatial trace derivatives through order two still hold. All scalar moments have spatially uniform coefficients through order three by the same moment equation.

With Z=Δ(E:E)τ⁴/12 the first spatial difference is

    ΔM_w = (A_w+3Q_w)Z + O(τ⁵).

Indeed the expansion difference is −Δ(E:E)τ³/3, and shear work supplies +Q_w Δ(E:E)τ³. The factor three reflects the time integration and definition of Z. Summing Q over the collisionless components and writing Qρ for the energy weight, Qp for the pressure weight, [502](502-equal-density-pressure.md) becomes

    Δp_equal = [4y Fd + 3(Qp−C Qρ)] Z + O(τ⁵),     C=ṗ_total/ρ̇_total.

The total initial ρ̇ and ṗ include the kinetic terms −θ A_w. In particular A_ε=ρ+p, A_{P/3}=5Qρ/3. No assumption of a thermodynamic equation of state enters.

## Missing moment

With z=p²/ε² one obtains

    Qρ=⟨ε(5z−z²)⟩/15,       Qp=⟨ε(10z−9z²+3z³)⟩/45.

For z=1 these reduce to 4ρ/15 and Qρ/3, recovering 503. For nonzero mass the cubic moment is independent. In the energy-weighted z measure choose any smooth positive bump supported strictly inside (0,1). Multiply it by 1±δg where g is z³ minus its orthogonal projection onto 1,z,z² with that bump as weight. For sufficiently small δ>0 both distributions are positive in the support. They give identical density, pressure, Qρ and initial pressure slope. Their cubic moments differ by twice δ times the positive squared norm of g. The change of variable back to p is smooth there. Thus a leading quadrupole amplitude does not suffice for the subtraction.

**Judgments.** Conditional proved-math supporting corollary. The spatial Ricci tensor itself develops anisotropy. A free ordinary momentum distribution can change the inferred pressure contrast at fixed lower moments. Neither cosmology derives that distribution here. No measurement or predictive ranking follows. Next check whether the cubic time coefficient of the measured anisotropic stress resolves Qp without supplying an external distribution.
