# 605 · A finite speed change restores timelike continuation on fixed radiation geometry

**LV2/P1–P3.** [Registration 51a1e92](../predictions/clock-offset-boost.md). Use [604](604-clock-offset-backward.md) with j=1, N=a/Hᵣ, γ=L²a²I. Keep its exact random field at b and prescribe twice the positive homogeneous normal speed there. A homogeneous momentum mode decays approximately as a⁻³ in velocity, so a modest change at b can be large relative to the regular branch earlier. We change one initial datum. The action and the amplitude of the incoming field are unchanged. For the general analytic approach compare the [finite analytic lift](566-clock-growing-lift.md). Here finite harmonic truncation is only a proof device.

## Exact first-order system

Put x=a/b∈[.3,1], S=√r d b², Y₀=√r d⁵/Hᵣ, D=b∇/(L Hᵣ) on unit torus coordinates. Use

    Z=(Y−Y_b(d))/Y₀,   G=∇Y/(LbS),   U=x³v/(S√Q),
    F=√Q=√(1+S²G·G/x²)/√(1+S²U²/x⁶),   v=S U F/x³.

The proper-time spatial momentum flux of [602](602-clock-offset-past.md) is a² V times the physical gradient divided by L F. For evolution in a it carries the lapse N. Divide the divergence equation by V. The potential terms combine by F+(v²−|DY|_physical²)/F=1/F, where the physical gradient is SG/x. Thus

    Z_x=(b/d)⁴ UF/x²,       G_x=D(UF)/x²,
    U_x=x² D·(G/F)+6 x⁴ (t/d)√g(t) W(t)/F,

with the field label t=t(Y), W as in [590](590-clock-offset-interactions.md). The first two equations preserve the defining gradient relation. All products below use the analytic bilinear extension of the real dot product.

## Initial event

For a Fourier series use the sum of absolute coefficients (Euclidean lengths for vectors) weighted by exp(λ|2πn|/200), denoted ‖·‖_λ. The norm is submultiplicative for scalar products and contractions. Use λ=.05 at x=1. The [constant replay](../experiments/clock_offset_boost.py), python -m experiments.clock_offset_boost, bounds the following joint event with failure probability below .000284.

* Both the field and gradient spatial mean squares are at most 1.5 times expectation for the noise alone. For weights w proportional to |k|⁻³ and |k|⁻¹ respectively, the relative variance is 2Σw²/(Σw)² by the independent half-lattice law. Chebyshev gives the factor eight in the replay.
* The physical launch gradient in Y units divided by S has supremum below 1.8. Each component has rms below .181 by [596](596-clock-offset-timelike.md). Apply the 4000³ Bernstein covering of [601](601-clock-offset-peaks.md) to the vector norm by scalar projection at a maximum. Pay the Maxwell tail at the reduced threshold.

Cauchy–Schwarz then gives ‖G‖_.05<148 and ‖Z‖_.05<.026. For Z the point rms of the noise is below .000054 including the 1/√g(t_i) conversion. The homogeneous offset in Y₀ units is below 10⁻⁸ by 589. For G the .181 already includes that conversion. From 601 and 604, 2.39998≤v(1)/S≤2.4002. Consequently ‖U(1)−2.4‖_.05<.001 by the binomial series for the inverse radicand.

## Analytic control

Bootstrap ‖Z‖_λ≤.03 and ‖G‖_λ+‖U‖_λ≤200 with λ=.05−.001(1−x). Then S²<10⁻⁵⁵ and ‖F−1‖, ‖1/F−1‖<10⁻⁴⁰. To control the potential invert Y in u=(t/d)⁵−1. In |u|≤.5 the derivative of 5Z with respect to u is √g/W and differs from 1 by <.001. The error function 5Z−u has no constant and its coefficient of degree j is bounded by .001×2^(j−1)/j by Cauchy. Hence the fixed point u=5Z−(5Z(u)−u) contracts on the norm ball .16, mapping it inside itself. The binomial series gives ‖t/d−1‖≤1−.84^.2<.035. Using the dust and radiation bounds in W gives ‖(t/d)√g W/F−1‖<.04.

For backward time 1−x let M be the summed norms of G and U, M₁ the same with one additional |2πn|/200 factor. The D multiplier has norm at most 6.23×10⁻⁶ times that factor. The differentiated fluxes UF,G/F together have weighted first moments at most 2M₁. Indeed differentiating each binomial majorant for F or its inverse costs at most 10⁻⁴⁰ M₁ by the product rule, x≥.3 and the bootstrap. Thus

    d⁺M/d(1−x) ≤ [−.001+2×6.23×10⁻⁶/.09] M₁ + 6.24 x⁴.

M remains below 153. The Z change is below (b/d)⁴×201×(1/.3−1)<.000001. These bounds improve the bootstrap. Project all right sides and initial data onto |2πn|≤K and solve the finite ODE. The estimates hold unchanged since projection contracts both sums. On any smaller positive common radius the derivative is uniformly bounded and Fourier tails uniformly small. Compactness, passage through the analytic operations and integration give a smooth real solution as K→∞. The initial gradient relation holds in the limit. The radius at the earlier endpoint is .0493 in the specified weight, with no restriction to the initial band.

## Timelike margin

On the real torus each differentiated flux is bounded by 6.23×10⁻⁶×201/(.0493 e)<.0094 using the remaining exponential weight. Therefore

    |G|≤1.8+.0094(1/.3−1)<1.823,
    |U−1.2(1+x⁵)|≤.001+.0094/3+1.2×.04<.053.

The velocity condition is UF>x²|G|. Since x⁻²+x³ has minimum above 1.96 and .053<.045×1.2, UF/x²>2.24 throughout. Thus the constructed solution is strictly timelike. At fixed launch field and gradient the normal energy V(1+|DY|_physical²)/√Q increases by a fractional 1.5 v_b²+O(S⁴), v_b the original speed. This is below 3S² uniformly by the radicand bounds, although the kinetic contribution changes substantially in relative terms.

**Judgments.** Conditional proved-math and computed supporting corollary. The prescribed radiation geometry supports a repair for this interval and launch distribution. The exact initial speed choice has changed and is not predicted. The [independent review](../reviews/2026-12-12-transfer/clock-offset-boost.md) finds earlier normalized momentum above 473, well outside the ceiling of 2. No Einstein constraints, thermal generation, continuation outside the interval or survey agreement has been demonstrated. A GR scalar with identical inputs reproduces the repair. Flat ΛCDM needs no momentum preparation. No predictive or explanatory advantage follows.
