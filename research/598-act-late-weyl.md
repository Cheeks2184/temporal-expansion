# 598 · ACT leverage on a late Weyl amplitude

**LV3/O1.** [Registration 6e419c6](../predictions/act-late-weyl.md). Keep the [597 geometry and primary calibration](597-act-restricted-resolution.md). For the broad CMB lensing kernel see [Madhavacheril et al.](https://arxiv.org/abs/2304.05203). Test the response to a ten-percent increase of the Weyl **source amplitude** for z≤1.5, switching off toward z=2.5. This is a projected template at fixed geometry and primary sources, with no change of the underlying density evolution.

## Implementation

Apply the separate [diagnostic patch](../experiments/class-v3.3.4-late-weyl.patch) using the [manifest](../data/act-late-weyl.json). In the CMB lensing source alone replace lcmb_rescale by 1+(lcmb_rescale−1)x²(3−2x), where x is (η−η₂.₅)/(η₁.₅−η₂.₅) clipped to [0,1] using model conformal times. Squaring the projected transfer retains the cross term between the baseline and the change. The Limber approximation above L=10 nominally or 40 on refinement omits general unequal-time interference between shells. The nonlinear prescription, if used, is applied before this change. A uniform source factor 1.1 instead gives a power factor 1.21.

Run python -m experiments.act_late_weyl /path/to/diagnostic/class /path/to/v1.2 with the [driver](../experiments/act_late_weyl.py). [Band archive](../data/act-late-weyl.csv) gives individual predicted powers in 597 order. For each prescription take the shifted vector minus its own baseline and whiten as in 597. The last metric is the length of the difference of these two whitened shifts. It concerns the stability of a predicted contrast. It cannot remove uncertainty in an absolute template.

| Bands | Model | Late linear | Late HM | Difference | Uniform linear | Uniform HM | Difference |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | Vacuum | 3.354 | 3.376 | .0404 | 6.539 | 6.563 | .0372 |
| 4 | Rolling | 3.312 | 3.335 | .0401 | 6.484 | 6.508 | .0371 |
| 10 | Vacuum | 3.677 | 3.763 | .2176 | 7.789 | 7.901 | .2205 |
| 10 | Rolling | 3.631 | 3.715 | .2133 | 7.721 | 7.832 | .2163 |

All shifts clear two with movement between prescriptions below .25. The [independent audit](../reviews/2026-12-12-transfer/act-late-weyl.md) reproduced the archived lengths. Author-run fine zero-deformation replay errors are below 8×10⁻¹³ uncorrected covariance units. Maximum coarse-to-fine length change is .001907 rounded up. No threshold moves. The full-band absolute nonlinear sensitivity in 597 still exceeds one unit.

**Judgments.** Conditional computed supporting corollary. A lensing measurement with this covariance can in principle resolve the imposed late template more readily than the difference between the fixed backgrounds. The [velocity memory argument](599-late-force-memory.md) limits its use to explain the quasar comparison. Source onset, shape and amplitude are assumptions common to both cosmologies. There is no measured residual, validated physical repair, predictive superiority or explanatory saving.
