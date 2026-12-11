# 479 · An angular truncation bound for any one restart time

**LV2/P2.** The measured [midpoint errors](478-thermal-matching-memory.md) cannot guarantee accuracy at a different split. Bound the 474 cold-seed response at any one restart and every later endpoint in the same interval. Use the [registered test](../predictions/thermal-uniform-memory.md) at 0ddfc70. Keep the scalar nonrelativistic kernels, exact carry of the cold displacement and velocity, and the entire radial dependence of each retained angular moment. Do not repeatedly truncate during the evolution.

## Bound per pre-split kick

Use the notation of 478. For positive x the spherical Bessel integral representation gives |jℓ(x)|≤x^ℓ/(2ℓ+1)!! and |jℓ′(x)|≤(ℓ+x)x^(ℓ−1)/(2ℓ+1)!! for ℓ≥1 by differentiating the prefactor and phase, using a positive normalized measure on [−1,1]. See [DLMF 10.54](https://dlmf.nist.gov/10.54). At zero take the limits. With H²≥C a⁻³ and C=Ωcb,0 H₀² define

    U = 2k (a_start^(−1/2)−a_end^(−1/2))/(m√C).

Then x+y=kq(b+d)/m≤Uq for every split, kick and readout. For h=x/(x+y), use h^(ℓ−1)(1−h)^ℓ≤4^(1−ℓ). Divide the absolute ℓ term of the projected kernel by b+d. Its radial derivative prefactor m/k divided by b+d becomes q/(x+y). The resulting contribution is bounded by

    Tℓ = (2ℓ+1) (2ℓ+1)! / [1.8 ((2ℓ+1)!!)²]
          × (U²/4)^(ℓ−1) [ℓ + U(2ℓ+2)].

Indeed, with f₀=1/(e^q+1), the derivative in the radial integral satisfies |f₀′|≤e^(−q). The numerator reduces to the integral of q^(2ℓ+1)(ℓ+Uq)e^(−q). The denominator ∫q²f₀dq exceeds 1.8 by the even ten-term alternating partial sum 2Σ(−1)^(n−1)/n³. This uses the full infinite thermal law. The ratio

    T(ℓ+1)/Tℓ = (U²/4) (2ℓ+2)/(2ℓ+1) [1+(1+2U)/(ℓ+U(2ℓ+2))]

decreases in ℓ. When the first omitted ratio is below one, the absolute omitted kernel through order L is bounded by (b+d) times E=T(L+1)/(1−T(L+2)/T(L+1)). This also justifies integrating the tail termwise. No division by an oscillatory thermal characteristic is required.

## Gravity on both sides

Let D=ln(3.2), G=cosh(√1.5 D), r≤r*=0.0047 and |X₀|≤F=1.01²|F₂|. Assume the drag and combined rest-fraction inequalities in 472. From the [474 equation](474-thermal-cold-seed.md) and the ordered-word majorant, |Y|≤F r(G−1)/(1+r), since its series starts with rJ X₀. The pre-split kicks are therefore driven by at most F[1+r*(G−1)], where r* denotes the upper bound. The integral over the earlier cold kernel up to any readout is bounded by 1.5D²/2. The later response to the truncated memory has gain at most G. In units of one incoming wave the restart error is bounded by

    A r* F [1+r*(G−1)] (0.75 D²) G E.

The factors deliberately overestimate both time spans. The memory term itself is the difference in propagated earlier kicks. It is included once before applying the later resolvent. The initial unforced thermal difference is zero here. An independent octupole like [476](476-thermal-octupole.md) is outside the proof.

## Application

The [calculation](../experiments/thermal_uniform_memory.py) checks the maxima of both normalized cubic growth histories (1.0) and the archived rest ratios against the hypotheses. U ranges from 0.7132 to 0.9083. The [six rows](../data/thermal-uniform-memory.csv) give smallest sufficient L of 4, 5 and 6 in increasing angle-cosine order in both fits. Keeping through ℓ=6 gives at most 2.327×10⁻⁵ versus the 2.5×10⁻⁵ allocation. The ℓ=5 upper bound exceeds the allocation at +0.5. That is inconclusive about the actual error. Every midpoint check lies below its envelope to numerical precision. The algebra is conditional on the stated inequalities. Floating-point evaluation of fitted parameters is separate from a formal interval proof.

**Judgments.** Conditional proved-math comparison and computed application, supporting corollary. This limits numerical memory requirements for one physical driver. It does not certify distribution preparation, repeated restarts, all wavenumbers, other vertices or survey accuracy. There is no observational ranking and no new explanation of initial data. GR with the same material and history shares the bound.

## Decision margin and independent challenge

The [independent review](../reviews/2026-12-11-transfer/thermal-uniform-memory.md) reproduced all 198 original bounds. It did not regenerate the input splines. The nominal 2.5×10⁻⁵ target is larger than the smallest measured numerical margin of 2.23157×10⁻⁵ above the 474 threshold. We therefore made a [retrospective margin check](../predictions/thermal-uniform-memory.md). In every feedback word the earliest omitted kick occurs before the split and all subsequent responses occur after it. Extend this positive integral to the whole ordered simplex. The factor 0.75 D² G then becomes G−1 by summing the series starting at one interaction. With common ceilings U≤0.91, G≤2.22, r≤0.0047 and F≤1.89 the [rational calculation](../experiments/thermal_restart_margin.py) bounds the L=6 error below 1.308×10⁻⁵.

The reviewer also identified a separate improvement to L=4. Here is a check retaining the original post-split gain. If z=(END−t)/D, convexity of exp(−t/2) bounds the remaining phase by 0.91 q z. Retaining z^(2ℓ−2) in the kick integral improves the weight by 1/ℓ because ∫₀¹ z^(2ℓ−1)dz=1/(2ℓ). In the derivative term proportional to ℓ, the formerly discarded factor (1−h)[4h(1−h)]^(ℓ−1) for ℓ≥5 is at most (5/9)(80/81)^4<0.53 by maximizing at ℓ=5. The derivative of the phase introduces another h and the mean absolute direction in the Bessel integral. Their combined factor with the previous weight is at most 1/(4√13)<0.07 by the second moment 1/(2ℓ+3). At the common ceiling U=0.91, the relative total is bounded by (0.53+0.07×2U)/(1+2U), since (2ℓ+2)U/ℓ≥2U. Applying this to the geometric tail and dividing by five yields an L=4 bound below 1.690×10⁻⁵. The same rational script checks this from the successive ratios. This would preserve all six final decisions if absolute error of each unsplit reference is below 5.41×10⁻⁶ and the stated hypotheses hold. No such physical error certificate follows from grid agreement. The minimum necessary order remains open.
