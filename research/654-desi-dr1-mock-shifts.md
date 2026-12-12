# 654 · How sensitive is growth feasibility to a modest shift of the template?

**LV3/O1.** [Registration 3d107a4](../predictions/desi-dr1-mock-shifts.md). Retrospective on [636](636-desi-dr1-shape.md) and [643](643-desi-dr1-amplitude.md). [DESI 2024 V §5.3](https://arxiv.org/pdf/2411.12021v5#page=38) motivates a .2 statistical-error stress. The [dedicated mock study](../data/desi-dr1-mock-shifts.md) finds maximum growth shifts .02–.13 in its own statistical units. Neither defines a bound on the released df coordinate. Apply the registered ±.2 times the **packaged marginal** df width at each bin, with independent signs, fixed covariance and all other estimates unchanged. This is sensitivity to a possible change of central value. No systematic is added in quadrature.

For a fixed b every squared residual and full score is convex in the imposed offset, so the two endpoints cover the interval. Invert the 643 tests for each shifted measurement and intersect over signs and bins. Use [636's environment](../data/desi-dr1-galaxy.md) with python -B -m experiments.desi_dr1_mock_shifts /tmp/te-dr1-gal /tmp/te-dr1-qso.h5. The [driver](../experiments/desi_dr1_mock_shifts.py) uses the 643 archive and outward-rounded 649 requirements. These reuse the original sky observations.

| History | Maximum 636 full / conditional slope χ² at unity | Robust b with slope | Robust b omitting slope |
| --- | --- | --- | --- |
| Rolling | 9.48593 / 3.57824 | .93213–1.08392 | .91223–1.07826 |
| ΛCDM | 9.52599 / 3.24280 | .92932–1.08018 | .91377–1.07527 |

Maxima include all grids. Intervals are rounded fine-grid values using standard smoothing and conditioning on **growth last**. Endpoint movements are below .000031. Both original normalizations pass all simultaneous DR1 checks. Neither b=1.10 passes for every shift. The negative ELG estimate displacement sets each upper edge. Against the [649](649-clock-growth-conventions.md) lower requirements the rolling shortfalls exceed .01036 and .01602, respectively. Vacuum retains at least .00122 overlap with slope but misses by over .00365 without it. No shift to DR16 was allowed.

**Judgments.** Conditional computed supporting corollary with [independent review](../reviews/2026-12-12-transfer/desi-dr1-mock-shifts.md). Lack of a common b surviving every allowed error differs from incompatibility for every error. This stress does not measure an actual template bias. It leaves absolute survey validation, predictive advantage and an origin of the normalization unresolved.
