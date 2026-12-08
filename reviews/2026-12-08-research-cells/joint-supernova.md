# Independent DES and DESI likelihood replay

Astra 6.2 high. Reviewed 3b4c986. The referee returned the following report.

**The accelerating mixed lapse fluid crosses the registered threshold.** At revision `3b4c986`, its joint DES-Dovekie and DESI DR2 fit improves χ² by 7.604 over flat ΛCDM. The threshold was 6. The observed advantage over the two-parameter CPL history is only 0.446 in χ². Both evolving histories remain competitive. [DES-Dovekie analysis, Table 10](https://arxiv.org/html/2511.07517v2) · [DESI DR2](https://arxiv.org/html/2503.14738v3)

| Model | Present \(q_0\) | SN χ² | BAO χ² | Joint χ² | AIC |
|---|---:|---:|---:|---:|---:|
| Flat ΛCDM | −0.541 | 1634.0455 | 11.2323 | 1645.2778 | 1651.2778 |
| Mixed lapse fluid | −0.103 | 1628.0705 | 9.6030 | 1637.6736 | 1647.6736 |
| CPL | −0.368 | 1629.5368 | 8.5831 | 1638.1199 | 1648.1199 |

The lapse optimum has \(\Omega_m=0.311669,\ y_0=0.584086,\ \kappa=6\), at the upper registered \(\kappa\) boundary. CPL gives \(\Omega_m=0.314159,\ w_0=-0.843437,\ w_a=-0.535708\). Removing the acceleration restriction leaves every optimum unchanged. Profiling SN alone gives \(\Omega_m=0.330317\), agreeing with the collaboration’s \(0.330\pm0.015\). Four-start fits and independent quadrature and ODE distance calculations agree within \(10^{-8}\) in χ². The official likelihood confirms that the packed matrix already contains the full statistical and systematic **precision**. [Pinned likelihood code](https://github.com/des-science/DES-SN5YR/blob/c9a4fcafc4cbd19bd750dee47fc76194a45c181f/5_COSMOLOGY/Dovekie_cosmosis_likelihood.py)

**Relevance is decisive for this distance comparison. Novelty is a corollary.** Sen and Scherrer previously studied the same background law for a transient generalized Chaplygin gas. The measured gain establishes a property of the expansion history under the specified covariance, calibration and nuisance treatment. Identifying its gravitational origin requires an observable that distinguishes the two models, such as their perturbation response. [Sen and Scherrer](https://arxiv.org/abs/astro-ph/0507717)
