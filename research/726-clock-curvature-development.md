# 726 · Evolving the independent curvature and the rolling clock

**LV2/P1 and P2.** Use [725](725-clock-curvature-constraint.md)'s launch, constraint addition and common event under [f5d03bf](../predictions/clock-quartet-curvature.md). The new difficulty is that the static curvature, though small, is many orders larger than the rolling stress. Applying [722](722-clock-quartet-coupled.md)'s s^4.8 estimate to the entire seed fails. Subtract the seed in the first-order system before tilting. As in 722 all bounds use the component maximum inside the analytic sum. Row estimates below sum over input components and derivative directions.

## Curvature source

Use radius .40/κ−5.3(s−1), still above 4100. Put q=κs≤.07 and let E_g be the norm of

    ((G−G★)/2, L, 4.25(C−C★), δ/4, j/4),    C★=t∂G★/2.

The seed obeys ∂₀C★=C★ at fixed position. All ∂̄ derivatives of C★ in the curvature use t²∂²G★/2 at fixed t. Thus there is no source of order q from the seed alone. Use d₀,M≤.038 as in [717](717-clock-quartet-graph.md) and bootstrap E_g≤.00006. Write vertical bars below for analytic entry bounds. Then

    |G−I|≤.00201,   |G⁻¹−I|≤.00203,   |C★|≤.00096 q,
    |C|≤.000083,   |G⁻¹|_row≤1.007,    |J^{±1}−1|≤.00019.

For the last bound use det G★=1, take half the trace of the matrix logarithm of I+G★⁻¹(G−G★) and exponentiate. The first term is at most 3·1.007 E_g and the higher terms cost at most 1.5 Σ_{n≥2}(6.042 E_g)^n/n.

The part of t²Ric containing derivatives of C★ has leading term t²(−∂_i∂_jζ−δ_ij Δζ). Its entry norm is at most .00275 q² by 725. For the error replace ∂²G★ by ∂²γ and G⁻¹ by I. The exponential remainder costs ≤.000022 κ² since with a=.00187 it is bounded by a[(1+3a)exp(3a)−1]κ². The two replacements together cost at most

    1.02·6·(.000022+.0061·.00191) q² < .00021 q².

The algebraic Ricci terms cost at most 280 |C|² per entry. Indeed the two connection products cost 18(3·1.007)² and the two differentiated inverses at most 2·6·9·1.007² in units of |C|². For the latter sum each inverse over one index, leaving nine pairs. The RG/6 subtraction increases both budgets by a factor below 1.51. Thus all curvature forcing except the explicit derivatives of C−C★ costs below

    .0051 q² + .016 E_g.

Here use |C|²≤(.00096q)²+(.000083+.00096q)E_g/4.25. These estimates exploit the scalar nature of γ only in the term linear in its Hessian.

## Weighted geometry estimate

The untilted source differs from 725's linear map by at most .08 E_g+.0052 q². For detail, in the L rows replacing θG by tr(L)I after division by three costs below .009 E_g. The products of two L factors cost below 14 E_g², since |A|≤1.007 E_g and |θ|≤3.021 E_g. Radiation has |j|,|δ|≤4E_g and inverse enthalpy below one, so |Π|≤33 E_g². In the δ/4 and j/4 rows the trace replacement costs below .007 E_g, and the remaining algebraic terms cost below .01 E_g. Indeed the divergence of j adds at most 9·1.007·3.021 |C| E_g. In the divergence of Π use metric compatibility to differentiate only j and δ covariantly, paying 3·3.021 |C|·4E_g for each covariant correction to a derivative of j before applying the stress derivative. Dark forcing below 10⁻³⁴ s⁴ fits .0001 q². These allowances can be summed across the row groups even when the largest component changes with derivative order.

The spatial row cost is below 4.4. Start with 4.25 and add the Ricci variation at most

    (12/4.25)·[.0061·1.51+(.0061·1.003+.00201)/2] < .039.

The energy derivative variation costs below .019. Each Π derivative row in j,δ costs below .002 by differentiating the numerator (at most 2·.00024·(1+1.003·1.007)) and inverse enthalpy (partial row sum below four). Its divergence therefore adds below .007. The remaining principal coefficients are constant.

As in 722, tilt inversion multiplies the source by (p/Y)U. Here |p/Y−1|<.081, |p|<1.081 and the inverse argument costs ≤4.4·.038/3<.056. Thus the spatial derivative cost is below 5.1s and the linear map correction costs at most 2(1.081/.944−1). Absorb derivatives with the radius. The resulting inequality and the initial reset give

    D⁺E_g ≤ 1.5 E_g+.006 q²,    E_g(1)≤.00275 κ²,
    E_g ≤ .012 q² ≤ .0000588.

Indeed 1+2(1.081/.944−1)+.08·1.081/.944<1.5. The last bound uses the sign of the integration constant relative to the particular solution. It closes the geometric bootstrap provided the clock stays in its ball.

## Clock feedback

Use [721](721-clock-quartet-geometry.md)'s expanded equations. First set X=0 in their coefficients only. Put

    W=B²Y⁻⁶/[J(1−m)],   R=WB/J,    g_i=s∂_i ln J,
    r_i=s∂_i b,    h_i=Σ_j s∂_j v_i Gⁱʲ  (no sum on i).

Here Gⁱʲ denotes the inverse. The gradient equation becomes

    v_N=−4pv/Y+Y⁻⁴r/J−p g.

Subtract 6R from the unprojected b source, which leaves its projection unchanged. Expanding the divergence of JY²l in 721 and substituting v_N yields the following three groups, to be projected together by f↦f−R⟨f⟩/⟨R⟩.

    W[6(Y−B/J)+4Y m],
    2B(p/Y)θ + B(p/Y)[2l·L l+3Y l·g+Y Σ_ij (s∂_i Gⁱʲ)v_j]/(1−m),
    [Bp Σ_i h_i−2p l·r]/(1−m).

Indeed −m_N supplies 8(p/Y)m and the Y² derivative supplies another 2(p/Y)m before combining with the 6p/Y term. Metric derivatives use the substitution in 721, including the v_i L contribution.

The bounds are |l|≤1.007·.038/3, |m|<.00049, |W−1|<.131, |R−1|<.174 by absolute series. Projection costs below 2.43. The metric gradient has entry cost below .00017, so |g|<.00026 by the trace formula and |s∂G⁻¹|<.00018. The entire second group after projection costs below .002 by direct contraction with |θ|≤3.021 E_g. For the first group retain −6b+1.2D separately. Its projected remainder is at most

    2.43[.131(6b₀+1.2a)+1.131(6(y−.2a)+4·1.008·.00049+6·1.038·.00019)]
    < 1.92 b₀ + .026,

where a=.038 and y=1−.962^.2. The retained linear part incurs a further mean cost ≤1.2·1.174 |⟨D⟩|/.826. The D equation differs from 5(b−D) by at most 5·1.038·.00019<.001, hence |⟨D⟩|≤.0002 from its zero initial mean and exact winding. The gradient damping correction in units of 3|v| costs ≤4·.081, with an additional 3·1.081·.00026 for the metric gradient. In the third group and gradient equation together the coefficients of s∂_radius b₀ and s∂_radius(3v₀) are below 3.4 and 2.8 respectively, using 3·1.007 for the contraction in Σ h_i and 3 max|l_i| for l·r.

Restoring finite X adds less than 10⁻²⁵(1+s∂_radius M) as in [720](720-clock-quartet-finite-roll.md). In detail |P|,|P⁻¹|<1.2 using the determinant bounds, and on the complex X disk .01 both root factors in p and their inverses cost below 1.03. The projection denominator has inverse below two since the new term XB costs below .011. As in 722, partials of p cost below 50, the divergence costs below 5000(1+s∂_radius M), and the joint right side below 10⁶(1+s∂_radius M). Cauchy summation at X≤1.78·10⁻³⁷ gives the claim. The D correction separately is derivative free and fits the strict .001 margin.

Consequently the two Dini inequalities after radius absorption are

    D⁺M ≤ −3.67 M+1.2·.038+.031,     D⁺d₀ ≤ 5(M−d₀)+.001.

The first preserves M≤.036 and the second closes d₀≤.038. The projection remains uniformly defined. The derivative and mean bounds use the simultaneous bootstrap, without requiring an intermediate evolution on the auxiliary spacetime.

## Continuation and interpretation

Apply 722's translation regularization to the expanded equations for the deviations and clock, keeping the known seed derivatives exact. The bounds above use only the substituted gradient formulas and analytic radius inequalities. Compatibility is recovered in the limit by the same two error equations, since adding the constraint changes neither G nor C evolution. Recombining C★ uses ∂₀C★=C★ and exact ∂̄C★ at fixed t. In the pulled-back reduction one must use that exact seed derivative also if the independent v has not yet been proved to be ∇T. For clarity, the C equation for the difference is ∂₀(C−C★)=C−C★+(sY∂_i−v_i∂₀)L. Its compatibility error therefore remains ∂₀e_C=e_C−e_v∂₀L. With matter conservation recovered, [725](725-clock-curvature-constraint.md)'s subsidiary system propagates the constraints.

On the common event of probability above .99989, |G−G★|≤.00012, |G⁻¹L|<.000061 and |δ|,|j|≤.00024. The static seed itself has |G★−I|<.00189. Clock displacement is below .040, the leaves are spacelike and |P−1|<.2 by the same product bounds. The relative tension test in 720 follows. These are dimensionless component estimates in the registered chart, on the same guaranteed constant-t slab as 722. They concern evolution of the supplied joint data. They do not prove preservation of a specific transfer function to relative precision.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-curvature-development.md). The added input is an independent scalar realization with a fixed spectrum and prescribed metric completion. No freely chosen Cauchy shear or extra fit parameter enters. The radiation response is still tied to the constraints and the clock law is a classical preparation. A GR scalar with the same level function and data ties on this solution. ΛCDM has no rolling ensemble to prepare. An observed growing mode, plasma and collisionless transfer, quantum control, empirical parity and predictive or explanatory advantage are unestablished.
