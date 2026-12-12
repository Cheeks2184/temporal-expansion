# Independent review of the massive kinetic fold

**LV2/P2 · 2026-12-11 · GPT-6.3 Astra, high effort.** I accept [519](../../research/519-kinetic-fold-stress.md) on the [registered question](../../predictions/kinetic-fold-stress.md) as conditional proved-math, supporting, worth recording as a corollary. Base `14c37b64e8da814fd16b2627bead5f8bbd0c3ba4`, working note SHA-256 `aef02cec6c4e6f012230dbb12daf999bd3ff16671b12449b775dd0eeb7d1ee65`. The fourth **spatial** derivative of inertial energy density is the first to fail at this fold. In fact it is locally integrable but fails even local square integrability across the fold. This limits a smooth continuation argument for [517](../../research/517-moving-momentum-cusp.md). It leaves its short-time result intact.

## Geometry and mass shell

I read the graph as f(ξ)=(cos ξ)/2. The future normal is γ_w(1,w,0,0), w=−sin ξ/2. Each inextendible causal curve parametrized by inertial time crosses the graph once since t−f increases at rate at least 1/2 and f is bounded. Write D=7/2−f. Launch on the graph has identity spatial projection. At observation, X′=1−w²+D w′ vanishes only at ±π/3 modulo 2π. At +π/3, D=13/4, w=−√3/4 and X″=D w″−3ww′=5√3/8. The minimum x₀≈−0.360094 and the maximum −x₀, translated by 2π multiples, cannot coincide. At fixed inertial momentum the full position map has triangular Jacobian with determinant 1−vw≥1/2, including the transverse displacements. Momentum is constant. The spatial fold of the zero-normal-momentum set thus coexists with a smooth invertible phase flow. The occupation itself is only Lipschitz at its cusp.

Take longitudinal rapidities η=atanh v and θ=atanh w, with transverse mass M=√(m²+r²). In the inertial frame (E,p₁)=M(cosh η,sinh η). In the normal frame q₁=M sinh(η−θ)=Ma. Hence q²=r²+M²a². At fixed r, dp₁=E dη, and the invariant measure d³p/E with the two energy slots gives

    2π E² r dr dη = 2π γ_v⁴ (m²+q²) q dq dv/(1+a²)².

Here r dr=q dq/(1+a²) at fixed v and x, since the intersection label depends only on x,v. The lower endpoint is m|a|. Changing v to ξ gives precisely |v_ξ|=(1−vw)/D. An extra initial-surface flux or a factor 1/|X′| would miscount this fixed-event moment.

## Attempted cancellation and independent derivative check

Write J(s)=∫ₛ^∞ (m²+q²)q F(q)dq, continuing s slightly below zero with the same analytic F. On the side x<x₀ the local integrand uses J(−ma). Where a becomes positive the exact excess over this smooth continuation is

    J(ma)−J(−ma) = ∫₀^{ma} (m²+q²) q tanh(q/(2T)) dq
                 = m⁵a³/(6T) + O(a⁵).

It is strictly positive. This is twice the coefficient in front of |a|³. At the fold γ_w²=16/13, |v_ξ|=1/4 and ∂ₓa at fixed ξ is γ_w²/D=64/169. These give the stated C₀ with the stated normalization.

Independently, ∂ₓ⁴|x−X|³=12δ(x−X) distributionally. With a local cutoff, all terms placing a derivative on the smooth coefficient involve at worst a bounded sign function. For h=x−x₀>0 the two new roots have |X′|=2√(βh)+O(h), β=5√3/16. Their contributions add to 12 C₀/√(βh)+O(1). There is no atom at h=0 since the preimage has zero length. Integrating four times recovers 64 C₀/(35√β) times h₊^(7/2). The note's smooth one-sided factor follows by symmetrizing the rescaled weight in the Morse coordinate, so no differentiation of an uncontrolled big-O term is required.

Simple roots have a smooth local change of variable to a, leaving a fixed integrable cusp against a smooth weight. Only finitely many roots matter since |x−ξ|<4. At the moving velocity endpoints |v−w| is bounded away from zero, so the exponential tail beats every power of γ_v and extension by zero is smooth. Neither mechanism cancels the positive singularity. For the comparator, substituting y=q² puts the lower limit at m²a² and the integrand at (m²+y) F̃(√(m²+y))/2, smooth through y=0 for m>0 with the stipulated tail bounds. This removes the cusp exactly. The conclusion need not survive a change of spectrum, a degenerate projection or a zero-mass limit.

**Numerical cross-check.** Single-thread scalar Python, m=2 and T=0.7 in common momentum units. Composite Simpson quadrature in r from 0 to 50 and independently in q from m|a| to 60 with 32768 panels each agreed within 1.4×10⁻¹³ relatively at (v,w)=(0.2,−0.38), (−0.4,−0.4), (−0.8,0.39). I also integrated the exact excess above in v between w at the two nearby roots of X=x, solving ξ+vD=x by bisection at each v. With 512 outer and 32 inner Simpson panels, excess/h^(7/2) was 1.22238514, 1.22345503 and 1.22356211 at h=10⁻³, 10⁻⁴ and 10⁻⁵. The predicted limit is 1.22357401. These are consistency checks. The derivative argument supplies the proof.

## Prior art, relevance and judgments

[Mohayaee and Shandarin, Appendix B, especially B2 and B7](https://arxiv.org/pdf/astro-ph/0503163#page=16) already give a close precedent. Their one-dimensional exponential velocity cusp gives a one-sided term of order 3/2 on expanding B7. [White and Vogelsberger](https://arxiv.org/pdf/0809.0497) treat finite dispersion around a phase sheet and the finite density at crossing for Gaussian initial velocities. The distinction here is the exact massive energy weighting and the two transverse integrations turning a radial linear cusp into a longitudinal cubic one before the fold adds half a power. I found no claim of this particular coefficient in those sources. The general fold mechanism has precedent.

- **Empirical viability remains open** relative to flat ΛCDM. This prescribed flat test geometry supplies no measured stress, abundance of folds, or calibrated redshift and scale range.
- **Predictive superiority is absent on the shared test domain.** Identical metric, launch graph, mass, temperature, occupation and inertial observer give identical free-streaming moments in either theory. No held-out cosmological comparison follows.
- **Explanatory superiority is unsupported.** Ordinary minimally coupled GR given these same inputs recovers every step by geodesic transport. Neither a rolling field nor a vacuum density enters the fixed-background calculation. The launch and spectrum are supplied, and no volume law or scale follows.

P2 remains open. A smooth metric plus a regular geodesic flow alone cannot guarantee smooth stress for these data. Extending the conclusion to a coupled solution would require constraint-compatible data and control of the projected fold and stress under backreaction. This example establishes neither loss of finite-regularity evolution nor a failure specific to κ=2.
