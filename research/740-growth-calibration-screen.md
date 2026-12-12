# 740 · Absolute growth residuals with primary calibration uncertainty

**LV3/O1.** [Retrospective protocol fe992d6](../predictions/growth-calibration-screen.md). A pooled difference in [737](737-growth-pooled-contrast.md) cancels a common normalization. Test absolute agreement instead, reusing the [six DR1 and one DR16 estimators](668-growth-common-null.md) with the same fixed transfer and [primary calibration grid](719-clock-planck-depth.md). As in [Planck VI](https://arxiv.org/abs/1807.06209), changing τ by t and ln A_s by 2t preserves the screened primordial amplitude. At fixed transfer shape the linear density and velocity fields both scale by exp(t), leaving the drag ruler and slope unchanged. This assumes the compressed growth response of [643](643-desi-dr1-amplitude.md).

For each history and run normalize weights proportional to prior times exp(−χ²_primary/2), using [730](730-clock-planck-mixture.md)'s offsets −.01,0,.01. For measured amplitude b and conditional standard error s use twice the smaller weighted tail of a normal mixture with means exp(t) and width s. For the continuous sensitivity maximize this probability over single calibrations by clipping b to the allowed amplitude interval. These per-bin maxima need not occur at one common calibration. The marginal .05/7 family screen uses the union bound without cross-bin independence. The .05/14 sensitivity counts both slope treatments conservatively within history. Neither accounts for historical searches. The mixture assumes its discrete predictive distribution and no further dependence of measurement noise on training.

## Results and failed controls

Run python -B -m experiments.growth_calibration_screen /tmp/te-dr1-gal /tmp/te-dr1-qso.h5 /tmp/te-dr16q with [636's inputs](../data/desi-dr1-galaxy.md), [DR16](../data/eboss-qso-transfer.md) and the [primary archive](../data/clock-planck-calibration.csv). The [driver](../experiments/growth_calibration_screen.py) pairs coarse and fine runs and repeats the fine primary calibration on doubled filter sampling. DR16 theory remains at 668's rounded fine values. The initial two-grid pairing encountered a third DR1 grid. After including it the first precision assertion failed. The replay now lists every precision failure.

| Fine history | DR16, prior 1/4/1 | DR16, equal | DR16, best allowed shift | Smallest DR1 tail across treatments |
|---|---:|---:|---:|---:|
| Rolling | .001911 | .001980 | .002810 | .072938 |
| ΛCDM | .003355 | .003464 | .004883 | .078923 |

Only DR16 crosses .05/7 in every case. At .05/14 both mixtures still flag DR16 for both histories, while the favorable single shift clears ΛCDM only. All decisions repeat. Maximum absolute probability movements across all bins and runs follow in slope-included then slope-marginalized order.

| History | Prior 1/4/1 | Equal | Best shift |
|---|---|---|---|
| Rolling | .000597, .000400 | **.001273, .001052** | .000189, .000002 |
| ΛCDM | .000557, .000364 | **.001178**, .000961 | .000182, .000002 |

Bold entries fail .001 in the DR1 LRG bin at effective redshift .918585. The mixture error guarantee need not hold at each fixed offset. The supremum test protects each allowed fixed offset. Retrospectively varying just the primary weights at fixed doubled-filter growth gives equal-prior movements .001089, .001050, .000999 and .000959 in table order. Refining growth alone therefore cannot be assumed to resolve the issue.

**Judgments.** Conditional computed supporting corollary with [independent review](../reviews/2026-12-12-transfer/growth-calibration-screen.md). The specific DR16 tension survives this limited calibration treatment in both histories. The combined precision requirement fails. The actual DR16 template response, shared training dependence and continuous parameter uncertainty remain open. Neither history gains a predictive advantage on this reused sample. Both use a supplied optical-depth path, primary weights, fixed shapes and the same transfer assumption. No explanatory saving follows.
