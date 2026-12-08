# Independent acoustic convention check

Sol 6.2 high. Reviewed 2ca819c. The referee returned the following report.

**The registered transfer fails the acoustic-scale convention check.** Chen, Huang and Wang used the Planck chain’s numerical decoupling redshift for Table I, with approximate radiation and sound-speed formulas. At the same numerical \(z_*=1089.9212\) in a synthetic flat ΛCDM background, those formulas give \(\ell_A=301.4465\), while exact CAMB gives \(301.7417\). The difference is 3.30 Table I standard deviations. The official summary for the same chain gives \(100\theta_*=1.04109\pm0.00030\), corresponding to \(\ell_A\approx301.760\pm0.087\), which independently confirms the offset. [Chen et al., §§II A–B](https://arxiv.org/pdf/1808.05724v1) · [Planck chain summary, §2.5](https://wiki.cosmos.esa.int/planck-legacy-archive/images/4/43/Baseline_params_table_2018_68pc_v2.pdf)

Table I uses Planck TT, TE and EE spectra with Commander low-temperature and SimAll low-polarization likelihoods. The primary spectra include lensing smoothing, and this chain omits separate lensing reconstruction. The three means are \((1.7502,301.471,0.02236)\), with correlations \(+0.46,-0.66,-0.33\) for \(R\)–\(\ell_A\), \(R\)–\(\omega_b\), and \(\ell_A\)–\(\omega_b\). Symmetrizing the acoustic error averages \(+0.089\) and \(-0.090\) to \(0.0895\). The paper’s validation code uses a fitted decoupling redshift for \(R\) and `CMBToTheta` for \(\ell_A\), distinct from the Table I extraction. [Table I and Appendix A](https://arxiv.org/pdf/1808.05724v1)

Use the paper’s Eqs. (3), (5) and (6) at numerical \(z_*\) for a separately registered sensitivity, retaining CAMB’s drag ruler for BAO. A new compression from the weighted exact-angle chain would match the originally intended CAMB convention. The official chain bundle is 62.3 MB. Both tests remain conditional on transferring a primary-spectrum compression to the lapse fluid. [Official Planck chain bundle](https://irsa.ipac.caltech.edu/data/Planck/release_3/ancillary-data/cosmoparams/COM_CosmoParams_base-plikHM-TTTEEE-lowl-lowE_R3.00.zip)

Reviewed `2ca819c`. No model fits or repository changes.
