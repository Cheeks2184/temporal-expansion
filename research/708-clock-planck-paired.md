# 708 · Paired potential-power loss and the achievable precision

**LV3/O2.** Retrospective [protocol e28c4b4](../predictions/clock-planck-paired.md). The rolling base residual was already visible. Use [707](707-clock-planck-pp.md)'s fixed conditional predictions and [663](663-act-paired-loss.md)'s previous three margins. No new independent observation enters.

Under the assumed conditional law take whitened data Y with mean t and identity covariance, fixed rolling and vacuum predictions r and v, and d=‖v−r‖. Then the rolling excess negative log likelihood L=(‖Y−r‖²−‖Y−v‖²)/2 is normal with standard deviation d. The one-sided 95% upper limit on its expectation is L+1.644854d, using the full quantile internally. Under vacuum truth the expectation is d²/2, giving probability Φ(m/d−d/2−1.644854) of clearing margin m. A common shift of the conditional true mean by norm s changes the expectation by at most ds, attained along the contrast. This statement fixes the predictions and covariance.

Run python3 -m experiments.clock_planck_paired. The [driver](../experiments/clock_planck_paired.py) uses the difference of the archived whitened residuals to recover the prediction contrast up to sign. The common conditioning sky cancels from this difference because the release covariance is fixed.

| Precision | d | Loss in nats | Upper limit | Power at .5 | At .125 | At .03125 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Base | .369210 | .385298 | .992595 | .31732 | .06799 | .04051 |
| Refined | .368723 | .376562 | .983057 | .31804 | .06808 | .04054 |

Every upper limit misses its margin. Every power misses .80. Changes are below .01, with upper-limit movement .009538 rounded up. At refined precision even decreasing the observed upper limit to .5 by shifting Y alone requires a favorable shift of at least 1.310 covariance units. Allowing unknown bias adversarially only weakens a uniform guarantee. These are not measured shifts.

**Judgments.** Conditional computed supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-planck-pp.md). The absolute passes remain intact. These bands are insufficient for the proposed comparative certificate. Failure to clear the margin does not establish inferiority. Shared training, estimator response and uncertainty remain outstanding even if one adopts looser margins. There is no additional physical derivation from the same calibration inputs.
