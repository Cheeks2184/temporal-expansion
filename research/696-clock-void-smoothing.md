# 696 · Mass transport through a many-to-one redshift map

**LV2/P2 and LV3/O1.** [Protocol 6cf32c5](../predictions/clock-void-smoothing.md). Compare a rolling shell map with the map obtained by substituting vacuum w at the same u and epoch. Hold the rolling f, geometry and real mass profile fixed. The [caustic](695-clock-void-wall.md) prevents using a single inverse in general. Instead compare probabilities of observed sets by transporting each common mass element forward. This uses the usual Gaussian velocity convolution as a deliberately simplified response, with none of the tracer-dependent corrections studied by [Massara et al.](https://arxiv.org/abs/2206.14120).

Inside a compensated radius R, normalize all matter to unit mass. By spherical symmetry t=(q/R)³ is uniform on [0,1] and the signed line-of-sight cosine μ is independently uniform on [−1,1]. Because t=(r/R)³(1−u), one has u≤min(.8,1−t). Apply [694](694-clock-void-envelope.md)'s corrected difference bound. At each mass element the two observed positions share transverse coordinates and differ longitudinally by at most

    |δs| = r |μ| f u |δw|/3 ≤ R |μ| .0124(1.144)u²/3.

Convolve each longitudinal coordinate with an independent Gaussian error of the same width σ=.05 R. The largest event probability difference between two translated normal laws is 2Φ(|δs|/(2σ))−1 by splitting at their midpoint. This is at most |δs|/(σ√(2π)). The absolute difference on any observed set is bounded by the mass average of this conditional bound, even when several shells have the same image. Thus

    TV ≤ .0124(1.144)[.2(.8)²+(.8)³/3]/[6(.05)√(2π)] < .00564.

This controls absolute probability, including for discontinuous bins. Relative errors on small bins and the errors of ratios, galaxy counts and fitted parameters do not follow. The test is independent of the dimensional size of R within the stated Newtonian approximation.

**Rms limitation.** The same proof works for an absolutely continuous common error density with integral of the absolute derivative ≤2/(σ√(2π)), by translation and integration. Rms alone gives no such conditional bound. For any fixed nonzero displacement, a centered three-atom law with mass 1−ε at zero and ε/2 at ±σ/√ε gives conditional variation at least 1−ε for sufficiently small ε. Smooth narrow Gaussian mixtures approximate that discrepancy while retaining the variance by adjusting the separation. This does not prove a failure after averaging a full spherical population. That stronger rms-only question remains open.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-void-wall.md). The 1% absolute probability gate clears for this specified response, with no measured dispersion or fitted void profile. This controls one factor in transferring the calibration under both smooth backgrounds. The same mathematics works with the two histories reversed. Neither empirical adequacy on survey data, predictive preference nor a reduction of independent physical inputs follows.
