# 649 · Does a common primary transfer convention settle the growth intersection?

**LV3/O1.** [Retrospective registration bc76d4c](../predictions/clock-growth-conventions.md). [643](643-desi-dr1-amplitude.md) found that the nominal cold-plus-baryon rolling interval missed the slope-marginalized DR1 interval by about .00005. The DR16 solver in [581](581-eboss-qso-transfer.md) used different helium and neutrino inputs from DR1. Keep the data, geometry definition and thresholds. Recompute the DR16 prediction with the same physical inputs as [620](620-desi-dr1-growth.md). The velocity-divergence rms and derivative of density rms agree for scale-independent linear growing modes obeying the Newtonian continuity equation. With scale dependence the derivative involves a cross moment, so check both. Neither is the exact [quasar estimator](https://arxiv.org/abs/2007.08999).

Run python -B -m experiments.clock_growth_conventions /path/to/class /path/to/DR16 using [620's environment](../data/desi-dr1-qso.md) and [581's files](../data/eboss-qso-transfer.md). The [driver](../experiments/clock_growth_conventions.py) recovers transverse distance in ruler units as (D_V/r_d)/(z D_H/D_M)^(1/3) and radial distance by multiplying by D_H/D_M. Use the two transfer grids, inverse lower Cholesky of the consensus covariance and 584's positive interval calculation. Take the DR1 upper edges from 643. Its lower edges are below unity, while the DR16 lower edges exceed unity.

| Fine prediction | D_M/r_d | D_H/r_d | Density derivative / velocity rms | Minimum b in that order |
| --- | ---: | ---: | ---: | ---: |
| Rolling | 29.961490 | 12.895540 | .37030309 / .37030316 | 1.09431107 / 1.09431084 |
| ΛCDM | 30.005116 | 12.910741 | .37656896 / .37656917 | 1.07895344 / 1.07895283 |

Maximum endpoint movement is below .000031. With all four DR1 coordinates the signed overlap is above .00568 rolling and .01723 vacuum. Marginalizing slope gives above .01232 vacuum. For rolling it gives **+.0000378 to +.0000621** across both proxies and all grids, rounded outward. The central sign reverses relative to 643's original prescription, but the required .0001 margin still fails. Switching between the two growth proxies within the common settings never changes the sign. The input changes have not been isolated one by one.

**Judgments.** Conditional draft pending review. The tiny marginal gap cannot discriminate histories. Both continue to require a growth adjustment to pass the DR16 screen at fixed geometry. No independent observation, physical source of the change, predictive edge or explanatory saving follows.
