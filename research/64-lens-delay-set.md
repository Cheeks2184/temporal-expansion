# Which other delays fit the same radio fluxes at the sharp slope?

**Retrospective extension.** After finding that 11.30 and 11.46 days need the same source log-flux slope, we projected the model over all positive delays. A numerical search suggested two interior gaps. Here we derive their endpoints and verify the whole complement with exact arithmetic. Inputs are all sixteen central 22 GHz flux pairs in [Spingola et al., Table 1](https://arxiv.org/abs/1601.03591v1), with the [single repeated source and free epoch gains](63-lensed-flux.md). The constant magnification ratio is free for each model. Fix L at the smallest rate compatible with any delay. The bounds are in observer days.

| Component | Left endpoint | Right endpoint |
| --- | ---: | ---: |
| First | 3.147684357 | 7.579559969 |
| Second | 10.420440031 | 36.732009589 |
| Third | 37.267990411 | Unbounded |

All finite endpoints are included. The gaps describe the inverse problem for exact central values at the stipulated rate. Within the separate reported error boxes every delay admits a constant source. The figure shows the measured flux ratios above and this conditional feasible set below. Table 1 supplies separate flux errors. Figure 5 displays paired ratio error bars on a light curve whose central values differ materially at five epochs. [Published product audit](67-bc214-products.md)

![Sixteen measured ratios and the three compatible delay ranges](lens-delay-set.png)

## Necessary cuts from changes in flux ratio

Let Rₜ be the flux ratio A/B at day t after 24 September, rₜ=ln Rₜ. Define Q=R₅₀/R₅₂, so L=ln Q/4. The log magnification b is constant and |rₜ−b|≤Ld. Taking the extrema forces d≥ln(R₅₀/R₃₂)/(2L).

Four dates i<j<k<l give a different constraint. Expand rᵢ−rⱼ+rₖ−rₗ into eight source values; b cancels. Pair f(i) with f(k−d), f(j) with f(l−d), f(i−d) with f(j−d), and f(k) with f(l). Each paired difference is bounded by L times its time separation. Thus the contrast is at most L(|k−i−d|+|l−j−d|+j−i+l−k).

* For dates (50,52,58,62), let U=R₅₀R₅₈/(R₅₂R₆₂). The right side is L(6+|8−d|+|10−d|). The open gap is (12−ln U/(2L), 6+ln U/(2L)).
* For (21,25,58,62), let V=R₂₁R₅₈/(R₂₅R₆₂). The bound is L(8+2|37−d|). The open gap is (41−ln V/(2L), 33+ln V/(2L)).

## Feasible witnesses on the remaining intervals

Use W=Q^d and encode each source knot s by X=Q^s, with unknown positive label Zₓ=exp(4f(s)). The five finite boundary values of W are exactly (R₅₀/R₃₂)², Q¹²/U², Q⁶U², Q⁴¹/V², Q³³V². Each is rational. For adjacent coordinates X<Y, constrain both Z-label ratios by Y/X. From Q^t/W to Q^t require the exact ratio Rₜ⁴/exp(4b). These finite directed constraints are verified by the same multiplicative relaxation as in the two-delay test.

At the lower cutoff choose exp(4b)=(R₅₀R₃₂)². At seven days use exp b=3.5; at the other checked endpoints 3.6 suffices. The free magnification matters. Every positive date difference is a potential change in knot order. Within each of the three candidate components, check both endpoints and every included order change through day 62. This gives **49 successful rational feasibility checks**. The [offline replay](../experiments/lens_delay_set.py) uses no optimization library or rounded trial delay. Between checks, interpolate b and the log labels at matched knots as the delay varies. The observation equations are affine and the available knot spacings change linearly, preserving the Lipschitz bounds. At a tie both copies of the knot have the same label. Beyond 62 days translate the entire earlier group of knots to the left, keeping the values from day 62. Only the gap between groups grows. Constant or linear interpolation extends the source to the full real line.

The location of both published delays in the second component leaves them indistinguishable by this test. Different source-volume components, finite exposure windows, or a measured covariance of the differential flux error change the problem. A calibration of the source-variation rate itself is also missing.
