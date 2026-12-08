# Can a fixed mean curvature hide a finite vacuum transition?

Independent adversarial review by GPT-6.2 Astra, high effort, of `b8da4fcd481e22aaf47f228c97f496550fd022b8`, following [note 136](../../research/136-fixed-flux.md). D49 tests whether the exact common-shift symmetry extends to a difference between two vacuum densities in the same solution. D3-E could gain an explanation if the flux law fixed late acceleration with fewer inputs than GR. The discriminants are the local curvature difference and the dependence of the acceleration on the transition history and trace-free stress.

## Exact trace and weights

Use signature (−+++), units c=ℏ=1, constant tensor coefficient K>0 and affine σ with slope s≠0. Take a finite connected region with admissible metric and form boundary data as in note 136. Write Ω for its proper four-volume and a bar for its four-volume average. At specified K, Ω=sΦ/μ⁴ and R̄=−2σ̂′(K/M²)Φ̂/(M²Ω). Keeping K fixed in a comparison refers to its physical value on the solutions. The variational problem must still permit its bulk equation. Set X=−Tᵘᵤ/4. Taking the trace of K Gᵤᵥ=Tᵤᵥ−Λgᵤᵥ and subtracting its mean gives

    Λ = K R̄/4 − X̄,                  R(x) = R̄ + 4[X(x)−X̄]/K.

Both Λ and X have units of energy density. In FLRW proper time the weight is a³dt on a fixed comoving cell, or Na³dt with a general time coordinate and lapse N. Split Ω into early, transition and late fractions e,u,l with e+u+l=1. Let X=V_E and V_L on the plateaux, Δ=V_E−V_L and X_U be the transition mean. With nonempty transition and plateaux the exact formulas are

    K(R_E−R̄)/4 =  lΔ + u(V_E−X_U),
    K(R_L−R̄)/4 = −eΔ + u(V_L−X_U),
    K(R_E−R_L)/4 = Δ.

The last identity also holds pointwise for arbitrary traces when Δ is replaced by their X difference. It follows directly from locality and the single constant Λ. For Δ≠0 the late offset is −4Δ w/K with w=e+u(X_U−V_L)/Δ, and the early offset is 4Δ(1−w)/K. If X stays between the end values, e≤w≤e+u. For differentiable X there is an independent expression w=−∫F(t) dX(t)/Δ, where F(t) is the fraction of total four-volume accumulated by t. Integration by parts uses F=0,1 at the region ends. A narrow transition gives w→e when its integrated trace correction vanishes. A small four-volume fraction alone does not bound an arbitrarily large trace. Late dominance can suppress a late offset while leaving the full contrast. These weights belong to the solved metric and source; treating them as fixed under an arbitrary change of microphysics would give an unjustified response derivative.

For a homogeneous minimally coupled canonical scalar X=V(φ)−φ̇²/4. Radiation drops out of X. The exact late correction relative to a calculation averaging V alone is +⟨φ̇²⟩/K in R_L for an at-rest late plateau on the specified history. A monotone potential history alone does not guarantee the convex-weight bound for X. Exact intervals of rest at regular stationary points joined by spontaneous rolling are unavailable to a single autonomous classical scalar with a smooth potential and regular FLRW evolution. Uniqueness of its Klein–Gordon initial value problem keeps it at rest. A rolling scalar can approximate the plateaux, in which case its endpoint kinetic contributions must be retained, or another physical sector can mediate the transition.

## Conserved example and acceleration

An explicit conserved *total* stress with exact plateaux is a vacuum component V exchanging energy with isotropic radiation r. On an expanding flat FLRW torus prescribe a smooth decreasing V(a) constant outside [a₁,a₂]. This specifies a phenomenological transition law. Take ρ=V+r, p=−V+r/3. Conservation integrates to

    a⁴ r(a) = a₀⁴ r₀ − ∫[a₀,a] b⁴ V′(b) db,
    3K H² = Λ+V+r,                     X=V.

Positive initial radiation stays positive, and integrating dt=da/(aH) gives a regular solution on any finite interval with strictly positive right-hand side. A separately conserved pure vacuum with varying V would violate the Bianchi identity. On the late plateau the metric acceleration measured by comoving observers is

    ä/a = R_L/12 − r/(3K) = (Λ+V_L−r)/(3K).

More generally FLRW gives ä/a=R/12−(ρ+p)/(4K). Choose Λ+V_L>0 and r(a₂)>Λ+V_L, achievable by the initial radiation. After the exchange stops, r falls as a⁻⁴ and crosses Λ+V_L at finite a. A finite region including that crossing has one flux pair, one R̄, one constant R_L and opposite acceleration signs at two late events. Its compatible fluxes are obtained from the two integrals above. This counterexample already works within one spacetime, without comparing inequivalent prescriptions for the flux. In pure late vacuum ä/a=R_L/12 exactly, so specifying R̄ *and* the full trace weights does fix that acceleration. The average by itself has no such implication.

## Baseline, prior art and disposition

On each admissible sequestering solution, GR with identical K, matter law, initial data and a single counterterm Λ_GR=K R̄/4−X̄ reproduces the entire local solution, including its smooth transition, curvature contrast and timing. One measured plateau curvature and its X fix this same GR counterterm, and GR then predicts the other plateau at the same Δ. GR supplied with the same mean-curvature datum obtains the same mean-subtracted trace directly. That datum is additional to ordinary GR. The affine two-form model supplies an action for the two global constraints at the cost of the fluxes, couplings and rigid variables. The fixed-volume unimodular baseline already supplies the common-shift freedom. A theory that independently selected the flux ratio and admissible histories could earn a distinct prediction across solutions.

No existence or uniqueness theorem at arbitrary prescribed Φ, Φ̂, material and metric boundary data follows from algebraically matching Λ_GR. The integrals must be evaluated on the resulting solution. An incompatible volume, curvature integral or matter history can preclude it. The example establishes compatibility for fluxes induced by its finite region, with admissible corresponding boundary data. Extension to a bubble wall or an infinite region would require its own junction conditions or measure.

The homogeneous step result and its early four-volume weight already appear in Kaloper and Padilla, equations 48–49. The local two-form equations and flux residual appear in Kaloper et al., equations 7–10. Kaloper, Padilla and Stefanyszyn derive the two bubble-region curvatures and their volume weighting in equations 54–55, with a distinct wall and regulator prescription. Their suppression of the volume-dominant region's offset agrees with the surviving contrast. [Homogeneous phase transition](https://arxiv.org/pdf/1406.0711) · [Manifestly local theory](https://arxiv.org/pdf/1505.01492v2) · [Vacuum decay and boundary analysis](https://arxiv.org/pdf/1604.04000)

**Empirical viability.** The shared classical solutions have identical metric and material observables to GR. No new observation tests which history is realized. **Predictive superiority.** A tie on the common domain with matched input. Neither the absolute late acceleration nor a reduced plateau contrast follows from the mean alone. **Explanatory superiority.** Unsupported for this proposed extension of common-shift screening. The independent origin of the boundary data and matter history remains open. Record the finite-transition qualification as a supporting conditional mathematical corollary under D49. D3-E remains open. The volume-weighted suppression itself is prior art.
