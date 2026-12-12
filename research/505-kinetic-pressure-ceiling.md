# 505 · Can any mixture of freely streaming masses imitate the two nominal ratios?

**LV2/P3.** In the [504](504-massive-annular-moments.md) preparation remove the rolling component. Allow a cosmological constant, single-stream dust markers, separate smooth barotropic fluids with individually positive enthalpies and nonnegative initial slopes and any finite collection of massive or massless collisionless species with nonnegative isotropic distributions initially uniform on the plateau. Total material enthalpy F is positive. Test whether the leading positive equal-density ratio R of [502](502-equal-density-pressure.md) can reach even the smaller nominal dust-plus-rolling value 0.529412. The zero criterion already failed. A distribution-independent upper bound below that value would retain a conditional separation without imposing a temperature or abundance prior.

Write x=3Qρ/F from 504 and C=ṗ/ρ̇. The time derivative coefficients give C≥5x/9. A particle group of energy density dρ and squared speed z contributes

    dF=(1+z/3)dρ,   dQρ=z(5−z)dρ/15,
    (2/3)dQρ−dQp = z²(7−3z)dρ/45 ≥ (7/5)(dQρ/dF)² dF.

For the inequality, 25(7−3z)(1+z/3)−7(5−z)² = z(160/3−32z)≥0 on [0,1]. Integrate and use Cauchy–Schwarz with the enthalpy measure, extending the two Q contributions by zero on the perfect fluids. This gives Qp≤(2/3)Qρ−(7/5)Qρ²/F. Thus

    R = 3(Qp−C Qρ)/(F+3Qρ)
      ≤ x(2/3−46x/45)/(1+x)
      ≤ (46/45)(√(1+30/46)−1)² < 0.084.

The middle expression has derivative of sign 30−92x−46x² on x≥0. The bound is sufficient, with no claim that its optimizing x saturates the pointwise and mixture inequalities. For dust and massless particles alone the [503 review](../reviews/2026-12-11-transfer/annular-free-streaming.md) gives the stronger bound 1/(√5+√8)² using the exact massless relation Qp=Qρ/3.

**Judgments.** Conditional proved-math supporting corollary. The [independent review](../reviews/2026-12-11-transfer/kinetic-pressure-ceiling.md) gives R=9/8 with a negative-enthalpy fluid despite positive total F. The positive measure argument needs the component restriction. The upper bound concerns positive ratios only. It distinguishes the two nominal *dust-only rolling preparations* from the specified ordinary mixture plus vacuum at the level of a short-time derivative. It gives no statistical evidence, no bound on the signal after adding arbitrary material to the rolling example, and no unique identification of the mechanism. In particular a canonical scalar can imitate the leading ratio as shown in the [502 review](../reviews/2026-12-11-transfer/equal-density-pressure.md). Freely specified angular anisotropy, relative streams, pressure with internal time dependence, interactions and finite-duration errors require other controls. No explanatory advantage follows.
