# 609 · Independent curvature in the nonlinear clock experiment

**LV2/P1–P2.** [Protocol 963423b](../predictions/clock-boost-curvature.md). Retain [608](608-clock-boost-development.md) but let the initial metric be (Lb)² exp(2ζ) I. Use the independent real Gaussian seed ζ with signed powers 2π² A_s (k/.05)^(n_s−1)/(L k_h)³ on the [593](593-clock-offset-box.md) lattice, k in inverse Mpc and L k_h the dimensionless angular frequency. This is a prescribed conformal curvature mode with primordial normalization. The compensation fixes its density on a uniform-expansion slice. It does not impose the exact adiabatic growing solution.

## Constraints and probability

Use [607](607-clock-boost-evolution.md) with m_s=exp(2ζ) m̄ and ζ constant in reference time. Set m̄=I and B=0 initially. In [606](606-clock-boost-constraints.md) use the actual spatial contractions and add to e the dimensionless term

    R_D/6 = exp(−2ζ)(−4 Δ_D ζ−2 |Dζ|²)/6.

Indeed the Hamiltonian constraint adds M_P² R_spatial/2 to the total density and R_spatial/Hᵣ²=b⁻⁴ R_D at launch. The momentum constraint is unchanged since the mixed expansion is spatially constant. The [constant replay](../experiments/clock_boost_curvature.py) uses the rolling calibration and the signed-mode counting of 605. With probability cost below .000221 the mean square is at most 1.5 times expectation by the same variance argument. On this event ‖ζ‖_.05<.026 by Cauchy–Schwarz, and each D costs at most κ=6.23×10⁻⁶ on the seed support. Thus ‖R_D/6‖<7.5×10⁻¹³. The other compensation terms still sum to less than 10⁻⁸⁰. The joint failure budget is below .000505.

## Separating a static metric from its evolution

Use B_l=m̄ B and C=Dm̄, so m̄′=2B_l and C′=2D B_l. Keep the shrinking width and scalar bootstrap of 608. Use instead

    E=‖B_l‖+‖C‖+.1‖m̄−I‖+.01‖δ‖+‖e−1‖+‖J‖ ≤ 10⁻⁵.

In particular inverse m̄ costs ≤1.001 per index and full inverse ≤1.055. In the lower expansion equation curvature is exp(−2ζ) times

    Ric(m̄)_ij − ∇̄_i∇̄_j ζ − m̄_ij Δ̄ζ + D_iζ D_jζ − m̄_ij |Dζ|²_m̄.

This follows by inserting Γ−Γ̄=δⁱ_j D_kζ+δⁱ_k D_jζ−m̄_jk m̄ⁱˡ D_lζ in Ricci. The Hessian costs ≤κ² .026+2E κ .026, its metric trace times m̄ costs ≤3.01 times that, and the same trace factor applies to the gradient square. Including 608's Ricci bound gives ≤30κ E₁+200E²+10⁻⁵ E+10⁻¹¹. Also ‖Γ‖≤2E+10⁻⁶. In radiation inversion ‖P−I/3‖≤.60E still holds since raised momenta enter quadratically. The two divergences together cost ≤30κ E₁+200E²+.0001E by the same product bounds, with Dm_s now costing ≤1.054 E+10⁻⁶. All connection terms multiply J or the stress deviation because ∇I=0.

The lower expansion row apart from curvature and stress costs ≤4.1E by |β|≤1.735E, ‖m̄‖≤1.733 and |η−3|≤1.01. Radiation there costs ≤2E by tracelessness, and normal dust costs ≤.001E since mb/R≤5×10⁻⁷. In the radiation equations the algebraic terms together cost ≤2.4E from β and tr(BP)=β/3+O(E²). Dust and metric evolution add ≤.018E and .2E respectively, plus 2κ E₁ for C. The dark stress retains the 608 bound. Hence in backward logarithmic time s,

    D⁺E ≤ (100κ−.01)E₁ + 9E + 10⁻¹⁰.

With E(0)<10⁻¹² this gives E<10⁻⁶ and fractional metric drift <10⁻⁵.

## Scalar and existence

The D(UF) estimate costs ≤2κ M₁+10⁻²⁰ since inverse-metric derivatives carry S². The divergence of G raised with m_s and divided by F costs ≤4κ M₁+.01. By metric compatibility the divergence is m_sⁱʲ[D_i(G_j/F)−Γᵏ_ij G_k/F]. The single connection contraction costs at most √3×1.055×200×(2E+10⁻⁶) times the near-unit inverse F, below .00768. The original expanded bound .01654 was too loose. The βU cost is below .004. Thus the scalar inequality in 608 holds with .02 replacing 10⁵ E and again M<153. The same Z and F estimates close. Project equations for m̄, B_l, C and the ordinary and scalar rows with ζ held fixed, retaining exact auxiliary gradient relations. The compactness and constraint propagation argument of 608 applies unchanged.

At radius zero |D(UF)|<.0123, and the divergence is below .04 using the improved E and √3×1.055 for the raised trace. Integration gives |G|<1.83 and |U−1.2(1+x⁵)|<.07 using .001+.04/3+1.2×.04001+.0004 ln(10/3). Thus UF/x²>2.20 by the minimum in 605 while the metric length of G is below 1.028×1.83. The registered timelike and metric tests both pass.

**Judgments.** Conditional proved-math supporting corollary with computed inputs. Replay with python -m experiments.clock_boost_curvature. The supplied finite-band perturbation does not eliminate the velocity repair on this interval. Thermal production, a physical momentum prescription and empirical viability remain open. A GR scalar with the same inputs reproduces this result. There is no predictive or explanatory advantage over flat ΛCDM.
