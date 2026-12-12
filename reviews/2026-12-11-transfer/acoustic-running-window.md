# LV2/P4 · Independent review of the projected stress and derivative window

I reviewed [531](../../research/531-acoustic-lapse-variation.md) and [532](../../research/532-acoustic-running-window.md) at `c502b9bb2d826da794165c98155b4990bdc4ec84` against the registrations [bb96fb1](../../predictions/acoustic-lapse-variation.md) and [2d18816](../../predictions/acoustic-running-window.md). Assignment was independent challenge by GPT-6.3 Astra at high effort. I ran both published Python modules single-threaded and checked the calculation separately by variation and exact polynomial arithmetic. No survey data entered.

**Verdict.** Pass both registered tests. Qualify one general sentence in 531 before promoting it. The pressure-to-density limit assumes a nonzero leading density coefficient. Both requested limits satisfy this assumption. The bound in 532 survives independently and needs no change. These are supporting mathematical corollaries with computational checks, worth retaining because they distinguish a required local term from evidence for loss of control. LV2/P4 remains open.

## Fixed sector and normalization

I take the nonzero-mode Gaussian prescription of [530](../../research/530-expanding-clock-hessian.md) as input. For one real field the factor ½ in the Euclidean log determinant cancels the factor two from differentiating with respect to ln μ rather than ln μ². The scale derivative is −ζ(0) in this convention. The integrated bulk coefficient in flat FLRW leaves ½(R_B/6−m²)² after dropping Euler and divergence terms for compact variations. The acoustic volume contributes c⁻³. This gives exactly the magnitude 1/(16π²) multiplying the functional in 531. Its positive Lorentzian unit coefficient defines the displayed stress signs. No sign of a finite renormalized source follows.

For a separate lapse check write q=ln a, b=ln N and use coordinate derivatives here. Then H=e^(−b)q̇ and D=e^(−2b)(q̈−ḃq̇). At fixed Q,W the solution x=(1+K e^(6q))⁻¹ has fixed K>0. In the coordinate Lagrangian e^(b+3q)f, the derivative with respect to ḃ at b=ḃ=0 is −a³H f_D. The undifferentiated b derivative there is a³(f−H f_H−2D f_D). Euler variation, followed by the minus sign for density, gives

    ρ_I = H f_H + D f_D − f − H(d/dt + 3H)f_D.

This agrees with 531 by the product rule. The q variation has undifferentiated term 3f−6x(1−x)f_x per volume and derivative terms −A f_H + A² f_D. An infinitesimal time relabeling in proper time has δq=Hε, δb=ε̇, giving the stated Ward identity even without dividing by H. The coefficient of Ḋ in ρ_I is −H f_DD=−Hu²/c³. Constant changes to the four listed lower-order inputs cannot generate this dependence at fixed a,H,D. This argument concerns the family of prescribed metrics after solving for the clock. It neither determines an unrestricted covariant operator basis nor precludes order reduction.

## Endpoint objection

With prime denoting d/d ln a and C=c³ρ_I/H⁴, continuity wherever C≠0 gives

    p_I/ρ_I = [4n−9(1−x)]/3 − 1 − C′/(3C).

For constant n the endpoint values of C are (20−7n)(9+21n/2) at x=1 and 3(5−n)(n−3)/2 at x=0. The last term in the ratio vanishes for nonzero endpoint C. For a counterexample take the admissible prescribed history H∝a⁻³ in 531. At x→0 the exact polynomial gives C=−135x+O(x²), hence C′/C→−6 and p_I/ρ_I→2, whereas the unqualified formula gives zero. This is outside the tree matter mixture of 532. Restrict the sentence to nonzero limiting C or retain the derivative term.

The direct stress replay gives (180,300) and (−63/8,63/4) in H⁴/c³ units. On the actual late tree solution the radiation fraction falls as O(a⁻¹), x as O(a⁻⁶), and n approaches 3/2 with n′→0. Thus the dust coefficient survives the varying fractions. The formal density grows as a³ and its ratio to rolling density as a⁶. Simultaneously E₂∝a^(−9/2) and H/E₂∝a³. This extrapolation exits the supplied hierarchy.

## Independent enclosure

I bypassed the variance formula by differentiating S=H² directly, choosing units S=1 at the event of interest. Write d=1−r−z for the dust fraction. Separate conservation gives

    S′  = −3d−4r−3(1−x)z,
    S″  = 9d+16r+[9(1−x)²+3x′]z.

Set G=uS′/2+vS before differentiating. Since D=S′/2, the lapse result at the event becomes

    C = 3G²/2 − [3+9(1−x)+S′/2]uG − (uG)′.

Substitution of z=(1−r)y yields degrees (5,2,2) for P=xC. For an independent basis conversion substitute each variable t=s/(1+s) and multiply by the product of (1+s) to the respective degrees. Each monomial tⁱ contributes sⁱ(1+s)^(degree−i) in that coordinate. Divide the expanded coefficients by the corresponding products of binomial coefficients. Of 54 exact rationals the minimum −549/20 occurs at index (3,2,0) and the maximum 2601/10 at (4,0,2), with indices starting at zero. Positivity and partition of unity give a closed-cube enclosure. Boundary points need only extend P continuously, even where a physical ratio or fraction is undefined.

In the [113](../../research/113-early-scalar-window.md) convention, integrating P₂(cos θ) cos²θ gives 4/15 over d cos θ. Thus a₂=(1−x)E⁴/(60πFc⁵) with E the energy of **one** incoming quantum. Setting a₂=½ and F=ρ(1−x) gives [165](../../research/165-restricted-early-interactions.md)'s 30πρc⁵. This cancels c⁻³ down to x in the ratio. Even using π>3.141, the bound per natural log unit is below 867/558400000 < 1.553×10⁻⁶. The numerical replay gives 1.55235752618×10⁻⁶ for the enclosure with π. This controls the specified density derivative only. It places no corresponding bound on an arbitrary finite coefficient, accumulated logarithm, nonlocal remainder, or other scattering channel.

## Prior art, relevance and judgments

[Kao, Pen and Zhang, §II](https://arxiv.org/pdf/gr-qc/9911116v4) treat lapse variation and the redundant FLRW equation in higher-derivative gravity. [Vassilevich, Eq. 4.28](https://arxiv.org/pdf/hep-th/0306138v3#page=40) gives the heat coefficient. [De Rham and Ribeiro, §§3.2–3.3](https://arxiv.org/pdf/1405.5213v3) analyze higher-derivative logarithms in derivative scalar theories, and [Baumann et al., §3.3](https://arxiv.org/pdf/1502.07304v2) give the frozen partial-wave diagnostic. I found no identical fixed-sector fraction bound in this search. The specialization and its falsifiable domain are useful here. The methods are established and the search establishes no priority.

- **Empirical viability remains open** against flat ΛCDM. A conditional screen on a subtraction-scale derivative gives no absolute observational residual or controlled physical stress.
- **Predictive superiority is unsupported.** A scalar supplied the same reduced operator, measure and metric dependence at fixed sector ties this projection. Matching a single history alone would not guarantee matching its variation. ΛCDM lacks the rolling channel. No withheld observation was scored.
- **Explanatory superiority is unsupported.** With common Einstein gravity, ordinary matter and background data, GR supplied the same rolling material, charges, scale normalization and Gaussian prescription reproduces the result. A classical Λ uses a vacuum density without this mode. Neither the rolling inputs nor the finite matching conditions follow from the bound.

The next useful test is to establish an available band of physical momenta and frequencies with adiabatic evolution, perturbative interactions and bounded matching errors simultaneously as c shrinks. A small H/E₂ alone cannot guarantee such a band because a fixed acoustic frequency requires physical momentum growing as 1/c.
