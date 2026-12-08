# Does a subluminal lapse fluid improve the DESI distances?

**D3-A.** Fit all 13 DESI DR2 compressed BAO distances with pressureless matter and one additional homogeneous component. The three models, parameter boxes, nuisance scale, covariance and improvement threshold were [committed at 1f828c4](../predictions/mixed-fluid-distances.md) before fitting. The sample and two of its radial estimates were already known. All distance entries are counted once. The release uses fitted acoustic features and an effective redshift for each tracer. Each history is evaluated under that same compression and a common conserved comoving ruler. [DESI DR2](https://arxiv.org/html/2503.14738v3) · [Pinned inputs](../data/desi-dr2-radial.json)

In flat space E²(z)=Ω_m(1+z)³+(1−Ω_m)ρ(z)/ρ₀. For the stable logistic lapse family, ρ/ρ₀=[y₀+(1−y₀)(1+z)^(−3κ)]^(−1/κ), y₀=−w₀, κ≥2. Sen and Scherrer's transient generalized Chaplygin gas has **the identical background** with A_s=y₀ and α=−1−κ. Their barotropic pressure derivative −αw is negative here, whereas the lapse model's scalar propagation speed squared is −w/(κ−1)>0. Distances alone cannot tell which theory supplied this function. Matched k-essence also reproduces the lapse dynamics. [Sen and Scherrer, case 3](https://arxiv.org/abs/astro-ph/0507717v2) · [Lapse stability](101-lapse-fluid.md)

Compute the scale-free vector f of radial, transverse and volume-averaged distances. For the measured vector d and released covariance C, the least-squares scale is S=(fᵀC⁻¹d)/(fᵀC⁻¹f)=c/(H₀r_d). Whiten both vectors with the same Cholesky factor. Fit the residual d−Sf, with no separate H₀ or r_d information. Two global optimizer seeds, box-face checks, quadrature refinement and an independent implementation gave the following minima.

| Model | Ω_m | Other parameters | S | χ² | AIC |
| --- | ---: | --- | ---: | ---: | ---: |
| Flat ΛCDM | 0.29746 | — | 29.52463 | 10.27104 | 14.27104 |
| Mixed lapse fluid | 0.33936 | y₀=0.35000, κ=3.24930 | 31.88586 | 7.59300 | 15.59300 |
| Evolving w(a), CPL | 0.38661 | w₀=−0.17883, wₐ=−2.71668 | 32.85409 | 5.61860 | 13.61860 |

The lapse fluid gains 2.67805 in χ² against the registered threshold of 6. Its best y₀ reaches the lower bound and the total background decelerates today (q₀=+0.153). Retrospectively requiring q₀≤0 moves the optimum to coasting at χ²=7.72449, a cost of only 0.13149. CPL likewise reaches coasting under the restriction, at χ²=6.26179. Thus an accelerating mixed history remains viable and BAO alone supplies no registered material improvement. No Gaussian significance follows from these fitted differences at the Λ boundary. [Executable fit](../experiments/mixed_bao.py) · [Independent parameters and boundary audit](../reviews/2026-12-08-research-cells/mixed-bao.md)
