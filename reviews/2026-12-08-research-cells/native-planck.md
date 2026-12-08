# Independent native Planck-chain review

Astra 6.2 high. Reviewed 4eb4717. The referee returned the following report.

**The native Planck chain confirms the registered distance result.** At revision `4eb4717`, the accelerating mixed lapse fluid improves joint χ² over flat ΛCDM by **7.306**, above the threshold of 6. CPL improves it by **10.882** and fits better than the lapse fluid by **3.575** at the same parameter count.

| Model | Supernova χ² | BAO χ² | Native Planck χ² | Total χ² | AIC |
|---|---:|---:|---:|---:|---:|
| Flat ΛCDM | 1634.940 | 12.593 | 3.044 | 1650.577 | 1658.577 |
| Mixed lapse fluid | 1628.157 | 10.806 | 4.307 | 1643.270 | 1655.270 |
| CPL | 1629.486 | 9.564 | 0.646 | 1639.695 | 1651.695 |

The four chains contain 24,497 rows with total weight 55,091 and specify `burn_removed=T`. Their weighted means are \(R=1.7506385\), \(\ell_A=301.76070\), and \(\omega_b=0.02235975\). The native \(100\theta_*=1.0410875\) passes the official acoustic-angle control. The two reconstructions of comoving distance agree to \(1.13\times10^{-6}\) fractionally across all rows. Every individual chain half lies within 0.108 marginal standard deviations of the pooled mean. Omitting another 30% of each chain changes the lapse improvement to 7.314. The archive’s SHA-256 is `52cf6793f14e250ffc1436ce7f6fe6d92f6a066c433ec9efc66e4178f3d45a1f`. [Official Planck chain release](https://irsa.ipac.caltech.edu/data/Planck/release_3/ancillary-data/cosmoparams/COM_CosmoParams_base-plikHM-TTTEEE-lowl-lowE_R3.00.zip)

The lapse optimum has \(h=0.66826,\ \omega_b=0.0225533,\ \omega_c=0.117418,\ y_0=0.61813,\ q_0=-0.1351\), with \(\kappa=6\) at the registered upper boundary. Its Planck contribution is 1.264 worse than ΛCDM’s. I independently extracted the native compression and reused the previous referee’s separate CAMB and low-redshift likelihood implementation. Two optimization starts per model agreed to better than \(10^{-7}\) in χ².

**Relevance is decisive for D40’s calibration check. Novelty is a corollary.** The native-chain comparison uses the same Planck sky and retains the base-ΛCDM posterior and primary-spectrum transfer assumptions. A perturbation observable is needed to distinguish the lapse model from its previously published background equivalent. [Planck cosmological parameters](https://arxiv.org/abs/1807.06209) · [Sen and Scherrer](https://arxiv.org/abs/astro-ph/0507717)
