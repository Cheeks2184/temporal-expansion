# 621 · A regular field can become a clock after launch

**LV2/P1–P3.** [Protocol 7d8cdf0](../predictions/clock-emergence.md). Instead of extending an increasing clock to the past as in [617](617-clock-boost-energy.md), allow the scalar gradient to start spacelike. For the effective metric and causal distinction see [596](596-clock-offset-timelike.md) and [Babichev et al.](https://arxiv.org/abs/0708.0561). Only the local action makes sense through this particular change of causal character. We claim no analogous continuation of the compact clock constraint.

## Data

Use [607](607-clock-boost-evolution.md) and [609](609-clock-boost-curvature.md) in forward time starting at x₀=.3. Set Y=Y_b(d)+δq_i/√V(t_i) with the fixed 6 MeV field coefficients and reference conversion from 605, and v=0. This is an earlier assignment of the dimensionful noise, with a different zero mode and no initial fluid momentum. Use the same independent conformal seed, homogeneous dust and mixed expansion −K=H_* I. In the Hamiltonian correction to e replace R_D/6 by x₀² R_D/6, since a⁴/(La)² scales as a². Compensate the actual field density at this epoch, giving J=0. The dimensionless G in 605 uses b rather than bx₀, so its coordinate initial bounds are unchanged. Its physical norm includes S/x₀.

With failure cost below .000505 the 609 initial estimates hold and E(0)<10⁻¹³ in the weighted norm. The dark correction is negligible even allowing x₀⁻² in the energy. At least one nonzero mode is present almost surely. With zero time derivative this makes the gradient spacelike on a nonempty open set.

## Forward analytic estimate

Use s=ln(x/x₀) from zero to ln 5, λ=.05−.01s>.0339, with the same E,M,Z bootstraps as 609. The ordinary matter and metric estimates become

    D⁺E ≤ (120κ−.01)E₁ + 9E + 10⁻¹¹ x².

In detail Ricci enters with at most 2.25 times its norm and radiation divergences with at most 1.5. Including C′ costs at most (2.25×30+1.5×30+2)κE₁. The 609 algebraic costs sum to less than 8.73E even allowing ma/R≤7.5×10⁻⁷. The extra terms bounded by 750E²+.00018E fit below 9E in total. The seed-only curvature terms cost <5×10⁻¹² x² by the 609 conformal formula, leaving room for the plateau stress error also at x=1.5. Integration gives

    E ≤ 5⁹(10⁻¹³ + x₀² 10⁻¹¹/7) < 4.47×10⁻⁷.

The UF derivative costs ≤2κ M₁+10⁻²⁰ and the G divergence ≤4κ M₁+.01 as before. The factors in the two rows are now bounded by 1/.3 and 1.5³. Thus D⁺M≤(21κ−.01)M₁+.04+6.24 x⁵. Starting below 148, M stays below 162. The Z change is below (b/d)⁴×201/.3<10⁻⁶. The bootstrap closes, and the [608](608-clock-boost-development.md) Fourier limit and constraint propagation apply. Fractional conformal metric drift stays below 4.47×10⁻⁶. No division by the kinetic invariant or v occurs at any step.

## Clock onset

At zero radius κ×162/(.0339 exp(1))<.011. Hence |D(UF)|<.012 and |∇·(G/F)|<.03 by the single trace in 609. Integrating yields |G|<1.8+.012(1/.3−1/1.5)<1.833. For U, the force obeys T/(hF)≥.959. The divergence costs at most .03 x³/3 after integration, and the integrated βU term costs below .003 by the improved E bound. Thus on 1.2≤x≤1.5,

    U/x² ≥ 1.2×.959(x³−.3⁵/x²)−.01x−.003/x² > 1.96.

The physical comparison requires UF/x² greater than the covector length of G, at most 1.028×1.833<1.89. Since |F−1|<10⁻⁴⁰ the entire torus passes. By continuity the kinetic invariant has changed sign somewhere without a singularity in the scalar solution. This gives an interval of timelike increase, not a first crossing time or permanence.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-emergence.md). The force in the reconstructed potential supplies the normal motion given an imposed resting state. No new operator is needed. The independent displacement, noise, compensation, launch epoch and ideal spectators remain supplied. No physical production of that state, later survey transfer or solution of the compact support problem follows. An identical GR scalar gives the same onset. No empirical or explanatory preference over vacuum is established.
