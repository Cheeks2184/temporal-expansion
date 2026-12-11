# 489 · Vacuum averaging and a false numerical failure

**LV2/P1.** The absolute bounds in [484](484-weak-vacuum-average.md) were inconclusive. Independently reproduce its [reviewer's complex contour integral](../reviews/2026-12-11-transfer/weak-vacuum-average.md) by real integration with u=1/y. Retain exactly one collision and the same frozen background. For each gap k=αrᵢⱼ the signed correction is

    (Bᵢⱼ/k) ∫₁⁄₆₅^∞ sin(ku) u⁻⁵ f(1/u)[1−f(1/u)] d(1/u) du,

where d is the reconstructed function in 484 and f is the equilibrium occupation. The inverse fifth power includes the measure, sinc denominator and Jacobian. Use sine-weighted finite panels and a Fourier tail starting at u=1 or 2, with warnings fatal. Estimated quadrature errors are diagnostics. [Driver](../experiments/weak_inverse_phase.py).

**First test failed.** The [77439aa registration](../predictions/weak-inverse-phase.md) reproduced +0.00333035756 at α=100 in dimension 12 and a result consistent with zero at 1000. However, [dimension 8 to 12](../data/weak-inverse-phase.csv) changed the former by 0.00010906, above 0.0001. Keep this failure.

**Finer test passed.** The [2292e2e registration](../predictions/weak-phase-refinement.md) uses dimensions 12,16,20 with collision orders 24 and 32. Both successive changes are below 1.19×10⁻⁶. The relative reconstruction error on the QR nodes is below 7×10⁻¹⁴. At order 32 and dimension 20 the correction at α=100 is +0.00333151 per frozen e-fold, 8.326% of the fast reading. At 1000 its magnitude is below the numerical error estimate, about 3.1×10⁻¹². By comparison, inserting the sinc factors directly on the 256 basis nodes at 1000 yields −0.00433014, over 10.8%. Increasing radial dimension alone leaves that error intact. [Twelve rows](../data/weak-phase-refinement.csv) · [Independent recalculation](../reviews/2026-12-11-transfer/weak-inverse-phase.md)

**Judgments.** Conditional computed supporting corollary. Both refined signed phase tests meet 10% for these projected sources. Neither absolute envelope passed. Neither procedure tests a changing refractive basis, a finite physical collision rate or a measured abundance. The predictions tie at identical inputs and explain no new postulate. A cooling calculation must resolve momentum-dependent phases or independently validate its averaging prescription.
