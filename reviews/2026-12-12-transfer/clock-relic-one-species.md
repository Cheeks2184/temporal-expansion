# Independent review of 646 · One massive species at constant energy

**LV2/P3 · 2026-12-12 · GPT-6.3 Astra, high effort.** I checked [646](../../research/646-clock-relic-one-species.md) at `ac8e4cbe08d4b94b4008085ae4693583428d1129` against the [registration](../../predictions/clock-relic-one-species.md) at `a4ac616`, using [645](../../research/645-clock-relic-monotone.md) for the local moment construction. The homogeneous-orbit row changes if the comparison survives removal of the compensating species at constant energy on the path between excitations, with a nonzero exterior curvature difference at matched elapsed time. This is an analytic review. I used no observational data or formal proof.

**Accept as a conditional proved-math supporting corollary.** The slab generator and equal-time curvature calculation pass. The construction trades the radiation adjustment and locally homogeneous exterior of 645 for a common excitation throughout a finite torus and a difference extending across two transverse circles. The constraint-preserving path connects the two excited states only. A path from the decreasing seed at fixed geometry would fail the energy constraint.

## Periods, levels and the path

For the first band the six divided rows in 645 extend evenly in λ at fixed profile. In particular R′ is odd and the anisotropy residual has no quadratic term. The variations on the zero plateau distinguish 1 and A. On the unit plateau a linear dependence of the remaining four ball averages would, after multiplication by r³ and differentiation, give a dependence of the shell functions. The successive powers X⁹, X⁷, X⁵ and X rule this out. The positive measure of every open subinterval suffices for smooth test variations. Finite-dimensional implicit inversion near (λ,δ)=(0,0) therefore gives a single smooth branch, even in λ, with a₁(r,λ,0)=a₀(r). Shrink the parameter rectangle once for all sδ with 0≤s≤1. The moment equalities also hold at λ=0 by continuity.

Write Bⱼ(t)=t²bⱼ(t), with bⱼ smooth, even and positive near zero by strict convexity of massive energy in the translation direction. The inverse of t√bⱼ(t) is odd. Thus **both** unmodified center fields reverse sign under x↦x+P/2 and integrate to zero on each period P. The torus contains four periods. The two energy increases sum to ε² exactly because the occupation is an integral of indicators of nested balls. The disjoint sets are sets of radius labels. No disjointness of filled momentum balls is needed. Zero mean of each profile against ν gives zero momentum, without requiring zero particle flux.

The modified center need not be antiperiodic on the whole circle. In the first band its change at path parameter s is

    d_s(x,r) = λ₀(x)[a₁(r,λ₀(x),sδ(x)) − a₀(r)].

It vanishes off the lobes. The second lobe cancels the first point by point after translation by P/2, at each r and s. The same holds for ∂ₛd_s. Integrate ∂ₛd_s in x starting just before the first lobe to obtain V_s(x,r). It vanishes past the second lobe, and can be nonzero in the gap. The generator is confined to the slab, with no claim of confinement to the union of the lobes. A primitive depending on r can move phase points even in the gap.

Let c_s denote the full vector center including both bands. For small ε the bound sup|∂ᵣc_s|<1 is uniform over the path. For the current level R defined by |q−c_s(x,R)|=R, set n=(q−c_s)/R and D=1+n·∂ᵣc_s. Then

    ∂ₛR = −n·∂ₛc_s / D,       ∂qR = n / D.
    G_s = −V_s(x,R),          X_G = (0,∂ₛc_s) − (∂ᵣV_s) X_R.

Here ∇ₓV_s at fixed r equals ∂ₛc_s. Since X_R R=0, the full material derivative of R vanishes, including when x moves. The generator vanishes near zero and outside a bounded momentum set by its radius support. The apparent singularity of R at zero is immaterial. This transports f₀(R) exactly. The same argument with a periodic primitive and linear center interpolation gives the seed orbit separately.

At each s the first five moment rows remain fixed and the last gives ΔU=sδλ₀². Hence the particle four-current and stress tensor agree along the path. Higher currents weighted by nonlinear functions of the occupation are outside these six conditions. The flat metric, isotropic extrinsic curvature and common dark data solve the Einstein constraints with 3M²H²=ρ_dark,0+ρ_seed+ε² and zero momentum. Spatial stress gradients affect evolution, not these constraints. The same initial lapse, multiplier and volume keep both winding and charge fixed. The smooth massive tails satisfy [516](../../research/516-compact-vlasov.md) since all changes have bounded momentum support. Removing the radiation equations and their sources leaves the gravitational and transport blocks regular on a compact rolling margin. No evolution in physical time has been specified by the auxiliary generator.

## Inhomogeneous exterior and the observer

Take Δ as the second excitation minus the first and primes in u=N₀(φ−φ₀). In covariant momenta at launch the kinetic derivative is pure streaming. For the trace weight, differentiating the inverse volume, squared physical momentum and reciprocal energy gives −3H, −2H and +Hv² respectively as logarithmic rates. Thus with Jⁱ=∫E v²vⁱ Δf d³q,

    Δρ_g′ = −H(3Δρ_g+Δtr S_g) − ∂ᵢΔT_g⁰ⁱ = 0,
    Δ(tr S_g)′ = Hδλ₀² − ∂ᵢJⁱ.

The divergence can be nonzero locally. The initial lapse, expansion, metric and their first derivatives agree everywhere between states. The common θ′ can vary in space. Differentiating Raychaudhuri once, the lapse acceleration term cancels by equality of N and N′ on the entire slice. All other differences except the stress derivative vanish. Periodicity gives ⟨Δθ″⟩=−H⟨δλ₀²⟩/(2M²).

For k=∂φ ln|K|, [231](../../research/231-uniform-winding-lifespan.md) gives a ratio of weighted integrals of θ and lapse. Equality through first derivatives gives equal k′ and hence equal N″. The metric also agrees through second order. In the second derivative of the ratio, both weights and their first two derivatives are common. Products involving spatially varying θ′ cancel before averaging. Only the launch weight multiplying Δθ″ remains, so for h=A/N₀²,

    Δ(k/N₀)″ = −2h⟨Δθ″⟩,       Δ ln|K| = D₃ u³ + O(u⁴),
    D₃ = hH⟨δλ₀²⟩/(6M²) > 0.

On an open neighborhood separated from the slab all initial local fields agree as functions. Differentiate the physical evolution there twice. Through order two the lapse and its spatial derivatives, dark sources, metric, extrinsic curvature and distribution agree. In particular the transport Hamiltonian Ne/N₀ and the extrinsic-curvature equation involve no lapse time derivative. Their order-two right sides therefore give identical third derivatives of the distribution and extrinsic curvature. The metric evolution gives the same agreement for γ. The gas trace in an orthonormal frame depends only on γ and f. This step would fail if the common gas were replaced by matching just a few exterior moments.

As a separate check the exterior lapse equation gives Δ ln N=(1−h)D₃u³/h+O(u⁴), since Δθ″ vanishes there. From ρ_d proportional to |K|N/√(N²−A), its cubic log difference is D₃−h(1−h)⁻¹(1−h)D₃/h=0. Then ρ_d p_d=−K²/b² gives Δp_d=2p_dark,0 D₃u³+O(u⁴). This cancellation does not require a Friedmann evolution in the exterior.

In coordinates (u,x) the connection difference is O(u²) on that neighborhood. For the same normal initial unit tangent, the geodesic equation gives a velocity difference O(τ³) and a position difference O(τ⁴), including the time coordinate. Smooth common lower-order scalar terms evaluated at the two positions therefore contribute at most O(τ⁴), even with spatial gradients. Each path has u=τ+O(τ²). From M²R=ρ_total−tr S_total,

    ΔR_ext(τ) = −6p_dark,0 D₃ τ³/M² + O(τ⁴)
              = −p_dark,0 h H ⟨δλ₀²⟩ τ³/M⁴ + O(τ⁴).

The sign is positive on the expanding branch for each fixed nonzero preparation at sufficiently small positive time. Positive initial separation gives a pre-contact interval for both geodesics. No uniform lower duration as ε tends to zero, fixed-source infinite-volume limit or common past follows.

## Prior art and relevance

[Helander](https://arxiv.org/abs/1706.05219) treats constrained minimum energy. [Mackenbach and Ewart](https://www.cambridge.org/core/journals/journal-of-plasma-physics/article/densityconstrained-ground-states-of-collisionless-plasmas/38B88D8093691E89D7B4161B79B7ECB1) impose a prescribed density profile in a plasma ground-state problem. [Hadžić and Rein](https://arxiv.org/abs/1205.6198) study linear dynamical accessibility about static spherical Einstein–Vlasov states. [Nesterov](https://arxiv.org/abs/2505.13548) analyzes spatial delocalization in generalized unimodular gravity. I found no corresponding finite path with all the matched moments and this curvature readout. Internally [629](../../research/629-clock-relic-support.md) already supplies the one-species effect. Record 646 alongside 645 for the stronger constrained-orbit result. P3 still needs a physical preparation and calibrated readout.

- **Empirical viability remains open.** The ideal finite torus and designed gas give no absolute observational test against flat ΛCDM.
- **Predictive superiority is unestablished.** Local Einstein–scalar–Vlasov evolution with one common prescribed coefficient gives zero pre-contact contrast by domain of dependence. GR with the identical global restriction ties the compact result. No withheld observation selects either prediction.
- **Explanatory superiority is unsupported.** Both accounts receive Einstein gravity, minimal matter coupling, mass, spectrum, organized initial data, geometry and observer. The compact law requires its normalization, winding and charge. The local scalar requires a coefficient function and initial state. Separate reconstructed functions would import the global response. Removing the radiation adjustment here derives neither the common excitation nor a clock scale or vacuum input.
