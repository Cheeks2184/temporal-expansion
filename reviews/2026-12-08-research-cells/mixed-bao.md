# Independent full-covariance BAO analysis

Astra 6.2 high. Reviewed 1f828c4. The referee returned the following report.

**The mixed lapse fluid improves DESI DR2 BAO χ² by 2.678, below the registered threshold of 6.** At revision `1f828c4`, I verified both input hashes, retained the full 13×13 covariance, and analytically profiled the positive common scale \(S=c/(H_0r_d)\). Three independent optimization starts agreed to \(10^{-9}\) in χ². I checked every parameter-box face and reproduced the best-fit values using adaptive quadrature. [DESI DR2](https://arxiv.org/html/2503.14738v3)

| Model | Best-fit shape | \(S\) | χ² | Registered AIC |
|---|---|---:|---:|---:|
| Flat ΛCDM | \(\Omega_m=0.297462\) | 29.52463 | 10.27104 | 14.27104 |
| Mixed lapse fluid | \(\Omega_m=0.339357,\ y_0=0.350000,\ \kappa=3.24930\) | 31.88586 | 7.59300 | 15.59300 |
| CPL | \(\Omega_m=0.386606,\ w_0=-0.178833,\ w_a=-2.71668\) | 32.85409 | 5.61860 | 13.61860 |

The lapse-fluid optimum reaches the lower \(y_0\) boundary and gives **present deceleration**, \(q_0=+0.1532\). The registered domain permits that outcome. In a retrospective check requiring \(q_0\le0\), the lapse optimum moved to coasting with χ²=7.72449, a cost of only 0.13149. The analogous CPL fit gave 6.26179 at coasting. BAO alone leaves accelerating mixed models viable.

**Relevance is decisive for the registered BAO comparison. Novelty is a corollary.** Sen and Scherrer studied the identical homogeneous density law as their transient generalized Chaplygin gas, with \(A_s=y_0\) and \(\alpha=-1-\kappa\). Background distances cannot distinguish those origins. Their barotropic adiabatic derivative and the lapse model’s scalar propagation speed differ, making perturbations a distinct test. The DR2 result uses previously inspected distances and supplies no calibrated significance for selecting the lapse mechanism. [Sen and Scherrer, case 3](https://arxiv.org/abs/astro-ph/0507717) · [Lapse perturbation dynamics](https://arxiv.org/abs/1903.09897)
