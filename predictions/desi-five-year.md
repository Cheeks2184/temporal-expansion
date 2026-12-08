# Frozen five-year DESI distance forecast · 8 December 2026

The fitted parameters and background models of [note 105](../research/105-calibrated-distances.md) are frozen before publication of the five-year dark-energy results. Use all independent combined all-tracer radial, transverse or volume-distance coordinates released by the collaboration with effective 0<z≤2.5 and an applicable joint covariance. Use one consensus vector; do not add its individual-tracer constituents. Use published window functions when provided. The collaboration expects results in 2027 and is continuing observations into 2028. [DESI status](https://www.desi.lbl.gov/2026/04/15/desi-surpasses-original-five-year-survey-goals/) · [Publications](https://data.desi.lbl.gov/doc/papers/)

| Forecast at z=0.51 | D_M/r_d | D_H/r_d |
| --- | ---: | ---: |
| Flat ΛCDM | 13.33548 | 22.56460 |
| Mixed lapse fluid | 13.32289 | 22.49201 |
| CPL | 13.26842 | 22.37683 |

The [frozen parameters](desi-five-year-curves.json) and [evaluator](../experiments/five_year_distances.py) supply all other redshifts and D_V/r_d. Use the common recombination conventions and the physical sound horizon at drag. Do not refit parameters, select favorable bins or re-profile a ruler. The numerical ordering is a point forecast. No parameter-posterior band or forecast measurement accuracy is implied.

**Scores.** The year-five vector y₅ will share observations and sample variance with the year-three vector y₃ used for training. For a validated joint Gaussian covariance, predict each model's conditional mean f₅+C₅₃ C₃₃⁻¹(y₃−f₃), using the entire original 13-coordinate training vector and the collaboration's corresponding year-three definition. Use the same positive-definite conditional covariance V=C₅₅−C₅₃ C₃₃⁻¹C₃₅ for all models. The score is the conditional residual's squared Mahalanobis length using V. Compare ΛCDM score minus lapse score, with +6 or more counted as a material improvement and −6 or less as materially worse. Report the analogous CPL comparisons. A plug-in score with parameters estimated from y₃ carries no preassigned significance. The pre-existing DR2 χ² is never added to this score.

A separate genuinely independent future-only release can use its own covariance and unconditional means if shared modes and calibration are negligible or included. For the nested release require collaboration cross-covariance or validated shared-realization mocks and compatible tracer/windows. Without that information, publish descriptive residuals and leave the registered conditional score unevaluated. Post-freeze curves from a native-chain or full-spectrum analysis receive separate labels. [Covariance precedent](https://arxiv.org/html/2602.18761v1) · [Independent score review](../reviews/2026-12-08-research-cells/year-five.md)
