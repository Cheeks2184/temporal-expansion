# 518 · A finite tidal budget for a single geodesic momentum chart

**LV2/P2.** [Protocol 92c1a00](../predictions/kinetic-focal-band.md). On a supplied smooth spacetime consider the auxiliary congruence of [517](517-moving-momentum-cusp.md). Its utility depends on whether one initial zero-momentum graph remains a single velocity over each event. Use a compact torus of initial labels and a smooth foliation by connected spacelike tori. Assume every normal geodesic from launch exists to and intersects each target leaf exactly once. This does not assume distinct geodesics hit distinct points. Measured proper durations to these leaves must each be at most the tested reference duration. Compare the [Lorentzian Riccati method of Treude and Grant](https://arxiv.org/abs/1201.4249). Here a directional curvature upper bound prevents focusing. A Ricci trace alone is insufficient.

## Matrix comparison

In a parallel orthonormal rest triad let J be the normal Jacobi matrix with J(0)=I and J̇(0) the initial expansion tensor. Use the sign J̈=−R J so that R_ref=−ä/a times identity. Along every ray assume

    J̇(0) ≥ (1−η)H_initial I,     R(τ) ≤ [−ä/a + A 4πGρm] I = r(τ) I.

All reference functions are evaluated in elapsed proper time along that ray. They supply a benchmark, not the local expansion. For every initial unit vector w put l=|Jw|. Until a first zero, l̈≥−rl because the perpendicular velocity squared contributes nonnegatively to l l̈. Compare with j̈=−rj, j(0)=1, j̇(0)=(1−η)H_initial. While j>0 the Wronskian l̇j−lj̇ is nondecreasing from a nonnegative value, hence l≥j. This excludes any earlier kernel of J. Equality with J=jI is possible in the ODE class. It need not solve the specified matter dynamics.

The fixed-proper-time connecting vectors are perpendicular to the geodesics by initial normality and normalization. Varying the end time to hit a clock slice only adds a multiple of the timelike tangent, preserving rank. The intersection map is therefore a local diffeomorphism. Compactness makes it a covering. In a smooth product identification it is homotopic through the intersection maps to the identity. Its degree is one, so the sign-constant local diffeomorphism has exactly one sheet. This rules out a distant overlap as well as a local focal point.

## Numerical calibration

Write j=(a/a_initial)b and use x=ln a on the [402 reference histories](402-lensing-velocity-comparison.md). Then

    b″+(2+H′/H)b′+1.5 A Ωm(a)b=0,   b_initial=1,   b′_initial=−η.

For phase ψ=atan2(−b′,b) unwrapped from atan η the derivative is sin²ψ−(2+H′/H)sinψ cosψ+1.5 A Ωm cos²ψ. It crosses π/2 only upwards. The phase at the endpoint increases strictly with A by the positive integrating factor for its parameter derivative and nonzero forcing on open sets. The first threshold is therefore unique when bracketed. [Replay](../experiments/kinetic_focal_band.py) with python -m experiments.kinetic_focal_band. Direct and phase roots agree within 10⁻¹², and direct integrations 1% below and above each threshold have zero and one crossing respectively.

| Calibration | History | A critical, η=0 | A critical, η=0.5 | b final at A=1, η=0 | b final at A=1, η=0.5 |
| --- | --- | ---: | ---: | ---: | ---: |
| Shared | ΛCDM | 2.123173 | 1.421270 | 0.460676 | 0.156462 |
| Shared | κ=2 | 2.171527 | 1.459358 | 0.471278 | 0.167483 |
| Split | ΛCDM | 2.145764 | 1.439202 | 0.465698 | 0.161726 |
| Split | κ=2 | 2.155967 | 1.447205 | 0.467924 | 0.164029 |

Use the unrounded roots with a safety margin, since rounded-up entries can overstate the sufficient range. Strictly smaller A than the exact threshold suffices through the full reference interval z=2.33 to zero. The control A=1 passes every row. A purely isotropic pressureless density excess δρm=δ ρm with unchanged other stresses adds 4πGρm δ/3 per eigenvalue. Thus δ=3A in that special reading. A trace-free tide can violate the bound even at zero density excess.

**Judgments.** Conditional proved-math and computed supporting corollary. [Independent check](../reviews/2026-12-11-transfer/kinetic-focal-band.md). This addresses graph regularity only. It assumes the metric, curvature envelope, initial expansion, and geodesic coverage. It proves neither the longevity of the coupled solution nor a bound on the probability of caustics in a survey. A fold invalidates this single moving frame, while geodesic transport in phase space can remain regular. Both theories pass the same illustrative control. No empirical, predictive or explanatory preference follows.
