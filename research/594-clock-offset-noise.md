# 594 · Independent field noise can defeat the finite preparation margin

**LV2/P1.** [Registration fa7b834](../predictions/clock-offset-noise.md). Add a statistically independent, scale-invariant canonical field perturbation on the [593 box](593-clock-offset-box.md). The amplitude per logarithmic interval H_I/(2π) is motivated by the [light spectator formula](https://arxiv.org/pdf/1905.13580v1#page=8). We impose it directly at a_i=10⁻¹⁰ with U_i=0 (zero perturbation of the normal derivative of Y). This supplies no derivation of superhorizon transfer or inflationary history. The scalar perturbs neither initial metric potential nor the ordinary velocities. Adjust the common radiation density as in [592](592-clock-offset-gravity.md). The spatial zero mode remains fixed.

## Independent response

Normalize a pure noise mode to δq_i=√ρ⋆ S_Y(a_i), so N_i/S_Y=1/√g(t_i)<1.00001. Bootstrap |Ψ|, |Φ′|≤.001 in these units. With μ=6.2x⁴ and [591 notation](591-clock-offset-forcing.md), the early bound is

    N/S_Y ≤ exp(√6.2/2)[1.00001+.001(2.5/4+16.5/(2√6.2))] < 3.6.

The normalized damping after d preserves this bound. For metric closure multiply the noise solution by 10⁴. Then |Z|≤36000 S_Y, |U|≤90000 S_Y. The two stress formulas of 592 still give |δ_d|+3|J_d|<10⁻²⁶. Repeat its difference bounds about zero, with P, the initial ordinary velocities, dust contrast and quadrupole all zero. The constant forcing terms disappear and the initial radiation correction stays below L. The same envelopes therefore give |Ψ|≤7.2L and |Φ′|≤16.3L after multiplication, closing the assumed metric bound. Finally |(Z/S_Y)′|≤2.5×3.6+.0025+5×3.6<28.

## Simultaneous probability

Let ν be the initial canonical point rms divided by .198 B d⁵. As in 593, sum both signs on the cubic lattice. The flat unit rms is 1.17783668. For the total X=Z/(.198 S_Y), the standard deviations of X and X′ are bounded respectively by

    s=hypot(.001992,3.6ν),     b=hypot(.01557,28ν).

The initial rms is at most 1.00001ν. The [first attempt d7b331d](../experiments/clock_offset_noise.py) using Cauchy–Schwarz and one launch point was inconclusive for the smaller offset at low noise and the larger offset at high noise. Its initial X tail also omitted the 1/√g conversion, now included in both motion comparisons. Retain the .05 test, .04 to .045 variation interval and spatial covering.

For centered jointly Gaussian X,X′, write X′ as a multiple of standardized X plus an independent residual. Each coefficient or residual standard deviation is ≤b. Integrating |z| against the two normal tails and bounding the remaining tail probability by exp(−z²/2) gives

    E[|X′| 1_{|X|≥.04}] ≤ 2 b exp[−(.04/s)²/2].

Zero variance is immediate. Thus replace the earlier motion estimate by this bound times ln(10⁴)/.005. Add the initial two-sided Gaussian tail above .04 and multiply by 10²⁷. Conversely, the canonical launch covariance is continuous, positive at zero separation and has spatial mean zero. Some separation has zero covariance, giving two independent Gaussian point values. The event requires both inside .05 L_t at launch, where t_i⁵/d⁵≤1+3.02(a_i/d)⁴ by [589](589-clock-local-offset.md). Square the corresponding one-point Gaussian upper probability. This does not treat generic pairs as independent.

## Results

[Replay](../experiments/clock_offset_noise.py) with python -m experiments.clock_offset_noise. The low-noise initial tails underflow in double precision. The [independent high-precision check](../reviews/2026-12-12-transfer/clock-offset-noise.md) bounds them below 5×10⁻⁹⁸⁸ before covering. Each row bounds success over the entire spacetime domain, conditional on a fixed background.

| d | H_I in eV | ν | Simultaneous decision |
| --- | --- | --- | --- |
| 10⁻⁸ | 10⁻¹⁴ | .000594 | Failure below 1.7×10⁻¹² |
| 2×10⁻⁸ | 10⁻¹⁴ | .0000186 | Failure below 2×10⁻⁵⁹ |
| 10⁻⁸ | 10⁻¹¹ | .594 | Success below .00451 |
| 2×10⁻⁸ | 10⁻¹¹ | .0186 | Success below .98596 |

**Judgments.** Conditional computed supporting corollary. The two high-noise preparations fail the registered .99 criterion already at launch. Exceeding five percent of a guaranteed radius need not imply reaching the cusp or any instability. The classical Gaussian field is a test of prospective data even when samples are too large for subsequent linearization. There is no observed constraint on H_I here. The identical GR scalar shares the result and vacuum energy needs no extra scalar state. No predictive or explanatory advantage follows.
