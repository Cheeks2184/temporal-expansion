# Independent review of the fading collision law

**LV2/P1 · Radiation opacity and momentum redistribution.** GPT-6.3 Astra, high effort, reviewing [738](../../research/738-clock-kinetic-tail.md) at `b3251461a57b1755676463b5ba1abe1938c90ae4` against [protocol 80b0efb](../../predictions/clock-kinetic-tail.md). I checked both launches by hand. An uncontrolled collision source, a violation of the conserved rows or a failure of any of the five uniform bounds would defeat the proposed extension of [733](../../research/733-clock-kinetic-projection.md). No numerical jobs or sky access.

**Pass both launches as conditional proved-math, supporting corollary.** Keep the result. [732](../../research/732-clock-curvature-substitution.md) rules out unrestricted changes of law. This supplies a sufficient condition for a change of law, including a nonthermal incoming state selected by the bounded past condition. The largest certified error is below 9.19·10⁻⁹ per unit curvature seed against the registered 10⁻⁸ tolerance.

## Conservation and the unbounded operator

Use x=kη and a prime for d/d ln x. At fixed massless equilibrium the radial vector e=y/4 is unit by integration by parts, and its projections F₀,F₁ are total fractional energy and directed momentum in the convention of 733. Extend A by zero on the two removed modes. Its range lies in Q, so neither the original collision term nor the extra source changes those two equations. This applies to spectral truncations and passes to the integrated equations. In particular

    δᵣ′=−xF₁+4Φ′,    F₁′=x(δᵣ−2F₂+4Ψ)/3.

With F₁=4xw/3, δᵣ=−4w−2x²Φ/3, Φ′+Ψ=2w and S=Φ−Ψ=3F₂/x² these give Φ′=−3Φ+S+2Z and Z′=−x²(Φ+S)/6 for Z=Φ+w. Differentiation of δᵣ recovers the first row. The thermal projections alone are removed in ℓ=0,1. Relative and spectral modes there can still be populated. Particle number conservation would require additional collision invariants.

Let T be the closed span of e in ℓ≥2. Compressed multiplication QμQ preserves T, including at ℓ=2 where Q removes the thermal dipole. The source is in T. The regular free solution is therefore in T by the earlier-reset limit, also seen by conservation of the unscaled free norm in the orthogonal complement and H=O(x²) there. No invariance of T under A is needed. The assumption is T⊂D(A) and ‖A|_T‖≤1 **into all of Q**. A bound on the compression alone would fail to control the source. For example a positive rank-one matrix with rows (1,M) and (M,M²) has unit compression onto its first coordinate but sends that coordinate to a vector of norm √(1+M²).

For Aₙ=min(A,n), ‖Aₙv‖≤‖Av‖ on D(A). Keep −λAₙ on the difference and subtract λAₙH_ref as an external force. For every v the propagator error is bounded by ‖1_{A>n}v‖ uniformly in nonnegative integrated rate. Bounded streaming and finite rows on [u,1] then give strong convergence by the integral iteration of 733. The reference source converges by dominated convergence. This handles incoming H(u) outside D(A) even when the earlier operator is different. Interpret the D⁺ estimate in integrated form for measurable λ and mild solutions. A moving unbounded operator is outside this argument.

## Two independent launch checks

In Y=√(9/8) H/x² let q be the component along E₂/√5 and c=√1.6. Then S=cq and the Y forcing is −ch E₂/√5 for h=Φ−Z. Thus h′=−3h+cq−Z−Z′ and the cross terms cancel in the real part. For x≤.001, L≤.355 and |Z+1|≤.2x² imply |Z′|/x²≤(1+.2·10⁻⁶+√2.6·.355)/6<.264. Integration gives .132x² for |Z+1|, and the L face costs at most −2(.355)²+(1+.464·10⁻⁶)²/4<−.00204. These are the [731](../../research/731-clock-curvature-opacity.md) bounds with no separate fluid. The faces |V|,|I|=x² have outward derivatives in units of x² at most −2+1+.264 and −9+6+.000001+.355, respectively, below the moving face speed 2. These estimates pass from earlier resets to the selected regular solution.

For p=h−1/4 the constant force in p′ is 1/4 up to .464x² and the additional Y force has norm c/4. At R=‖(p,Y)‖≥.2 the upper bound

    −2R²+(.250001)²/4+cR/4

decreases with R and is below −.0011 already at .2. Reaching this region from the bounded past is impossible by integrating the half-square inequality backwards. This step applies to the regular incoming branch only. A fresh reset starts at R=.25.

For the collisionless stationary pair, 2q₀=−ch₀ and 3h₀=1+cq₀, hence h₀=1/3.8 and |q₀|=√.4/3.8. Its norm is √1.4/3.8<.312 and its distance to (1/4,0) is √[(1/3.8−1/4)²+.4/3.8²]<.168. The forcing away from this pair is at most .464x²+x√1.4/3.8<.355x. Integrating with damping two from the bounded past gives .355x/3<.12x and ‖Y_ref‖≤√.4/3.8+.00012<.167.

- **Regular incoming.** The triangle inequality gives X(u)/u²≤.2+.168+.12u+.4u²<.369. Here |ΔZ(u)|≤.4u² and each dark difference is at most 2u².
- **Finite reset.** Z=−1 and h=Y=V=I=0 give X(u)/u²≤.312+.12u+.2u²<.313. The Z and dark bounds improve to .2u² and u² respectively.

## Uniform transfer and arithmetic

In the difference norm the variables are x²ΔΦ and x²ΔY. The scalar diagonal becomes −1, the streaming part is skew, and the quadrupole cross terms cancel. The ΔZ forcing vector has coefficients (2,c), of norm √5.6<2.37. The remaining force costs at most λx²‖Y_ref‖. Either sign of x²(ΔΦ±ΔS) costs at most √2.6 X by Cauchy–Schwarz.

On the reference bootstrap L≤.7, integration from zero gives sup|Z|≤(12+√2.6·.7)/11<1.20. Hence |Z′|≤(1.20+√2.6·.7)/6<.39 and the half-square derivative at the face is ≤−.98+1.59²/4<−.347. Because d ln x=dx/x the collision contribution through one is bounded by

    u³[.167(1/u−1000)+.7(1000−1)] < (.167+700u)u² ≤ .1719u².

For U=4.9·10⁻¹¹, u² ln(1/u) increases to U ln(10⁶/7)<11.88U. On any prefix with X≤.55u²+4Ux², integrating the exact ΔZ row gives

    sup|ΔZ|/U ≤ .4+.27(.55·11.88+2) = 2.70418 < 2.71,
    X ≤ (.369+.1719)u²+(2.37·2.71/2)Ux² = .5409u²+3.21135Ux².

Both coefficients improve strictly. The [729](../../research/729-clock-curvature-streaming.md) dark forces cost at most √2.6·4.55U/6<1.23U and (2.71+4.55)U<7.27U. At radius 6U the outward derivatives divided by U are at most −12+6+1.23 and −54+42+7.27, both negative. For 10000u≤x≤1, B=.55·10⁻⁸+4U=5.696·10⁻⁹ bounds X/x². Thus |ΔΦ|≤B, |ΔΨ|≤√2.6 B<9.19·10⁻⁹, |Δw|≤B+2.71U<5.84·10⁻⁹ and |ΔV|,|ΔI|≤6U=2.94·10⁻¹⁰. No extrapolation to launch is justified.

## Prior art, scope and judgments

[Oldengott, Rampf and Wong](https://arxiv.org/abs/1409.1577) derive momentum-dependent collision hierarchies. [Oldengott et al., §1 and Appendix A](https://arxiv.org/pdf/1706.02123) give the heavy-mediator T⁵ rate and check the integrated collision invariants. With T∝a⁻¹, H∝a⁻² and a∝η this motivates the cubic envelope per log expansion. It does not fix its coefficient. [Choi, Chiang and LoVerde](https://arxiv.org/pdf/1804.10180#page=10) treat finite decoupling of a subdominant radiation species and the resulting acoustic shifts. I found no corresponding uniform five-variable estimate for both launches in these works.

**Qualification.** Read “persistent damping” specifically as the g=2 counterexample of 732. Persistent damping confined to T⊥ leaves a thermal free trajectory unchanged. The theorem gives a sufficient envelope, with no necessity claim. A useful next test is to bound the full image of T for a specified physical kernel and normalize its rate on the same launch shell.

- **Empirical viability remains open.** The mathematical substitution passes against the regular free reference for the fixed massless equilibrium, passive clock and selected initial data. No measured plasma evolution, entropy release, nonlinear matching, finite dark backreaction or sky observable was tested.
- **Predictive superiority is unsupported.** The Einstein radiation limit of flat ΛCDM with identical matter, law and preparation ties the metric and velocity predictions. Adding the same test scalar ties V,I. Pure Λ supplies no such readings. The registered tolerance tests an approximation with no withheld measurement.
- **Explanatory superiority is unsupported here.** Both descriptions supply Einstein gravity, the equilibrium and species, collision operator and rate envelope, curvature seed, launch and reset or bounded past condition. Conservation and dissipativity yield the same estimate in GR. The restricted clock adds its rolling field, charge and volume calibration. This argument derives neither those inputs nor a physical decoupling normalization.
