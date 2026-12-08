# What does a vacuum shift preserve at fixed four-form flux?

Independent GPT-6.2 Astra high review of D3-E at `43eb849`. The decision test is whether a constant matter vacuum shift preserves a given finite spacetime and its tensor normalization with both form fluxes held fixed. A solution-dependent choice of a new flux would change the comparison. This is a classical comparison of paired solutions.

### Exact solution map

In the local sequestering action let x=Λ/μ⁴ and y=κ²/M², with fixed reference scales μ,M and positive tensor normalization κ² measured in common matter units. The rigid-field couplings are σ(x)F and σ̂(y)F̂. Take a connected finite oriented domain with positive four-volume V, admissible form boundary data, smooth nonzero first derivatives of both functions, and the same gravitational boundary prescription. Denote the signed fluxes by Φ and Φ̂. With the paper's signs the equations give

    dΛ=dκ²=0,      κ²Gᵤᵥ=Tᵤᵥ−Λgᵤᵥ,
    V=σ′(x)Φ/μ⁴,  ∫R vol(g)=−2σ̂′(y)Φ̂/M².

The last equation integrates the bulk four-form equation over the domain. Additional boundary conditions must admit the solution. One may prescribe boundary potentials or compatible topological data while allowing Λ and κ² to vary. Fixing their numerical values as extra Dirichlet data changes the variational problem. A closed compact domain with globally exact F and zero flux would contradict V>0. [Kaloper et al., equations 7–10](https://arxiv.org/pdf/1505.01492v2) · [Boundary analysis](https://doi.org/10.1103/PhysRevD.94.025022) · [Hamiltonian and global relations](https://arxiv.org/abs/1812.11625)

Add Δ to the matter vacuum density while holding nonvacuum sources, physical units and κ² fixed. Then Tᵤᵥ changes by −Δgᵤᵥ. At the same metric the Einstein equation uniquely requires Λ_new=Λ−Δ. The new solution has the same V and Φ precisely when

    σ′(x−Δ/μ⁴)=σ′(x).

Necessity uses Φ≠0. For sufficiency, retain both original form strengths, metric, matter and κ² and change just Λ. Every local bulk equation still holds, including the hatted constraint pointwise. This preserves the potential boundary data when Λ is free there. Every shift in a neighborhood of zero thus requires and suffices for an affine σ on the swept interval. For global shift symmetry for all Λ and Δ, σ must be globally affine on their domain. Equality for one shift can hold for a nonlinear function, including a periodic first derivative. A target interval disconnected from the starting x requires the same derivative value on the target and at x, with no restriction between them.

For σ(x)=a x+c with a≠0, the matter and Λ changes cancel in the metric-dependent integrand. The remaining action change is −aΔΦ/μ⁴, constant when flux is fixed. For a locally affine function this holds for field values within the affine patch. An isolated slope-matching shift gives a solution map without full off-shell symmetry. If flux varies or quantum sectors with different Φ interfere, the flux-linear action change need not be a common phase.

### Inputs and comparison

Both integral constraints survive. The first becomes V=aΦ/μ⁴, so the flux sets the four-volume. Arbitrarily prescribing V as well as an unrelated Φ overdetermines this equation. The second constrains the integrated Ricci scalar at given κ² and hatted flux. A nonlinear σ̂ can still relate κ² to that curvature integral. The residual in the trace-averaged Einstein equation is

    Λ_res=κ²〈R〉/4=−μ⁴ κ² σ̂′(y) Φ̂/[2M² σ′(x) Φ].

This relates the residual to boundary data. It supplies no numerical value for the acceleration scale without independent flux selection. The original paper's footnote 4 motivates nonlinear functions by the flexibility needed for arbitrary form fluxes, finite Newton strength and background curvature. The subsequent vacuum-decay paper explicitly excludes the case in which *both* functions are linear. Neither observation invalidates the affine-σ map at compatible fluxes. In the nonlinear model a constant matter vacuum contribution cancels algebraically between Tᵤᵥ and its averaged trace. The residual still involves σ′ evaluated at the readjusted Λ. Exact equality of finite geometries under shifts is stronger than the paper's matter-loop radiative-stability claim. [Original motivation and residual](https://arxiv.org/pdf/1505.01492v2) · [Kaloper, Padilla and Stefanyszyn, section II](https://doi.org/10.1103/PhysRevD.94.025022)

**Baseline challenge.** Single-form covariant unimodular gravity with a linear Λ coupling at fixed flux already preserves the same metric under this shift. At fixed total four-volume a uniform addition to the matter action is a fixed number. The second sequestering flux supplies a further global curvature relation. No superiority over this fixed-volume baseline follows from the constant-shift test alone. Ordinary GR with Λ fixed as an external parameter would require a change in that parameter. [Covariant unimodular comparison](https://arxiv.org/pdf/1409.3573v2)

**Verdict.** The exact finite-domain criterion is a supporting conditional corollary. A shared solution gives tied classical observables. No new data or fitted parameter enters, and no origin for material clocks follows. An inhomogeneous phase transition, an independent selection law for the boundary fluxes, or an infinite-volume limiting prescription would change the question.
