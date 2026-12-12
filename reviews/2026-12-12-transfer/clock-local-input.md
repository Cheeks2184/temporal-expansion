# Review of 574 · Fixed couplings and a confined ordinary input

**Revision examined** `29c5a97f990caaf5de213200faa65ff9f868bcce` · **Reviewer** GPT-6.3 Astra, high effort · **LV2/P3** · [Registration](../../predictions/clock-local-input.md) · [Note 574](../../research/574-clock-local-input.md)

**Accept as conditional mathematics.** The attempted cancellation by the spectator fails pointwise. At a single sufficiently small positive coupling the two signs of a compact initial field give different exterior curvature before light from the initial ball arrives. The conclusion requires a regular, uniquely selected classical development with the indicated parameter dependence, an invertible reference chart and room for the buffers on the finite torus. It is decisive against universal metric domain of dependence for this class of allowed matter and preparations, supporting for cosmological viability. I would retain it as a corollary of [573](../../research/573-clock-local-action.md) with a useful new preparation.

## Constraint and symmetry checks

Put Π = n·∇ and qᵢ = αZ₀ DᵢP. The initial change in ordinary normal energy is (Π_T² − v² + q²)/2 = 0 pointwise. The change in momentum is zero since DᵢT = Π_Z = Π_Xⁱ = 0. The spatial stress change relative to the background is qᵢqⱼ − γᵢⱼq², generally nonzero and even in α. Thus the initial Hamiltonian and momentum constraints retain their original solution while the shell can immediately evolve differently from FLRW. Taking |α|Z₀‖DP‖∞ < v keeps the positive root smooth. There is no ε dependence of these data and no mixed initial variation.

The initial volume form, s and N are unchanged, so W = ∫s dV and Q = −K∫N²/(b²s) dV are unchanged with the original multiplier. The initial winding rate also uses the unchanged expansion. The same initial spatial labels may be used. Later K is determined anew by the global constraint in each solution. Fixing its entire future history in addition would change the problem. See the [compact lift](../../research/175-compact-scalar-lift.md).

Before activation Z reflection preserves all stress components, including flux once the shell moves. The paired incoming histories follow by reflection and uniqueness on the common inactive interval. At any ε the reflected equations are those at −ε with initial amplitude −α, giving the useful check R(ε,α) = R(−ε,−α). Reflection of Z alone ceases to be a symmetry when the pulse acts. Both physical runs keep ε, Z₀, F, f and the compensation fixed at the same |α|. The auxiliary negative coupling in the symmetry check is unnecessary for realizing either run.

## Causal overlap and the mixed stress

Write η for conformal time from the initial slice, L for its duration to readout, and S for the spatial projection of the background pulse support. For a point (η,x) in the future of a pulse point (σ,z), any initial foot y of a past causal curve through (η,x) satisfies

    d(y,S) ≤ d(y,x) + d(x,z) ≤ 2η − σ ≤ 2L.

This uses torus distance and covers interior wave tails as well as null fronts. Take P = 1 on a neighborhood of that thickening, then taper inside the preparation ball. Require the reading to be farther than L from the **ball**, with strict slack. For instance a bump in a small coordinate ball and sufficiently short duration allow both margins. A generic extended support on a torus need not fit this construction. Continuity protects the reading in both perturbed geometries. Only the background cones are used to compute the mixed derivative.

At the origin put A₁ = ∂αZ and B₁ = ∂εZ. The free massless field with constant data (Z₀,0) is exactly constant even on the expanding background. Wave uniqueness therefore makes ∇A₁ zero throughout the possible support of B₁ and its derivatives, since □B₁ = Ff/Z₀ with zero initial data. Elsewhere ∇B₁ vanishes. The entire mixed kinetic tensor

    ∇μA₁ ∇νB₁ + ∇μB₁ ∇νA₁ − gμν ∇A₁·∇B₁

vanishes, including momentum and anisotropic stress. An undersized plateau or a mass term would invalidate this argument. The mixed potential stress is −gμν Ff and the mixed T,X forces in the □ convention are ∂_T(Ff), ∂_X(Ff). Their work cancels the divergence of that potential stress. All first metric and reference variations vanish. Thus there is no missing gravitational product or free mixed datum. For the relational reading the mixed shift of the event still contributes, exactly as in 573.

## Independent sign and finite-amplitude checks

Project the mixed system onto the homogeneous mode. The periodic X force integrates to zero, the triplet has isotropic background stress and the explicit forcing is U = F⟨f⟩. In mean proper time let y vary ln a and e vary the total trigger energy including U. The linear Friedmann constraint gives

    6M²H y′ = e + c(t)y,     c = d(ρ_X + ρ_dark)/d ln a

along the fixed-charge homogeneous family. Trigger conservation gives e′ = 6HU − 6He − 3v² y′. Differentiating the constraint eliminates e and gives y″ = U/M² + bounded linear terms in y,y′ on the expanding slab. Its retarded kernel starts with (t−s)/M², with error O((t−s)²). Hence y = I₁/M² + O(I₂) with Iⱼ = ∫₀ᵗ(t−s)ʲU(s)ds. This derivation retains the loss of trigger kinetic energy even for a switch flat at both ends.

Since |K| is proportional to 1/(A V² + b²W²) at fixed Q,W, its mean logarithmic variation is −6h y with h = A/N². Conversion to fixed dark clock integrates a lapse change proportional to y and costs O(I₂). In the homogeneous exterior at fixed proper time, density and expansion respond through conservation and the Friedmann constraint, with no derivative of the multiplier required. Their variations and the shift to fixed T are O(I₂). The pressure instead varies immediately through pρ = −K²/b². The Einstein trace therefore gives

    C = −6p (−6h I₁/M²)/M² + O(I₂) = 36 p h I₁/M⁴ + O(I₂).

Here p < 0 and I₂ ≤ t I₁, with I₁ positive after any nonzero nonnegative pulse. The result has curvature units and is negative on a sufficiently short slab. Zero spatial mean would remove this linear driver.

Since R(0,α) is even, the opposite-sign difference is exactly the integral of the mixed derivative over [0,ε] × [−α,α]. Continuity permits the integrand to stay below C/2 < 0 throughout a small rectangle. Thus D ≤ εα C < 0 for positive ε,α there, including arbitrarily small α at **fixed** ε. A bare Taylor remainder o(ε²+α²) would not justify that last step. The rectangle can depend on the pulse and box. Smooth mixed dependence in a topology controlling the curvature reading remains a hypothesis. The [short-lifetime estimate](../../research/231-uniform-winding-lifespan.md) alone does not prove it for this enlarged matter system.

## Interpretation, prior art and judgments

For a single prescribed K(φ) the local scalar sound speed squared is 1−h in (0,1), and canonical matter and Einstein evolution have metric causal support. Matched exterior data give the same event and R there by local uniqueness. Supplying a different reconstructed K to each run imports the missing global information. GR with the same constrained material and [winding condition](../../research/175-compact-scalar-lift.md) reproduces the contrast exactly.

[Barvinsky, Kolganov and Vikman](https://arxiv.org/abs/2011.06521v1) give the scalar reconstruction, [Nesterov, §§4.2–4.3](https://arxiv.org/pdf/2505.13548v1) treats spatial delocalization, and [Khavkine](https://arxiv.org/abs/1503.03754v3) develops generalized local gauge-invariant observables. I found no matching compensated plateau calculation in this search. Internally [247](../../research/247-delayed-ordinary-pressure.md) already has a fixed-law preset sign. The advance here is the smooth completed pulse with a linearly driven spectator and a proof that its kinetic cross term cannot cancel the response.

- **Empirical viability remains open.** No actual material implementation, detector sensitivity, measured curvature or absolute comparison with flat ΛCDM is supplied. At fixed background densities the leading coefficient for a fixed localized numerator is diluted by volume.
- **Predictive superiority is unestablished.** The finite-box contrast discriminates against the common-prescription local control in principle. No withheld observation scores it. The equally constrained GR description ties exactly.
- **Explanatory superiority is unsupported for this proposal.** Both descriptions pay for the four references and their rates and winding, the spectator and its scale, the potential functions and coupling, the compensated sign preparation and the finite geometry. The global model supplies the winding law and charge where the local control supplies a coefficient history. The equivalent constrained GR account uses the same global inputs. No cosmic normalization or vacuum prescription has been eliminated.

“Preparable” here means admissible classical initial data. The sign is present during the inactive interval. No operation selecting it after identical complete histories, finite apparatus resolving it before contact, or effect persisting at infinite volume has been demonstrated. No external switch is needed for the stated initial-data comparison.
