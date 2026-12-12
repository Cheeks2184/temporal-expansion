# 723 · What remains after removing calibration-sensitive lensing directions?

**LV3/O1 and O2.** Retrospective [protocol f4bb3d9](../predictions/clock-planck-invariant.md). Use [719](719-clock-planck-depth.md)'s residuals and both calibration paths. See [Alsing and Wandelt](https://arxiv.org/abs/1903.01473) on removing nuisance sensitivity. Here the response columns are finite differences of whitened predictions. Because the observed sky cancels within each difference they can be computed from the [derived archive](../data/clock-planck-calibration.csv). The choice of test is informed by the results.

For each model take the fine residual at +.01 minus the residual at −.01 divided by two. Remove both such vectors by projecting onto an orthonormal basis for their common orthogonal complement. In the second design remove all four fine shifted-minus-center vectors. Keep the same fine basis at both precisions and for both models. Under the fixed conditional covariance, the resulting coordinates have identity noise. Run python -m experiments.clock_planck_invariant with NumPy and SciPy. The [driver](../experiments/clock_planck_invariant.py) uses singular value decomposition. The smallest-to-largest ratios are .000482 and .0000345, above 10⁻⁷. Near alignment can still amplify errors in the choice of subspace.

| Removed | Remaining bands in basis | Fine center χ² rolling / vacuum | Smallest tail | Largest shift | Center refinement |
| --- | ---: | ---: | ---: | ---: | ---: |
| Two secants | 7 | 7.8318 / 7.8198 | .3476 | .000203 | .00472 |
| Four differences | 5 | 7.5278 / 7.5137 | .1842 | .000106 | .00375 |

Movement bounds round up. Across both grids all nine pairs pass the projected .5 nat and .80 power criteria of [708](708-clock-planck-paired.md). Upper limits are below .01723 and .01260 respectively. The corresponding maximum separation is below .00681 and .00324. Inserting those upper distances in the power formula already gives power above .99999. Power is high because the projected distributions are nearly identical.

The two-secant design retains .7905 and .8457 of the original fine center χ² in rolling and vacuum order, yet only .000400 of squared center separation. Removing all four retains .7598 and .8125 of χ² and .0000873 of squared separation. At base precision the squared separation fractions are .000399 and .0000935. Neither preserves half. Only the second design removes the entire discrete response exactly at fine resolution. No continuous interpolation or prior over optical depth follows.

**Sensitivity.** The review rebuilt the projector on the base grid. The operator distances from the fine projectors were .415 and .892. Rebuilding between grids changes the center vectors by more than .05 in both designs. Holding either projector fixed preserves the qualitative loss of discrimination. The table measures solver refinement for a common statistic only.

**Judgments.** Conditional computed supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-planck-information.md). The absolute residual shape passes in the retained space. This conditional agreement discards most information separating the two histories and cannot certify the omitted amplitude or the full likelihood. Both models use the same estimator and carry the same calibration uncertainty here. No predictive or explanatory advantage follows.
