# 558 · Exact price of an unmeasured velocity tail

**LV2/P2.** [Registration d149a32](../predictions/cold-velocity-moments.md). Retain [557](557-cold-stress-transfer.md)'s common planar dynamics and uniform transverse positions. Compare with [Seljak and McDonald](https://arxiv.org/abs/1109.1888) on velocity moments in redshift space. Let W be physical transverse velocity at evaluation with any symmetric law independent of the planar state. Both alternatives have the same rms σ. Free transverse decay carries equal dispersions back through the whole common finite history. The density, momentum and complete second moment fields therefore agree between alternatives throughout, including through any admissible planar continuation. The position mapping still multiplies their common nonzero transverse-free redshift mode by

    C=E cos(b W),    b=|k n_x n_y|/(aH).

This example concerns a coherent mass Fourier amplitude, without galaxy weighting or light-cone evolution.

## Sharp bounds

Take b>0 and t=bσ≤π. Put X=b²W² and g(X)=cos √X. Its second derivative for positive X is (sin u−u cos u)/(4u³) at u=√X, nonnegative up to π by differentiation of the numerator. The tangent at t² stays below g even beyond π² since it is nonincreasing and there lies below −1. This gives the Rossberg lower bound (see [Hu and Lin, Eq. 5](https://doi.org/10.1016/j.jmaa.2005.01.042)). Thus C≥cos t, attained by equiprobable ±σ. Without a cap C≤1 is attained by probability t²/(2π)² split at ±2π/b with the remainder at rest.

If |W|≤V and t≤B=bV≤2π, the upper bound becomes

    C≤1−(σ/V)²(1−cos B).

Indeed (1−cos u)/u² decreases up to 2π by the decreasing nonnegative sinc of u/2. The chord is attained by splitting probability σ²/V² equally at ±V and retaining the rest at zero. For B≥2π the uncapped optimizer fits. Mixtures preserve the variance and fill the entire interval. At b=0 every law gives C=1.

## Size of the ambiguity

At z=0 and |n_x n_y|=1/2, b=k_h/200 in inverse km/s for numerical k_h in h/Mpc. The [rational replay](../experiments/cold_velocity_moments.py) brackets each difference by the alternating cosine series. Run python -m experiments.cold_velocity_moments. The width below is relative to the common amplitude without transverse velocities. Set σ=300 km/s.

| k_h | V=600 km/s | V=1500 km/s | No cap |
| ---: | ---: | ---: | ---: |
| .05 | .00000396 | .00003149 | .002812 |
| .10 | .00006305 | .00049648 | .011229 |
| .20 | .00099742 | .00749300 | .044664 |

Entries round up. Both capped examples pass .01 throughout. Uncapped ambiguity exceeds .01 at .10 and .20. The no-cap optimizer uses speeds of about 25133, 12566 and 6283 km/s in row order. These are Newtonian mathematical controls. No evidence for such a tail, or for a hard cap, is implied. Even an arbitrary narrow continuous approximation to the discrete examples would need a separate check of support and variance.

**Judgments.** Conditional proved-math supporting corollary after [independent challenge](../reviews/2026-12-12-transfer/cold-velocity-moments.md). A second moment alone can miss the redshift response while the entire gravitational stress evolution agrees. The same ambiguity and its reduction below the registered tolerance by either example cap apply to both backgrounds. Neither the dispersion nor its support is derived or measured here. There is no survey exclusion or comparative advantage.
