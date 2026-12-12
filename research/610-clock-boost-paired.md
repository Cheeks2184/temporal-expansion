# 610 · A regular scalar with a spacelike gradient in the paired evolution

**LV2/P1–P3.** [Protocol 5369e8c](../predictions/clock-boost-paired.md). Use the same curvature and scalar field draw in [609](609-clock-boost-curvature.md), adjusting the compensating radiation in each case. At the original speed v_i, the initial U is within .0002 of 1.2 by [601](601-clock-offset-peaks.md) and [604](604-clock-offset-backward.md). This reduces the norm used for existence. No estimate up to the final orientation test assumes a timelike gradient or a sign for U. In particular F is analytic through zero kinetic invariant, and the [596](596-clock-offset-timelike.md) principal metric stays Lorentzian. Both spacetimes develop regularly on the same interval. Their initial energy and current constraints agree, but their stresses and subsequent metrics need not coincide.

## Spatial lower bound

Write rms for the coordinate L² norm on the unit torus. The signed weights for the total gradient mean square are proportional to |k|⁻¹. Require this mean square to be at least half its expectation, with additional failure cost below .000284 by the same two-sided Chebyshev calculation in [605](605-clock-offset-boost.md). Each coordinate component has standard deviation above .179 in G units by the [596 replay](../experiments/clock_offset_timelike.py), dividing 7.92076×10⁻³⁵ by √(2.72×10⁻¹¹ × .178) d b². Hence rms(G_i)>.219 where subscript i denotes the initial vector. Its change has pointwise length below .029 by integrating the 609 bound on D(UF). At x=.3 the metric covector length therefore has rms above .184 by exp(−.026)/√1.00001 times (.219−.029).

## Normal upper bound

The pointwise potential bound in 609 loses too much on backward subtraction. Instead rms(Z)<.000068 by the initial mean-square event and the 608 change bound. On the real chart |t/d−1|≤1.2|Z| since the derivative of Z in t/d is (t/d)⁴√g/W with t/d≥.965. Since W≤1.000052, h≤1.000001 and g,F differ negligibly from unity,

    rms(T/(hF)−1) < .00014.

At radius zero ‖DG‖₀≤153κ/(.0379 exp(1))<.0093. The raised trace costs at most √3×1.055, and the connection correction at improved E costs below .0025 using ‖Γ‖≤3×10⁻⁶ and M≤153. The F derivative costs below 10⁻²⁰. Thus the divergence in the U row is below .020. With |β U|<.0004, integration of [607](607-clock-boost-evolution.md) and the rms triangle inequality give

    rms(U(.3)) ≤ 1.2×.3⁵ + .0002 + 1.2×.00014 + .020/3 + .0004 ln(10/3)
                < .0105.

Consequently rms(UF/x²)<.117. This is strictly below the spatial lower bound. Somewhere the spatial derivative exceeds the absolute normal derivative, so the gradient is spacelike on an open set. Neither reversing the field direction nor relaxing a prior on past momentum removes this conclusion for the original final speed.

**Judgments.** Conditional proved-math supporting corollary with computed inputs. The paired event has probability above .99921 by union bound. This compares exact local evolutions at a specified preparation, without using a singularity or inferring that the entire original-speed launch is timelike. It isolates failure of a proposed time coordinate. It does not establish instability of the scalar, empirical exclusion or a causal repair of the original compact model. An identical GR scalar shares the result. There is no predictive or explanatory gain over vacuum.
