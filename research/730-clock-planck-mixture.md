# 730 · Predictive loss after discrete calibration averaging

**LV3/O2.** Retrospective [protocol cb8a113](../predictions/clock-planck-mixture.md). Use only [719](719-clock-planck-depth.md)'s calibration archive. Compare normalized predictive densities, averaging the likelihood before taking its logarithm. See [Gneiting and Raftery](https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf) for probabilistic scoring. Apply identical prior weights at the same offsets −.01, 0, +.01 to each refined fit with screened amplitude fixed. Multiply each weight by exp(−Δχ²/2) using only the three PR3 primary blocks and renormalize separately. Treat the training scores as fixed. This is a discrete sensitivity analysis around fitted centers without other parameter propagation. It assumes no additional dependence of the conditional lensing noise on the training sky.

## Computing the expected loss

Let c be the predicted central **residual** at the planning truth (true mean minus central model prediction), a_j the jth displaced residual minus the central residual, and z standard normal noise in the nine whitened coordinates. The negative log density apart from common terms is

    |c+z|²/2 − log Σ_j w_j exp[−a_j·(c+z)−|a_j|²/2].

Subtract the vacuum score from the rolling score. Let r,v now denote the two measured central residuals. For the observation take c=r,v respectively and z=0. For vacuum truth take c=r−v,0. For the null witness add 2.45(r−v)/|r−v| to both of these last c vectors. For either expectation the extra quadratic noise cancels in the difference.

Run `python -m experiments.clock_planck_mixture` with NumPy and SciPy. The [driver](../experiments/clock_planck_mixture.py) integrates each log sum separately over the two-dimensional span of its shifts. Each normal coordinate uses conditional means on 360 cells of width .05 in [−9,9] and both unbounded tails. The Hessian of the log sum is the covariance of the shifts under normalized exponential weights, between zero and .82² times identity by the maximum archive length. Conditional linear terms integrate to zero. Hence substitution underestimates each expected log sum by at most

    .82²[.05²/4+2(9φ(9)+Φ(−9))] < .000421 nat,

using the interval variance bound and both normal tails' second moment per coordinate. Both errors have the same sign, so the difference has the same absolute bound. This controls discretization in exact arithmetic. Doubling the resolution checks floating-point sensitivity.

## Results

| Prior ratio | Grid | Observed loss | Mean at vacuum center | Mean at null witness |
| --- | --- | ---: | ---: | ---: |
| 1/4/1 | Base | .30034 | .04637 | .76636 |
| 1/4/1 | Fine | .29189 | .04523 | .76470 |
| 1/1/1 | Base | .24024 | .03336 | .69195 |
| 1/1/1 | Fine | .23101 | .03084 | .69072 |

All movements are below .011 nat including discretization. The fine central weights in rolling and vacuum order are .8322 and .8337 for the first prior and .5535 and .5562 for the second. The broader discrete prior reduces the observed difference. These are two treatments of one sky.

The witness belongs to the unrestricted Gaussian-mean null of expected excess loss at least .5 nat under both priors. Any size .05 test must have rejection probability at most .05 there. Against the fixed vacuum center the most powerful simple-pair rule thresholds the projection along the shift, so power at that center is at most Φ(2.45−Φ⁻¹(.95))<.78964. This upper bound does not assume the loss itself is normal or that the witness is the closest null. It establishes failure of the registered .80 design requirement, even for tests using the full nine coordinates.

**Judgments.** Conditional computed supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-planck-mixture.md). Doubling the quadrature resolution moved expectations by less than .000002 nat. The review also brackets the witness above .605 nat using Jensen inequalities alone. Neither the nominal expected loss nor the one measured realization establishes a confidence bound on parity. The prediction is a mixture, while the planning truth and the witness have unit Gaussian noise at fixed means. A true prior-predictive mixture, restrictions on plausible means or a different covariance would require a new power argument. The two histories share calibration inputs, prior choices and score conventions. No absolute gate closure, predictive win or explanatory saving follows.
