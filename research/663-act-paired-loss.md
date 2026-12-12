# 663 · Can a single ACT sky certify comparable fixed predictive loss?

**LV3/O2.** [Protocol 4257e42](../predictions/act-paired-loss.md). Keep the measured [ACT powers](../data/act-lensing-resolution.json) blinded. Use [597](597-act-restricted-resolution.md)'s two sets of fixed mean predictions and whitening, applying the same map to truth, predictions and mock sky. Treat that metric as exact inverse covariance for this design exercise. Also omit its finite-simulation correction consistently. The Gaussian noise model is a planning assumption. Neither solves the shared-primary covariance problem.

## Paired scores

Let v,r be the whitened vacuum and rolling predictions and Y a single hypothetical unit-covariance normal vector with mean t. The rolling minus vacuum negative log score in natural units for the whole block is

    L = (v−r)·[Y−(v+r)/2].

Its expectation ℓ is the same expression at t, and its standard deviation is d=‖v−r‖. The cancellation of quadratic noise matters. Under vacuum truth ℓ=d²/2. For d>0 a one-sided 95% upper limit falls below a margin m with probability Φ((m−ℓ)/d−z₀.₉₅). Thus the margin needed for 80% power is ℓ+d(z₀.₉₅+z₀.₈). To give uniform power on a convex hull, maximize ℓ over its vertices. The hull restricts alternatives for planning. The confidence procedure itself allows arbitrary t.

For any true mean with ℓ<m the test is also most powerful among tests of size at most .05 on the entire null half-space. Move t by (m−ℓ)(v−r)/d² to the nearest null mean. The simple normal likelihood ratio for this pair is monotone in −L and the same threshold attains size .05 there. This is the standard Neyman–Pearson argument. Restricting the null itself to the forecast hull would ask a different and possibly vacuous question.

## Replay

Use python -B -m experiments.act_paired_loss /path/to/v1.2 with [597's archived means](../data/act-restricted-resolution.csv) and the two hashed geometry files. The [driver](../experiments/act_paired_loss.py) compares linear and HMcode predictions separately. For the stress columns the hypothetical true sky ranges over the hull of all four means, scaled at the endpoints of one common power allowance. Predictions do not move with the true sky. Entries are fine corrected probabilities at m=.5 nat.

| Bands and pair | Vacuum truth | Hull | ±1% | ±2% | Required nat at ±1% |
| --- | ---: | ---: | ---: | ---: | ---: |
| 4 linear | .5582 | .5109 | .3878 | .2752 | .7932 |
| 4 HMcode | .5626 | .5626 | .4386 | .3204 | .7579 |
| 10 linear | .3966 | .2012 | .1126 | .0561 | 1.1650 |
| 10 HMcode | .3813 | .3813 | .2494 | .1467 | 1.0031 |

No case reaches .8 even for the largest registered margin. At .125 and .03125 nat all vacuum-truth powers stay below .10 and .05 respectively. These margins correspond to costs of moving a correct mean by one half and one quarter of a noise unit. In some cases even the expected excess at vacuum truth exceeds the smallest margin. Grid changes in all probabilities and required margins stay below .00073 and the uncorrected analysis changes no decisions. No post hoc increase of the margin is adopted.

**Judgments.** Conditional computed supporting corollary with [independent review](../reviews/2026-12-12-transfer/act-paired-loss.md). Weak separation in 597 and limited precision for bounding loss coexist. This prospective power failure does not say either sky model fails, nor that a realized limit cannot pass. The test uses fixed trained predictions, with no parameter propagation, empirical covariance validation or physical bound on shape error. It closes no absolute or comparative gate and provides no predictive or explanatory advantage.
