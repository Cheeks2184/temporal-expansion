# 603 · A finite preparation obstruction inside the reference radius window

**LV2/P1–P3.** [Protocol a104329](../predictions/clock-offset-finite-past.md). Does the [past obstruction](602-clock-offset-past.md) rely on continuing the theory to infinite curvature? Keep its 6 MeV exact field boundary, d=2×10⁻⁸ and a_i=10⁻¹⁰. Require a timelike increasing field only from A=3×10⁻¹¹ to launch. Use its lapse ceiling, .8≤j≤2 and γ≤1.2 L²a²I. Assume P(A)≤2ρ⋆√r d A⁵. This is a restriction on the integrated initial canonical momentum. The regular homogeneous preparation satisfies it by the [596 velocity calculation](596-clock-offset-timelike.md) applied at A. No condition on launch velocity is needed.

## Exact spatial test

For a function F on the unit coordinate torus define ΔF(x)=F(x+ℓe₁)−F(x), ℓ=1/400. Use the coordinate L¹ norm and set

    T=‖Δδq_i‖₁/(ℓ L a_i).

On launch data with t≤2d, the [602 momentum equation](602-clock-offset-past.md) gives P(a)≤10.4ρ⋆√r d a⁵ by integration from A, since 2<10.4. Thus √ρ⋆ ‖Y_i−Y(A)‖₁≤11 B d a_i⁴, B=√(ρ⋆r)/Hᵣ. The fundamental theorem of calculus gives ‖ΔY(A)‖₁≤ℓ ‖∂₁Y(A)‖₁. Timelikeness and the spatial metric bound imply |∂₁Y(A)|≤√1.2 L A v(A). Translating the mean displacement costs at most twice its norm. Since δq_i is the deviation of Y_i multiplied by the homogeneous √V(t_i)≤√ρ⋆,

    T ≤ √1.2 × 2√(ρ⋆r) d A³/(.8 × .99999 a_i) + 22 B d a_i⁴/(ℓ L a_i).

This compares the entire finite field increment, with no control of the derivatives of the metric or any assumption that modes evolve separately.

## A concentrated spatial average

For signed mode n, multiply the [594 noise power](594-clock-offset-noise.md) by [2 sin(π n₁ℓ)/(ℓ L a_i)]² to get p_n. Let σ²=Σ p_n. The normalized difference field is stationary standard Gaussian with correlation C. Thus E[T/σ]=√(2/π). The centered absolute value has only even Hermite degrees ≥2, with total variance 1−2/π. As in the [555 Hermite argument](555-cold-crossing-risk.md), its covariance is bounded above by (1−2/π) C² even at negative correlation. Spatial integration and Parseval give

    Var(T/σ) ≤ (1−2/π) Σ(p_n/σ²)².

[Replay](../experiments/clock_offset_finite_past.py) with python -m experiments.clock_offset_finite_past. Using the same comoving cube L=1000/h Mpc with h=.6716280741178966, σ=7.89453×10⁻³⁵ eV². The two necessary terms in σ units are .412190 and .001527 rounded up. The variance ceiling is below 5.518×10⁻⁶. Cantelli's one-sided inequality with the unrounded gap gives probability below .00003739. Add .00001071 for t>2d by the finite sum version of 602's Markov bound. The probability of admitting **any** continuation satisfying the stated conditions is below .000049. This is compatible with [601](601-clock-offset-peaks.md), which asks only about launch.

## What would change the result?

The [590 radius floor](590-clock-offset-interactions.md) at the reference label d divided by 300Hᵣ/A² is 21.96, so the reference radiation comparison stays inside that particular margin. This does not bound H, the field label or interactions in an arbitrary earlier development. With the same geometric bounds, replacing 2 in the momentum hypothesis by 4 doubles the first necessary term past √(2/π), making this one-axis lower-tail argument inconclusive. The [review](../reviews/2026-12-12-transfer/clock-offset-finite-past.md) suggests a stronger three-axis test, pending separate verification. Charge conservation does not fix that endpoint in the local action. A positive initial velocity independent of A² can supply much larger momentum on a regular nondegenerate slice. This does not prove a successful continuation for the same launch. Relaxing the orientation requirement also invalidates the key spatial inequality.

**Judgments.** Conditional proved-math and computed supporting corollary. This is a constraint on a stochastic clock preparation, independent of the velocity prescription at launch. The local scalar can remain meaningful outside the clock sector. The original compact action has different equations. No empirical exclusion or superiority follows. GR with the identical scalar state obeys the same constraint, whereas flat ΛCDM needs no such state.
