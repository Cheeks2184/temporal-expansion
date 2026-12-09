# Independent review of the bimetric rolling-history obstruction

**Revision and decision.** GPT-6.2 Astra, high effort, examined note 257 at `8f71ea74bb76e04cfa714631ffef3d6936224e62`. For LV1/D47–D49 a single regular exact realization with ordinary dust or radiation would defeat the proposed obstruction. I accept the obstruction as conditional proved-math, a supporting corollary of the published cosmological constraints. It closes the interaction-only origin on the stated domain. No numerical fit or formal proof assistant entered this assessment.

## Independent derivation and literature priority

Keep both time lapses `N,L` until after variation. With `y=b/a`, each elementary symmetric polynomial of the eigenvalues `L/N,y,y,y` contributes a term independent of `L/N` and a term linear in it. Per unit comoving volume, the interaction part of the action is proportional to `-M_g^2 a^3[NU(y)+LV(y)]`, with

    U = B₀ + 3B₁y + 3B₂y² + B₃y³
    V = B₁ + 3B₂y + 3B₃y² + B₄y³.

Variation against the two Einstein kinetic terms gives `3H_g²=D_g+U` and `3H_f²=V/(α²y³)`, with Hubble rates measured in the respective proper times. The factor `y^{-3}` is the ratio of the two spatial volume elements. In g proper time, conservation of the interaction stress gives `(U′/3)(ḃ−Xȧ)=0`. An algebraic root makes U constant. On the other branch `X=ḃ/ȧ`, hence `H_f=H_g/y` and `3H_g²=V/(α²y)=F`. These signs, the Planck-mass ratio and the reversed coefficients agree with von Strauss et al., Eqs. (2.12)–(2.16), (3.2)–(3.4) and Appendix B.2. The action, branch split, effective vacuum on the algebraic branch and elimination to a quartic have established priority. Mörtsell subsequently analyzed the admissible cosmological branches. I found no statement of the specific inverse-square-root history obstruction in those works. [Hassan and Rosen, action](https://arxiv.org/abs/1109.3515v2) · [von Strauss et al., field equations](https://arxiv.org/pdf/1111.1655v2) · [Mörtsell, cosmological histories](https://arxiv.org/abs/1701.00710v2)

## Direct polynomial test

Allow the target Friedmann equation to use an independent, finite ordinary calibration. Write Δ(a) = D_target(a) − D_g(a), even allowing distinct finite shifts in the coefficients of dust and radiation. Equality of the observed g-metric expansion requires `U=R+Δ`. This target is real analytic and cannot be constant on an open interval. Otherwise squaring `R=C−Δ` gives a rational identity `(a⁶+v²)(C−Δ)²=S²`, impossible at a nonzero root of `a⁶+v²`. Thus it has an open subinterval with nonzero derivative. There `U′(y)y′(a)≠0` for a regular solution, forcing the dynamical Bianchi branch throughout that subinterval. This handles repeated Bianchi roots, isolated transitions and any choices on the complementary intervals.

Set `W=F−U`. Suppose W contains a positive power of y. Divide `y[W(y)−D_g(a)]` by its highest coefficient to obtain a monic polynomial Q in y of degree n. Its highest coefficient before division is a nonzero constant, so its coefficients are rational in a and regular at every nonzero finite a. Define

    P(a,y) = (a⁶+v²)[U(y)−Δ(a)]²−S².

On the selected real interval, Q and P have a common root. Consequently the product of P over all n roots of Q, counted with multiplicity, vanishes identically as a rational function of a. It is rational by symmetry in the roots of monic Q. At any root a₀ of `a⁶+v²`, Q is still monic of degree n and P specializes to the nonzero constant −S². The product there is `(−S²)^n≠0`, a contradiction. This proof uses polynomial specialization, requires no global inverse and tolerates coincident or extraneous roots at y=0 introduced by clearing denominators. The note's normalized-curve proof also works because a nonconstant finite cover of the compact target curve has a point over each pole.

The positive coefficients of W must therefore all vanish. In descending order these give `B₃=0`, `B₄=3α²B₂`, `B₁=B₃/α²=0`. The reciprocal term in W vanishes as well. The remaining constant `3B₂/α²−B₀` cannot equal `D_g=d_g/a³+r_g/a⁴` on an expanding interval for nonnegative actual abundances with `d_g+r_g>0`. Changes to the finite ordinary Newton calibration and a constant shift in Δ leave the proof intact. An arbitrary time-dependent effective Newton law would add a function and change the hypotheses.

## Boundaries and interpretation

- Decoupling the potential or keeping only vacuum terms gives constant U immediately. A repeated algebraic root still fixes the same constant U. Any finite positive α is covered. A nondynamical second metric, singular lapse, or singular limit of parameters requires its own constraints. At S=0 the target contribution vanishes. At v=0 it has the dust dilution law and can be absorbed into a changed dust calibration.
- In true vacuum `D_g=0`, a varying y requires `W≡0`. The additional tuning `B₀=3B₂/α²` gives just this degeneracy. For example, with `B₂>0` sufficiently small, `y²=R/(3B₂)−α^{-2}` is positive on a short early interval and `X=y+a dy/da>0` there. Both background constraints allow the history because they leave y undetermined. Other smooth histories are admitted locally as well. This makes the ordinary-matter assumption substantive. These coefficients coincide with the partially massless candidate tuning. The example uses only its homogeneous equations. [Hassan, Schmidt-May and von Strauss](https://arxiv.org/abs/1208.1797v2)
- **Empirical viability.** Against the specified κ=2 expansion, exact background equality fails on every open expanding interval in the theorem's domain. Absolute agreement of either cosmology with observations is untested here. Finite-redshift distance errors could conceal a difference.
- **Predictive superiority.** No held-out measurement or comparison with ΛCDM was scored. The mathematical separation establishes no observational preference.
- **Explanatory superiority.** Unsupported for obtaining the rolling law from the two Einstein terms, ghost-free potential and singly coupled ordinary matter. The target premise still supplies its dark density and transition scales. GR given the same second tensor, kinetic normalization, interaction coefficients and choice of matter metric reproduces the two constraints. A freely chosen vacuum coefficient also survives. This review leaves the broader LV1 question open.

## Constructive next decision

A second-sector source changes the second lapse constraint by `y²ρ_f(ay)/M_f²`. For any proposed *independently specified* material, use the inverse equation on a regular monotone b segment,

    ρ_f(ay)/M_f² = [D_g(a)−W(y)]/y²,     U(y)=R(a)+Δ(a).

Compare that required function of b for two ordinary radiation preparations with the pressure and conserved density from the same proposed f-sector action. Register the charge preparation before changing the ordinary radiation abundance. A match that derives a scale or fixes a common stress law earns a perturbation test. Assigning a separate arbitrary hidden equation of state to every history has known reconstruction freedom. Capozziello and Martín-Moruno explicitly derive this in Eq. (17). A concrete candidate with independent motivation is a twin sector related by metric exchange, for which the charge relation and its preparation must also be justified. Merely assigning fixed hidden dust and radiation contributes terms proportional to `a^{-3}y^{-1}` and `a^{-4}y^{-2}`. At each of the six nonzero target poles these vanish as `y→∞`, forcing the same constant term of W to equal `D_g(a₀)` at all six. The degree-four polynomial `d_g a+r_g−C a⁴` cannot meet that condition. Thus ordinary twin dust and radiation alone do not warrant a fit. [Hidden-sector reconstruction](https://arxiv.org/pdf/1211.0214v2) · [Twin-fluid cosmology](https://arxiv.org/abs/1312.7040)
