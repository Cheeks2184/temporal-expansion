# Can any static radial warp supply the rolling stress throughout an accelerating history?

**LV1/D47 and LV2/D42.** The [test registered at 7356880](../ROADMAP.md) grants a neutral probe a freely chosen twice-differentiable warp. This is more freedom than an independently derived throat. It tests a necessary bulk consistency condition even for a reconstruction of a single history. The [specific probes and equal-input scalar comparison](319-geometric-tachyon-stress.md) motivated the question.

Take the five-dimensional metric ds₅² = exp(2A(y))[−dt²+a(t)²d𝐱²]+dy² on a product of time and radial intervals. The probe fills the three spatial directions. The four-dimensional matter clock reads t; it is minimally coupled to the metric inside the square brackets. In units c=ℏ=1, y and t are lengths, A and a are dimensionless and the constant proper tension σ>0 has energy dimension four. The induced-volume action gives p=−T√(1−v²), ρ=T/√(1−v²), where T=σ exp(4A) and v=exp(−A)dy/dt. No charge coupling, independent potential, time-dependent warp, internal cycle or probe junction is included. Bulk Einstein equations with any matter satisfying the null energy condition require Ric(k,k)≥0. A bulk cosmological constant drops out of this contraction. The four-dimensional expansion is taken as a required history, with zero independent four-dimensional vacuum. [Probe motivation](https://arxiv.org/abs/hep-th/0310221v3) · [Local constraints on static extra dimensions](https://arxiv.org/abs/1905.05864v2)

## The warp inferred from stress

Write x=ra⁶ with r>0, u=x/(1+x). The restricted density and pressure enforce v²=u and T=ρ⋆/(1+x). Choose y increasing along the probe; reversing the orientation gives the same second derivative. On any open rolling interval H>0 these relations fix

    dA/d ln a = −3u/2,          dy/d ln a = exp(A)√u/H,
    A_y = −(3/2) exp(−A) H √u.

Define s=d ln H/d ln a. Differentiating once more and using d ln √u/d ln a=3(1−u) gives the radial curvature in four-dimensional frequency units,

    F(y(a)) ≡ −exp(2A) A_yy = (3/2)H² [s+3−3u/2].

The arbitrary radial origin and tension normalization drop out. The homogeneous probe conservation equation holds on the fitted orbit because its prescribed ρ and p satisfy the continuity equation and v is nonzero. This reconstruction supplies neither a bulk solution nor a derivation of the input history.

## A constraint at two different epochs

For k=exp(−A)∂ₜ+∂ᵧ the warped Ricci tensor gives Ric(k,k)=−3[exp(−2A) ä/a + A_yy]. The terms quadratic in A_y cancel. Thus F(y) must be at least ä(t)/a(t) for **each pair** (t,y) in the product domain. In particular, if the probe visits y₁ at a later epoch, that same bulk point already exists on an earlier accelerating slice. Evaluating the inequality only on the moving probe omits this requirement.

For flat GR expansion sourced by the restricted positive density and separately conserved dust, H² tends to zero, s tends to −3/2 and u tends to one at large a. Consequently F(y(a)) tends to zero. If ä/a is positive at any included epoch, a sufficiently late but finite visited radial point violates null convergence on that accelerating slice. The result requires overlap of the specified time and radial domains. No integration over the fifth dimension, compactness assumption, singular endpoint or perturbation calculation enters.

A finite witness uses the rounded example of [note 172](172-restricted-future-window.md). With a₀=1, Ωₘ=0.31, y₀=0.85 and H²/H₀²=d+e, set d=0.31/a³ and e=0.69/√(0.85+0.15a⁶). Then u=0.15a⁶/(0.85+0.15a⁶) and s=−3(d+ue)/[2(d+e)]. At a=1, ä/(aH₀²)=0.379750. At the interior radius visited at a=2, F/H₀²=0.085220. The latter falls short by 0.294530. Either point can be taken in an open patch; extension into the far future is unnecessary for this example. The numbers use existing illustrative inputs and have no observational uncertainty assigned.

**Comparison and reopening.** The conditional obstruction concerns a factorized five-dimensional metric, ordinary four-dimensional matter clock and neutral positive-tension probe reproducing both density and pressure. It leaves a short-lived patch, moving boundaries removing the tested event, different matter clocks, extra warped dimensions or a genuinely dynamical bulk as separate models. A proposed evasion must supply its sources and boundary data, the same rolling stress, and a regular bulk solution over its claimed domain. Both accounts receive the same geometry, tension, trajectory orientation, matter couplings, density, transition and dust data. Conventional Einstein gravity gives the identical geometric obstruction. The four-dimensional restricted action alone imposes no such bulk ansatz. Empirical viability has no new measurement here. Predictive comparison with the same probe ties, and deriving either cosmological scale or the absence of the independent vacuum term from this static warp remains unsupported.

The [independent check](../reviews/2026-12-09-transfer/warped-probe-null-convergence.md) shows explicitly why the second radius matters. For the stated dust history F/H₀²=(9/4)(1−u)(d+2e), and on the probe the difference (F−ä/a)/H₀²=[(11−9u)d+(14−12u)e]/4 is positive. Every rolling event has a sufficiently short product neighborhood that passes this radial test. The violated condition uses a regular off-probe event. Equation (20) of the cited null-convergence paper already gives the general curvature identity.
