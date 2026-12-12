# 511 · Minimum unobserved redshift interval for a nonnegative scalar potential

**LV3/O1.** [Registered at 8a0d5c2](../predictions/annular-positive-gap.md). Keep the exact rescaling of [510](510-free-ruler-copy.md), including L²=m*/m. Restrict to positive kinetic energy and V≥0 on the reconstructed history. Use [canonical reconstruction](https://arxiv.org/abs/astro-ph/9810431). In x=ln(1+z) the slope of h=ln ρφ obeys 0<h′≤6. The local reference r has slope strictly inside these bounds near zero since q²>0 and V>0. The target R has logarithmic slope 3d U⁻⁶/(y+d U⁻⁶) between zero and three.

## Extremal integral

Write I=1−m*. Reaching R(b) requires I(1+b)⁶>R(b), strictly by the initial slope. At every earlier redshift a feasible density satisfies

    max(I,R(b)[U/(1+b)]⁶) ≤ ρφ ≤ min(I U⁶,R(b)).

These follow by integrating the two slope limits from both endpoints. The lower envelope lies strictly below R before b. The upper envelope gives the infimum of comoving distance. Let J(b) be the [510 integral](510-free-ruler-copy.md) evaluated with this upper envelope. Thus J(b)<0 is necessary for equality, strictly since the launch cannot track the upper envelope near zero.

Both endpoint bounds on distance can be approached by smooth histories. In x, log envelopes are broken lines of slopes 0 and 6 with an interior switch because of strict endpoint feasibility and R(b)>I. Replace slopes by ε and 6−ε, and splice the derivatives of ln r and ln R on thin end strips by smooth convex cutoffs. Smooth the switch on a third thin strip. Shifting the switch changes the integrated slope by ±(6−2ε) per unit displacement while the strips stay disjoint. The endpoint error tends to zero with strip widths and ε. A vanishing adjustment therefore enforces exact endpoint value and both prescribed germs, with uniform convergence of h. The distance integral is continuous in this limit. When J<0, smooth approximants bracket the target. Interpolate their log densities linearly to obtain an exact smooth solution with both slopes strictly interior and both end germs intact. Reconstructing the field gives positive kinetic energy and potential throughout the finite interval.

At endpoint feasibility equality J>0 because R grows more slowly than U⁶. Beyond that point J decreases strictly. The old upper envelope increases on its constant part as R(b) grows, and on the added interval both arguments of the minimum exceed the local R except at the endpoint. Hence a zero, if found, is the infimum and is unattainable.

## Numerical boundary

[Replay](../experiments/annular_positive_gap.py) with python -m experiments.annular_positive_gap. The adaptive and two Gauss rules split at the envelope switch agree on each root within 2×10⁻¹⁴.

| Calibration | Endpoint threshold | Distance threshold | J(0.295) | J(0.01) |
| --- | ---: | ---: | ---: | ---: |
| Shared | 0.021744 | 0.111948 | −0.00153742 | +0.00029885 |
| Split | 0.002933 | 0.019213 | −0.00089235 | +0.00000693 |

For the shared 0.01 case the endpoint is already infeasible, so the reported integral is only a diagnostic. Both copies are possible from the lowest [DESI effective redshift](../data/desi-dr2-radial.json) through 2.33. Both fail if equality on a continuous band is demanded from 0.01. The split example passes the endpoint test there and fails the distance test.

**Judgments.** Conditional proved-math and computed supporting corollary. The [independent quadrature](../reviews/2026-12-11-transfer/positive-gap.md) confirmed both boundaries. Exact equality ties the compressed predictions for these reconstructed examples with a freely scaled ruler. No finite-precision exclusion or survey-window result follows. The construction requires a tailored potential and displaced matter abundance. No explanatory saving follows. Other rescalings and equality only at discrete points remain distinct feasibility problems.
