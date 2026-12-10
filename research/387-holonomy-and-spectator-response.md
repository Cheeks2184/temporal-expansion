# Can a curvature holonomy generate the rolling density across matter histories?

**LV1/D46–D49.** The test registered at 627d659 starts with a physical input from quantum geometry. In a homogeneous effective Hamiltonian a holonomy can replace the unbounded classical curvature momentum by a bounded periodic function. The familiar improved-dynamics example leads to a finite density at a bounce. Here the necessary test is exact agreement with the restricted expansion across a family of ordinary dust abundances at fixed dark data. We grant arbitrary volume dependence before testing the momentum dependence. [Ashtekar, Pawlowski and Singh](https://arxiv.org/abs/gr-qc/0607039v2) · [Generalized background holonomies](https://arxiv.org/abs/1711.04991)

## Vary ordinary matter at a fixed material volume

Use a spatially flat cell of physical volume V>0 with one gravitational canonical pair {V,P}=1 and constraint

    C = V [ρ_m(V;D) − f(V,P,K)] = 0.

Here D is a freely varied ordinary dust energy, ρ_m=D/V plus any held-fixed ordinary components, and K is initially a fixed dark sector parameter. The lapse multiplying C is the lapse of the ordinary proper-time metric. A positive rescaling of C along with an inverse lapse rescaling changes the identification of proper time unless the metric prescription is also changed. The matter term is independent of P. There are no untracked gravitational moments, auxiliary modes or matter-dependent coefficients in f. Use ℏ=c=1, V of dimension mass⁻³, P of dimension mass³, and reduced Planck mass M. A finite torus or physically marked material cell specifies the volume. An arbitrary fiducial region in a noncompact model supplies no absolute cell calibration.

Hamilton's equation gives H=V̇/(3V)=−f_P/3. Write the required density as r(V,K)=K/√(V²+U²) for K,U>0, so K is an energy and U a volume. The target is 3M²H²=ρ_m+r. On an open expanding branch, varying D at fixed V,K sweeps an interval of P because f_P is nonzero. On shell the target becomes

    f_P² = 3(f+r)/M².

Differentiating at fixed V,K gives f_PP=3/(2M²). Matching the integration constant in the undifferentiated equation fixes

    f(V,P,K) = 3[P−P₀(V,K)]²/(4M²) − r(V,K).

Conversely this function gives the target H with the expanding choice P<P₀. Thus the quadratic is both necessary and sufficient locally in this representation. Only the observed open domain is fixed for a smooth f. If f is real analytic in P on the entire real line, the identity theorem forces this quadratic globally at each tested V,K. Bounded analytic trigonometric choices fail even if separate momentum branches can be chosen for each D. Indeed the analytic residual f_P²−3(f+r)/M² either vanishes identically or has a discrete, hence countable, zero set. Its f-values cannot cover an interval of matter densities in the latter case. A smooth modification outside the tested patch, a noncanonical symplectic bracket described in other variables, or additional variables carrying independent data require their own treatment. A regular two-dimensional bracket can be brought to the displayed form locally while retaining V, but boundedness in a particular momentum coordinate need not survive.

## What becomes of the clock?

With K fixed, the momentum translation P→P−P₀ is canonical and changes the homogeneous action by an endpoint term. With K a conserved momentum conjugate to a cyclic clock T, the translation also affects the reading. Take the type-two generating function V P′+T K′+S(V,K′), where S_V=P₀. It gives P=P′+P₀, K=K′ and T′=T+S_K. In the new variables the proper-time energy constraint is exactly

    C = −3VP′²/(4M²) + Vρ_m + Vr(V,K).

Consequently Ṫ′=V r_K. If r is known on a charge interval with fixed U and fixed independently chosen normalization, this gives Ṫ′=V/√(V²+U²), the calibrated restricted clock rate. In the original variables Ṫ=V r_K−3VH ∂_K P₀. Requiring the same *original* clock reading at fixed V,K across the dust family forces ∂_K P₀=0 on the tested patch. A constant clock unit may be fixed once. Fitting a density at one charge alone gives no derivative with respect to charge. An observer would need a physical coupling identifying T or T′, especially if the two differ by a volume-dependent function.

At fixed K the effective pressure is −∂(Vr)/∂V=−KU²/(V²+U²)³ᐟ² and satisfies energy conservation. This stress and the homogeneous clock sensitivity are derivatives of the supplied cell energy. Transforming the momentum does not supply the kinetic theory of dark perturbations or a dark propagation cone. Adding a constant spectator density to ρ_m at fixed f produces the ordinary shift ΔH²=Δρ/(3M²) on the matching patch. Screening it would require another physical input. For a replicated homogeneous cell K and U must both scale with the number of material cells if the density is to be invariant. A quantum area gap alone has supplied neither this reference count nor the two physical normalizations.

**Assessment.** On this flat single-pair sector the complete ordinary matter response recovers the Einstein kinetic term up to the displayed local canonical transformation. A prescribed r then gives the target. This is an inverse result for a continuum of histories. A microscopic derivation of the additive r from separate physics could still earn explanatory credit. Exact equality fails for globally bounded real-analytic momentum dependence in these canonical variables. Approximate agreement over observational errors was not tested. The baseline given the same matter, cyclic pair, calibrated volume, charge and function Vr has identical homogeneous observables. Empirical adequacy and predictive superiority over ΛCDM remain open. Quantized states with independent moments, extra modes, and nonminimal matter couplings fall outside the test and would need their state, coupling, clock and stability costs counted.

The [independent review at a25ce37](../reviews/2026-12-09-transfer/vortex-and-quantum-volume.md) records the scope, prior art and counterchecks.
