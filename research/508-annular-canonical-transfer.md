# 508 · How far can the local canonical copy extend?

**LV2/P3.** [Registration fa1efc1](../predictions/annular-canonical-transfer.md). The [502 review](../reviews/2026-12-11-transfer/equal-density-pressure.md) copied one ratio at fixed dust abundance. Following the [dark degeneracy](https://arxiv.org/abs/0908.3197), allow the homogeneous dust abundance to change. Use the same Einstein equations, flat background, dust markers and launch geometry as [499](499-expanding-compensated-annulus.md), in the late dust-only approximation. The inhomogeneous mass excess and compensating deficit are unchanged. Use present critical density units for stresses and rescale the canonical field by the square root of that density, so q² is its normalized enthalpy for q=φ̇. Put m=Ωm, d=1−y, Fd=(1−m)d and F=m+Fd at a=1, with m,y strictly between zero and one.

## Local match

Set φ and q uniform initially. In the dust frame the field equation is q̇=−θq+D²φ−V′. The expansion difference starts at cubic order. By time differentiation all scalar coefficients through cubic order are uniform, so the first varying force is −qΔθ. Integrating gives Δq=qZ+O(τ⁵) and Δφ=O(τ⁵) for the [502 compression](502-equal-density-pressure.md). Thus both scalar energy and pressure respond by q²Z. Dust contributes only to energy. Fixing total density and pressure fixes F, so matching the equal-time ratio requires

    q²=y Fd,     m* = F−q² = m+(1−m)d²,     V=q²/2+y(1−m).

The shift increases the dust density and preserves the constraints. The second ratio requires ṗ=3θyFd because ρ̇=−θF. With ṗ=−θq²−2qV′ choose V′=−2θq. Both ratios now match. Changing the dust assignment is essential. This construction preserves neither independently known matter abundance nor the rolling propagation speed.

## Exact expansion

The homogeneous [restricted history](131-induced-volume.md) has H²/H₀²=m/a³+(1−m)/√S with S=y+d a⁶. Match this function with conserved dust m* and the scalar. Differentiating the Friedmann equation fixes

    q²(a)=(1−m)d a⁶/S^(3/2) − (m*−m)/a³.

The sign is that of (a⁶/S)^(3/2)−d, strictly increasing. The single zero is at a*=[y d^(2/3)/(1−d^(5/3))]^(1/6). Below it no real canonical velocity exists. At the zero a differentiable q requires d(q²)/dt=0, incompatible with this simple zero for H>0. On the positive interval integrate dφ/da=q/(aH) with either sign, then set V=H²/H₀²−m*/a³−q²/2. Monotonicity makes this smooth locally and conservation yields the scalar equation and required slope at launch. The comparison is between background histories plus local initial coefficients. It does not identify the later inhomogeneous developments.

[Replay](../experiments/annular_canonical.py) at the rounded [402 points](402-lensing-velocity-comparison.md), using python3 -m experiments.annular_canonical.

| Calibration | m* | a* | z* | required q² at a=1/2 |
| --- | ---: | ---: | ---: | ---: |
| Shared | 0.332621 | 0.812251 | 0.231146 | −0.201243 |
| Split | 0.304376 | 0.738313 | 0.354439 | −0.027740 |

**Judgments.** Conditional proved-math and computed supporting corollary. See the [independent differentiation and endpoint check](../reviews/2026-12-11-transfer/canonical-transfer-and-momenta.md) and [canonical reconstruction](https://arxiv.org/abs/astro-ph/9810431). Both exact transfers fail by z=1. Observational adequacy within measurement errors remains open for both models. No measured local ratios or withheld scores enter. The scalar trades the clock constraint, reference volume and charge for adjusted conserved matter, a field state and a reconstructed potential. This provides no independent explanation. A general kinetic law, energy exchange or additional stress changes the test.
