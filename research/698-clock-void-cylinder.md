# 698 · A finite cell that tolerates arbitrary radial dispersion

**LV2/P2, LV3/O1.** [Protocol 7f0d08d](../predictions/clock-void-cylinder.md). Keep the controlled replacement in [696](696-clock-void-smoothing.md). Let P be transverse separation and Z the observed parallel coordinate. For any one annulus in P and any measurable set in Z, the absolute probability difference is below .0031 for a common additive parallel displacement sampled independently of direction conditional on real radius. In fact the bound works for any common probability mixture over isotropically sampled shells. Neither an rms nor a one-to-one redshift map is required.

At fixed r write L=1+fu w/3. By [694](694-clock-void-envelope.md), the two values ordered as l≤h have

    δ=1−l/h ≤ h−l ≤ .8(.0124)(.8)(1.144)/3 < .0031.

The annulus selects a≤|μ|≤b with μ uniform on [−1,1]. First omit the additive error. In units rh, conditional on positive orientation but without renormalizing for selection, the larger map gives Lebesgue density one on [a,b]. The smaller has density h/l on [al/h,bl/h]. Their equal-mass overlap is max(0,bl/h−a). Thus the maximal absolute event difference is min(b−a,bδ). Reflection handles negative orientation. Averaging the two signs, translating by a common random displacement and mixing over r cannot increase the uniform bound. Conditioning *on acceptance* would divide by the annular probability. The [fine-resolution witness](697-clock-void-rms.md) uses nonseparable sets and does not obey this cell restriction.

## Actual bin geometry in the cold limit

[Woodfinden et al. §3.4](https://arxiv.org/pdf/2205.06258v2) use 30 separation bins and 80 angle bins. A rectangle in those variables need not be a cylinder. For zero additive error a separate bound holds. Write v=|μ| uniform on [0,1]. Observed separation and absolute angle cosine are

    s/r=√[1+(L²−1)v²],    m=L v/(s/r).

The upper preimage endpoint for any cut in s above r scales as (L²−1)^−1/2 before clipping to one. For u>0 its displacement is bounded by

    .5 ln[(h²−1)/(l²−1)] ≤ .5(.00992+.0031/2)<.00574,

using (h−1)/(l−1)=w_high/w_low and ln[(h+1)/(l+1)]≤(h−l)/2. Cuts at or below r are constant up to endpoints. For a fixed m cut the inverse v=m/√[m²+L²(1−m²)] has derivative −v(1−v²) in ln L, so its movement is at most .0031. All endpoints move down with L. Maxima of lower endpoints and minima of upper endpoints inherit the same one-sided bounds. Subtracting and taking positive part therefore costs at most .00574 per cell, also after averaging the two signs for signed angle bins. At u=0 both maps coincide.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-void-cylinder.md). The cold calculation gives no such result for arbitrary additive displacements in the measured coordinates. Empirical transfer needs the actual estimator, dispersion, tracer distributions and covariance. A bound on unnormalized cell probability can be weak compared with the occupancy of a single fine bin. No unavailable likelihood has been scored. Both comparisons retain the same selection, matter profile and gravity and confer no predictive or explanatory preference.
