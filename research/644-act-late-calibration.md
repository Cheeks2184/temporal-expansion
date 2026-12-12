# 644 · How accurately must the lensing power scale be known?

**LV3/O1.** [Protocol 1f6aec8](../predictions/act-late-calibration.md). Use only the [ACT covariance and windows](../data/act-lensing-resolution.json), [baseline predictions](../data/act-restricted-resolution.csv) and [shifted predictions](../data/act-late-weyl.csv). Keep the measured powers blinded. The imposed [598](598-act-late-weyl.md) late source change is a ten-percent deformation after nonlinear processing. It is distinct from the growth multiplier in 643. The comparison asks for a single set of weights that works for both backgrounds and both nonlinear prescriptions without knowing which is correct.

## Geometry

Whiten the n leading powers by inverse lower Cholesky times √[(790−n)/791] as in [597](597-act-restricted-resolution.md). Let A and B be the convex hulls of the four unshifted and four shifted vectors respectively, each evaluated at both extremes of a relative power calibration ±e. Independent extremes implement worst-case separation with unknown calibration under either hypothesis. They do not represent two different detector gains operating simultaneously.

For ‖w‖≤1 the worst projected gap is min w·(b−a) over b in B and a in A. Linear extrema are unchanged by convexification. Any mixture pair gives an upper bound ‖b−a‖ on the optimal gap. At the nearest pair with positive distance the normalized difference attains it, by taking the inward derivatives of squared distance along each hull. If they overlap the optimum is zero. This is standard [maximum-margin geometry](https://www.robots.ox.ac.uk/~cvrg/bennett00duality.pdf). The use here compares a uniform bound on the mean contrast to a design threshold. No noise quantile is inferred.

## Results

Run python -B -m experiments.act_late_calibration /path/to/v1.2 with NumPy 2.5.5 and SciPy 1.18.1, single thread. The [driver](../experiments/act_late_calibration.py) normalizes feasible mixture weights and explicitly projects all vertices. It requires the resulting bounds to differ by less than .00001 even during bisection. The first auxiliary trial at e=.5 failed this tolerance despite optimizer success. The registered .05 test already gives an upper bracket below two. Nested hulls ensure monotonicity, so there is no need for more distant evaluations.

| Bands, fine grid | Fixed | ±1% | ±2% | ±5% | Critical e bracket |
| --- | ---: | ---: | ---: | ---: | ---: |
| 4 | 2.9684 | 2.3304 | 1.7046 | .3042 | .0152435–.0152443 |
| 10 | 3.1359 | 2.4702 | 1.8117 | .4398 | .0171226–.0171235 |

All stress-point movements are below .002 and critical widths move by less than .000022. Both grids pass the two-unit requirement through 1% and fail from 2% among the four tests. At 1%, adding an arbitrary displacement ball of radius s to each hull costs up to 2s on the same normalized contrast. On the fine grid s=.165 and .235 respectively still suffice. The first four are the prefix that passed the earlier linear movement check. The extra six have no such absolute calibration guarantee.

**Judgments.** Conditional computed supporting corollary with [independent review](../reviews/2026-12-12-transfer/act-late-calibration.md). The widths are required tolerances for the specified template family, not measured ACT uncertainties. The hulls do not cover arbitrary baryon or nonlinear response, training uncertainty or primary-sky correlations. This is blind design evidence only. Neither history acquires a predictive advantage or explains the imposed late force. The measured growth discrepancy is not resolved by this calculation.
