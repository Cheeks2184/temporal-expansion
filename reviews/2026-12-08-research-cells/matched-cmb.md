# Independent three-block cosmological fit

Astra 6.2 high. Reviewed a3c9121. The referee returned the following report.

**The accelerating mixed lapse fluid clears the registered threshold.** At revision `a3c9121`, I reproduced a χ² improvement of **7.352** over flat ΛCDM for DES-Dovekie, DESI DR2 and the source-matched Planck distance summary. The threshold was 6. CPL improves χ² by **10.883** and fits better than the lapse fluid by **3.532**, with equal parameter counts. [Planck compression, Table I and Eqs. 1–6](https://arxiv.org/pdf/1808.05724v1)

| Model | Supernova χ² | BAO χ² | Planck summary χ² | Total χ² | AIC |
|---|---:|---:|---:|---:|---:|
| Flat ΛCDM | 1634.973 | 12.592 | 3.049 | 1650.614 | 1658.614 |
| Mixed lapse fluid | 1628.154 | 10.797 | 4.311 | 1643.262 | 1655.262 |
| CPL | 1629.487 | 9.584 | 0.659 | 1639.730 | 1651.730 |

The lapse optimum has \(h=0.66820,\ \omega_b=0.022556,\ \omega_c=0.117347,\ y_0=0.61724,\ \kappa=6\) and \(q_0=-0.1343\). The upper \(\kappa\) boundary is active. Most of the gain comes from supernovae. Its Planck contribution is **1.263 worse** than ΛCDM’s. CPL gives \(h=0.67410,\ \omega_b=0.022432,\ \omega_c=0.119041,\ w_0=-0.81946,\ w_a=-0.64521\). Two starts per model converged, and refining the lapse equation-of-state interpolation changed χ² by less than \(4\times10^{-8}\). Using the Appendix means and precision gives a lapse improvement of 7.358.

**The calibration correction matters.** At the registered fiducial point, exact CAMB gives \(\ell_A=301.74166\). Integrating the source’s published radiation and baryon-loading equations gives **301.42485** at the same decoupling redshift. I traced the preliminary control value of 301.44653 to omission of the `+1` in the radiation denominator. The corrected comparison uses the published expression and the physical CAMB drag ruler for BAO. The original exact-CAMB comparison with the Chen vector remains a mismatched diagnostic.

**Relevance is decisive for the registered distance comparison. Novelty is a corollary.** These data distinguish expansion histories. The same homogeneous lapse history occurs in a transient generalized Chaplygin gas. Native Planck chain distances, a full anisotropy likelihood, or a perturbation observable could change the inference about the mechanism. [Prior background model](https://arxiv.org/abs/astro-ph/0507717)
