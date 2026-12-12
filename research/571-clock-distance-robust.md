# 571 · How much velocity sensitivity can reweighting remove?

**LV3/O1.** [Retrospective design f0a0081](../predictions/clock-distance-robust.md). Keep [570](570-clock-distance-window.md)'s two unsubtracted source velocity matrices A₁,A₂ and original covariance C. No measured magnitudes or new independent observations enter. The matrices test sensitivity, without adding a second copy of peculiar-velocity uncertainty to C.

## A global comparison for linear weights

Let w₀ be 570's matched contrast, with w₀ᵀCw₀=1, w₀ᵀd=L. Constrain w to the same four nuisance nulls and the same response L. Choose columns N spanning the joint null space of all five linear functionals and satisfying NᵀCN=I. Every admissible weight is w₀+Nu. By optimal matching NᵀCw₀=0. Keeping 90% of separation requires ‖u‖²≤r²=.9⁻²−1. Thus one cannot report an apparent reduction by diluting the contrast with additional measurement noise.

For any mixture A=t A₁+(1−t)A₂ and any λ>0, set B=NᵀAN and c=NᵀAw₀. Completing the square bounds the worst velocity variance from below for every feasible w by

    w₀ᵀAw₀−cᵀ(B+λI)⁻¹c−λr².

Indeed the mixture is no larger than the worst variance and adding λ(‖u‖²−r²) can only lower it. Use the stationary point u=−(B+λI)⁻¹c and solve the scalar radius equation. Shrink the step slightly to provide a feasible upper bound. The [driver](../experiments/clock_distance_robust.py) uses whitened QR and checks all five linear conditions, the variance budget and the gap. The lower bound holds even if the chosen mixture is suboptimal.

## Fixed response, narrow margin

Run python -m experiments.clock_distance_robust /path/to/class /path/to/D40 using the same inputs and resolutions as 570. The vacuum matrix alone (t=1) supplies the active lower bound. With λ=.11207854 on the fine grid the lower rms is .24820007309. Both upper and lower round to .24820007, within the required .0001 gap. The corresponding rolling rms is .24666384. Coarse results .24820009 and .24666389 recur to the displayed digits under the fine weights on coarse matrices. Movement is below .002 and both are below .25. The response is .52150027 at variance 1.23456790, so separation on its own noise scale falls to .46935024. The original one-unit leverage requirement still fails.

This pass is fragile to power normalization. At fixed transfer and geometry a common primordial power rescaling by a positive factor a multiplies the optimal worst variance by a, since the full objective scales for every w and constraints are unchanged. Thus a>(.25/.24820007309)²≈1.01456 defeats the rms screen even after reoptimization. This is an algebraic sensitivity, without a probability distribution for calibration errors. Real parameter perturbations can also move the response and nuisance span.

**Judgments.** Conditional computed supporting corollary. An [independent constrained solve](../reviews/2026-12-12-transfer/clock-distance-robust.md) confirms the bound. See [Peery et al.](https://arxiv.org/abs/1808.07772) for constrained velocity weights. Reweighting reaches the stated velocity target for the two nominal calibrations with insufficient leverage to distinguish their distance curves. No claim about the actual residual velocities, a measured fit, independent preference or explanation follows. The window, covariance, nuisance prescription, linear velocity and fixed fits are common design inputs.
