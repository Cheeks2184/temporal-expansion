# 584 · Are the two growth windows mutually incompatible?

**LV3/O1.** [Retrospective registration f16db7d](../predictions/eboss-wigglez-amplitude.md). Use the original [WiggleZ](535-wigglez-growth-geometry.md) and [quasar](581-eboss-qso-transfer.md) releases, retaining all within-survey covariances. Ask only for simultaneous passage of the previously declared descriptive screens. Neither a joint likelihood nor independent surveys are assumed.

For each survey whiten in geometry-first order by inverse lower Cholesky. Let x be the geometry residual, y the remaining conditional growth residual at amplitude one and u the whitened growth part of the prediction with its geometry entries set to zero before transformation. The residual at amplitude b is y+(b−1)u. Its squared norm must be at most the smaller of the conditional cutoff and the full cutoff minus ‖x‖². The minimum occurs at b₀=1−uᵀy/‖u‖². Subtract the minimum from the budget and divide by ‖u‖² for squared half-width. The [driver](../experiments/eboss_wigglez_amplitude.py) checks the boundaries against the original covariance. Run python -m experiments.eboss_wigglez_amplitude /path/to/class /path/to/DR16 with 581's inputs. Maximum endpoint movement .00002521 is below .001.

| History | WiggleZ | Quasars | Intersection |
| --- | --- | --- | --- |
| Rolling total | .85428–1.21759 | 1.09918–1.42208 | 1.09918–1.21759 |
| Rolling cb | .85064–1.21242 | 1.09440–1.41589 | 1.09440–1.21242 |
| ΛCDM total | .83052–1.18507 | 1.08374–1.40126 | 1.08374–1.18507 |
| ΛCDM cb | .82699–1.18005 | 1.07904–1.39519 | 1.07904–1.18005 |

Every intersection excludes one and includes 1.10. Even the intersection across all four rows is nonempty. This is feasibility at fixed shape and distance, without uncertainty on the template or any inference that the growth mechanism actually supplies this factor. The [microwave check](583-eboss-qso-power.md) examines particular changes of the primordial power and reionization. It does not exhaust mechanisms for modifying the transfer.

**Judgments.** Conditional computed supporting corollary. A single adjustable growth normalization suffices for these two survey screens in both models. This does not establish a fit to all probes. There is no independent predictive gain or explanation for that normalization. It would be an additional assumption if freed from the primary calibration. [Independent review](../reviews/2026-12-12-transfer/eboss-wigglez-amplitude.md)
