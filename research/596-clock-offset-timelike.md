# 596 · Can a small field excursion still lose its time direction?

**LV2/P1 and P3.** [Protocol 450919c](../predictions/clock-offset-timelike.md). The [review of 592](../reviews/2026-12-12-transfer/clock-offset-gravity.md) points out a velocity counterexample with arbitrary incoming momentum. Here the normal velocity perturbation is exactly zero in the prescribed linear data. Instead test gradients of the [594 preparation](594-clock-offset-noise.md) at the two [595 temperatures](595-clock-offset-reheating.md) inside the overlapping interval. The kinematic requirement is that a clock define spacelike level sets. The local [square-root scalar](576-clock-local-tracker.md) can exist without this interpretation.

## Necessary one-point test

At a_i=10⁻¹⁰, d=2×10⁻⁸, use the background plus linear Cauchy variables Y, normal derivative v and spatial metric a_i²(1−2Φ)δ_ij. Keep their full gradient norm. The condition requires

    |∇δq_i|/a_i < √V(t_i) v_i √(1−2Φ).

Here δq_i=√V(t_i) δY_i is the linear variable. From [589](589-clock-local-offset.md), t/d≤[1+3.02(a_i/d)⁴]^(1/5)<1.000001 throughout the approach to launch. In its momentum equation use H_b(t)t²/Hᵣ≤1.001, Ha²/Hᵣ≥1 and V²/ρ≤ρ⋆. Integrating yields P_i≤1.2×1.001×1.000001 C d a_i⁵. Since ρ/ρ⋆≥.99999,

    √V(t_i) v_i ≤ 1.202 √(ρ⋆r) d a_i².

The rms Φ is bounded by 5.38×10⁻⁵ because (1+.4f)/(1.5+.4f)<1 and the independent scalar does not change initial Φ. Pay the two-sided Gaussian upper tail for |Φ|>.001, using √1.002 otherwise.

Cubic reflections kill off-diagonal gradient covariances and coordinate permutations equalize the three variances. For the signed lattice of [593](593-clock-offset-box.md) the three jointly Gaussian components are independent, each with variance

    σ²=(H_I/2π)² Σ_k [2π²/(L k_h)³] (k_phys)²/3,

where k_phys=h k_h/a_i converted to eV. The gradient magnitude divided by σ therefore has the three-dimensional Maxwell law. Integrating the radial Gaussian density to z, the speed ceiling times √1.002 divided by σ, gives erf(z/√2)−√(2/π) z exp(−z²/2).

## Replay

[Run](../experiments/clock_offset_timelike.py) python -m experiments.clock_offset_timelike. For c=3 and 6 MeV, σ=7.921×10⁻³⁵ eV² and z≈6.685. The one-position upper probability including the metric tail is above .99999 and inconclusive. At 9 MeV, σ=1.7822×10⁻³⁴ eV² and z≈2.9711. The probability of a timelike gradient everywhere is at most .96833, missing .99 despite the field excursion guarantee. No assumption of independent spatial cells enters.

**Judgments.** Conditional computed supporting corollary. This obstruction is to a clock interpretation of the prescribed linear data at one amplitude. In the local scalar the principal inverse metric g^μν−∂^μY ∂^νY/[1+(∂Y)²] remains Lorentzian through null gradient at positive radicand, as follows by continuous deformation from zero and the rank-one determinant. The clock test therefore adds a requirement beyond hyperbolicity. We have not solved second-order constraints, derived the initial noise, or shown a physical breakdown or empirical exclusion. Flat ΛCDM has no such requirement, and an identically prepared GR scalar would share the result. No predictive or explanatory superiority follows.
