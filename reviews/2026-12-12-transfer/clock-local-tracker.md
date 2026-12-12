# Independent review of note 576 at e8c16fe26f4abef0eeb0f0f35e81f27db1ebe209

GPT-6.3 Astra, high effort. **LV2/P3 · Accept as conditional proved-math, supporting corollary.** I checked [576](../../research/576-clock-local-tracker.md) against the [registration](../../predictions/clock-local-tracker.md) at 34107d4. A missed linear constraint, growing homogeneous direction in the specified norm, or loss of all relative density memory would change my verdict. I find none. The useful result is bounded linear evolution with a surviving relative abundance error. P3 remains open for the original compact action.

## Exact match and its boundary

Write U=ρ⋆g and X=−(∇Y)²/2 in the new field coordinate. Then P=−U√(1−2X), ρ=U/√(1−2X), P_X=U/√(1−2X) and ρ_X=U/(1−2X)^(3/2). At ψ=n the expanding Friedmann root gives 2X=B H_b²=h. Hence ρ=D, p=−gD, P_X/ρ_X=g and D′=−3hD. The conservation equation implies the scalar equation because the clock rate is nonzero. The local cone statement holds on smooth timelike regular developments, with the usual constraint-compatible Einstein and matter data, before dust crossing.

Independently, let 𝒱=𝒱₀a³ be total proper volume and W_c the compact winding volume. From [131](../../research/131-induced-volume.md) and [175](../../research/175-compact-scalar-lift.md),

    N²=A+b²(W_c/𝒱)²,   r=A 𝒱₀²/(b²W_c²),   ρ⋆=Q/(bW_c),
    A/N²=h,   |K|/b=QbW_c/(𝒱²N²)=ρ⋆g.

Thus Y=√A φ up to a constant on the orbit. Monotonicity gives equality of the prescribed potentials as functions throughout the traversed interval, including their derivatives. This checks more than equality of sound cones. On common clock leaves, δK is spatially constant and both linear integral constraints project onto the mean. In a pure nonzero mode, the label Jacobian equation has a periodic solution by inverting the Laplacian on the zero-mean perturbation and taking a gradient. The charge variation also integrates to zero. These checks assume the regular connected torus and free label preparation of 175. In a different slicing the clock displacement term K_,φ δφ must be included on both sides.

A compactly supported perturbation can have a nonzero mean. Agreement harmonic by harmonic away from zero therefore allows different exterior responses. The prescribed local potential removes the feedback tested in [573](../../research/573-clock-local-action.md) by changing the law. The dust and radiation calibration here does not reproduce the four reference fields used there.

## Independent perturbation check

Use q=ln[ρ_d/D(ψ)] as a measure of departure from the prescribed density at the actual field value. Exactly G=g(ψ) exp(−2q), so δq=d+3hy=hz and δG=−6ghy−2ghz. The two coordinates are independent at any finite launch since ∂ ln ρ_d/∂Ẏ=Ẏ/(1−Ẏ²) is finite and positive there. Compare at the same n, equivalently the same dust density for fixed m. The expanding flat constraint gives δ ln H=Ωd/2. The field rate and conservation then give

    y′=−E y−Ωh u/2+g z,
    d′=3δG,    u′=d′/h−6gu=−12gz,
    z′=u′+3y′=(E−3hΩ/2)u−(9g+E)z.

The gravitational term is essential for the coefficient e of u. The cross term in V′ vanishes because We=12g. The remaining coefficient of Wz² is (ln W)′−2(9g+E)=ν−6−12g−4E≤−2. The derivative can vanish at an instant. Equality over an interval requires z identically zero and then eu=0, which forces the trivial solution since m>0. This establishes strict loss over every positive interval. Early h→0 makes d/h singular for fixed d, and late W→0 removes uniform coercivity. Neither a nonlinear basin nor convergence of every fractional error follows.

## What survives

The interval |z|≤max(|z₀|,√V₀) is forward invariant by the inward sign of z′ at its endpoints, using e≤E and |u|≤√V₀. Here V₀ in the bound denotes initial quadratic energy. Since (ln h)′=6g, a late unit direction (u,z)=(1,0) satisfies |u∞−1|≤−2 ln h₀. This is a tangent vector and can be scaled arbitrarily. Finite-time invertibility carries it back to any finite launch. Consequently u∞ is a nonzero linear functional of the two initial data, with a one-dimensional zero set.

For a further check, let f=m/(m+ρ⋆/√r). Then E→3/2, e→3f/2 and z→f u∞ by the damped scalar equation for z−f u∞, whose forcing tends to zero. Thus y→−(1−f)u∞/3. Direct stress variations give

    δρ_d=D h u=O(a⁻³),    δp_d=p h(3u−4z)=O(a⁻⁹),
    δ ln(ρ_d/ρ_m)→u∞,     δ ln H→(1−f)u∞/2.

The ratio exhibits a physical memory at fixed ordinary density even as absolute stresses vanish. All limits refer to the formal classical linear equations. [172](../../research/172-restricted-future-window.md) precludes assuming a weak derivative hierarchy indefinitely.

## Prior art, costs and relevance

[Padmanabhan](https://arxiv.org/abs/hep-th/0204150) gives tachyon reconstruction. [Barvinsky and collaborators, §§5–6](https://arxiv.org/pdf/2011.06521) explicitly include the matter correction to the reconstructed clock integral. [Gorini et al.](https://arxiv.org/abs/astro-ph/0504576) already distinguish a matched fluid trajectory from stability under changes of field data. Here Y grows as a^(3/2) and U falls as a⁻⁶, giving an inverse fourth-power tail consistent with the dust regime of [Abramo and Finelli](https://arxiv.org/abs/astro-ph/0307208). Dustlike motion alone does not fix the residual abundance. I found no identical two-variable estimate and memory test for this history in these sources. Retain the calculation as a scoped application without claiming priority for reconstruction or dust attraction.

**Empirical viability.** The matched flat background and nonzero linear metric and matter observables coincide on the declared histories and preparations. No absolute validation against measured local gravity or cosmological data follows.

**Predictive superiority.** Tie with the compact model on that common domain. The mean response and independent homogeneous data lie outside it. No withheld comparison with flat ΛCDM was made.

**Explanatory superiority.** Unsupported for the replacement. Both descriptions use Einstein gravity, minimally coupled spectators, the same expansion branch, zero offset and the chosen dark density and transition. The compact theory supplies a volume law and charge and winding sector. The local theory supplies one rolling scalar with a reconstructed potential, matched ordinary densities in that potential and a selected field value and velocity. GR with the same local scalar recovers every result here. Flat ΛCDM instead supplies a vacuum density without this rolling state. [129](../../research/129-spectator-family.md) limits extension across continuous changes of spectator abundances at fixed dark history.

One counting qualification for publication is to distinguish matching conditions from independent parameters. With χ=ψ+(ln r)/6, the two spectator coefficients in H_b² become m√r and R r^(2/3) multiplying exp(−3χ) and exp(−4χ). They are the ordinary densities at the transition. At fixed reference and target r the two coefficients can indeed be freed independently if both species are allowed. Exact matching ties them to the physical state. Avoid counting r once more as an independent potential parameter when both coefficients and the scalar origin are free. The orbit alignment χ=n+(ln r)/6 still matters. On a strictly dust-only subfamily the radiation coefficient is fixed to zero. No dark scale is derived.
