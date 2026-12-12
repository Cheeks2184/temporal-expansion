# 626 · A coupled two-fluid clock after the ideal split

**LV2/P2.** [Protocol bf16931](../predictions/clock-thermal-fluid.md). Use [607](607-clock-boost-evolution.md) and [609](609-clock-boost-curvature.md) on .6≤x≤1.5. The [622](622-clock-thermal-rate.md) reference bath after the split is a photon and pair fluid plus an independently conserved massless fluid. The latter has the reference neutrino energy but is modeled by a perfect fluid even for perturbations. The [linear collisionless hierarchy](592-clock-offset-gravity.md) illustrates what that assumption drops.

## Constraint data and conservation

Use 621's resting draw at x₀=.6 and the same random conformal metric. Replace R/a⁴ in H_*² by the sum of the two reference densities, retaining dust and plateau. Then .9≤h≤1.01 and 1.49≤η≤2 by the rate bounds and 0≤p≤ρ/3 with negligible plateau fraction. The spatially constant reference time gauge and contracted Bianchi argument of 607 persist. Set all velocities to zero. Start the plasma at its reference density. Add the entire [606](606-clock-boost-constraints.md) density correction plus x₀² R_D/6, both in R/a⁴ units, to the massless component. Its reference share in those units is .40365 to five decimals by 622's redshifted temperature. Thus the relative correction is below 10⁻¹² on the 609 event. The momentum constraint holds pointwise.

For each fluid use its own reference density ρ_i(n) instead of R/a⁴ to normalize normal energy e, covariant momentum J and mixed stress P. Set w=p_i/ρ_i for the reference and write p for local rest pressure divided by ρ_i. Since ρ_i′=−3(1+w)ρ_i, the energy and momentum equations become

    e′=3we−tr P−βe−tr(BP)−(x/h)∇_i J^i,
    J_i′=(3w−1−β)J_i−(x/h)∇_j P^j_i.

In J_i the subscript denotes a spatial index. Use the same metric and curvature equations as 607 subtracting the new reference stress. The potential and hence the scalar equations in 607 are unchanged.

## Moving fluid

Use the 609 norm E with both pairs ‖e−1‖+‖J‖ added in place of its one pair. At E≤10⁻⁵ let l denote one pair's sum. With u the fractional rest density perturbation, use [625](625-clock-thermal-pressure.md)'s pressure change function denoted Π, or Π(u)=u/3 for the massless species. The exact relations are

    u=e−1−|J|²/(e+p),   p=w+Π(u),   P=pI+J^sharp⊗J/(e+p).

They follow from the [606 perfect fluid decomposition](606-clock-boost-constraints.md). On ‖u‖≤1.1l the inverse denominator costs ≤1.001 and raising costs ≤1.055. The mapping differs from e−1 by ≤1.06l² and contracts with factor ≤.4l². The real velocities are subluminal. With c² the corresponding derivative at rest,

    ‖p−w−c²(e−1)‖ ≤ 670l²,   ‖P−wI‖ ≤ .60l.

For the first inequality use ‖u‖≤l+1.06l² in 625. For spatial gradients, D of the raised momentum square costs at most 2.11lκ E₁+2l²(E+10⁻⁶), and D of the inverse denominator costs at most 1.003(κ E₁+.35‖Du‖). Hence ‖Du‖≤1.01κ E₁+3l²(E+10⁻⁶). The two stress and momentum divergences per fluid together are bounded by 30κ E₁+200E²+.0001E as in 609. Indeed the ordinary stress derivative costs below 2κ E₁+10l² using the same product rules. Raising J costs a further 1.055κ E₁+2l(E+10⁻⁶). The remaining internal traces and connection terms use √3 per trace, ‖Γ‖≤2E+10⁻⁶ and ∇I=0.

## Uniform lifespan

Use s=ln(x/.6), λ=.05−.01s>.0408. For the lower expansion equation the reference-subtracted isotropic stress combination per species equals (1−c²)(e−1)I/2 plus errors from pressure and the quadratic momentum. Its norm is ≤.90l by the preceding estimates including the trace. Multiplying by the density fractions, 3 and the lower metric conversion costs ≤2.71E in total. The normal dust adds <.001E. The remaining algebraic expansion terms cost ≤4.6E by 609 with |η−3|≤1.51. The two fluid energy rows together cost ≤4.7E from the expansion perturbation, since each leading term is −(1+w)β. The two redshift terms per species cost ≤1.1l together by |3(w−c²)|≤1, |3w−1|≤1 and the quadratic estimates. Dust and metric evolution add ≤.22E. The derivative costs from Ricci, four divergences and the metric gradient fit under (30×1.5²/.9²+60×1.5/.9+2)κ E₁. The 609 seed curvature bound divided by .9² and the scalar stress fit within 2×10⁻¹¹ x². Even 2000E²+.001E for connection and curvature errors fits in the spare allowance. Thus

    D⁺E ≤ (200κ−.01) E₁ +16E +2×10⁻¹¹ x²,
    E ≤ 2.5¹⁶(10⁻¹²+2×10⁻¹¹×.6²/14)<3.53×10⁻⁶.

This gives relative conformal drift below .000036. With M,Z as in 621, the scalar rows give

    D⁺M ≤ (25κ−.01) M₁ +.05+6.24 x⁵/.9.

Here the algebraic allowance covers .004 from βU and .01×1.5³/.9 from the divergence. From M<148 initially obtain M<160 and ‖Z‖ change below (b/d)⁴×201/(.9×.6)<10⁻⁶. This closes the bootstrap with |F−1|<10⁻⁴⁰. Spatial projection, compactness and constraint propagation work as in [608](608-clock-boost-development.md). The fluid inversion is uniformly analytic in the spatial variables and continuous in time. No perturbation is propagated through a discontinuous decoupling rule.

## Clock criterion

The real differentiated UF is below .012 by κ×160/(.0408 exp(1)). Including the single metric trace and the 609 connection bound gives divergence below .03. Consequently |G|≤1.8+.012(1/.6−1/1.5)/.9<1.814, with metric length below 1.028×1.814. On [1.25,1.5],

    U/x² ≥ 1.2×.96/1.01 (x³−.6⁵/x²) − .03x/(3×.9) − .004 ln(2.5)/x² > 2.14.

Thus UF/x² exceeds the metric length throughout the final interval on the joint event of probability above .999495. This uses a fresh resting state after the split. It is not the state obtained by evolving 623 up to x=.6.

**Judgments.** Conditional proved-math supporting corollary. Finite electron mass and gravity are compatible with delayed onset in this two-fluid approximation. The interval ends above the electron mass scale. Only the pressure estimate extends through pair disappearance. The state, compensating density, perfect-fluid approximation, scalar potential and launch epoch are inputs. A GR scalar at equal inputs duplicates this solution. No independent observation, explanatory saving over flat ΛCDM, physical preparation, free-streaming accuracy or repair of the original compact action follows.
