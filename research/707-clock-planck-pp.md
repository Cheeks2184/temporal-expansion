# 707 · Planck PR4 potential power given temperature and the cross-spectrum

**LV3/O1.** [Protocol bfdc821](../predictions/clock-planck-pp.md). This adds the auto-spectrum term excluded from [444](444-planck-isw-conditional.md)'s original test, leaving that result unchanged. The release already initialized the data and tested a fiducial likelihood before registration. The score here uses both fixed nominal primary-fit points without fitting lensing. See [Carron, Mirmelstein and Lewis](https://arxiv.org/abs/2206.07773) for the reconstruction and [Carron, Lewis and Fabbian](https://arxiv.org/abs/2209.07395) for the joint analysis.

## Evidence and statistic

Use 444's CLASS 3.3.4 binary, training hash, external [checkout](https://github.com/carronj/planck_PR4_lensing/tree/e08f1dc256f0c442662a708eb22e2cb488408fee), two compatibility changes, numerical environment and one thread. The repository declares LGPL-3.0-or-later. Use the external data in place. In data_pr4 the pp_consext8_npipe_smicaed_TiPi_jTP_pre30T_kfilt_rdn0cov_PS1 dataset, bandpowers and covariance have respective SHA256 hashes

    64b318fc5445931a0d6fa718e154c8bc154cf3f3cee2fbdfd27ae23374b7c2ff
    712ffa482d98436dd46ab2f76782a11490c177a738d3ac89670a7700394d52ed
    75cdc38bec7204f3d76182f8d497cd1966b944261fd51ef4bb1d363c14f87592

Run python -m experiments.clock_planck_pp CLASS_BINARY with that checkout on PYTHONPATH. The [reader](../experiments/planck_isw_conditional.py) converts CAMB-format dd to raw potential C_L by dividing by [L(L+1)]²/(2π). The [driver](../experiments/clock_planck_pp.py) applies the trained inverse gain squared only to the primary spectra and calls the joint wrapper's native PP prediction with TT, EE, TE and PP response windows through 2500. Use the raw joint quadratic routines, not the Cobaya difference likelihood that subtracts other blocks.

Order the release residual in fiducial amplitude units as 83 TT, seven PT and nine PP. The last nine coordinates after lower Cholesky whitening equal the whitened PP residual conditional on the first 90. The joint wrapper replaces the PP block by the native covariance and sets direct PP–TT covariance to zero throughout. Only the first two PP rows retain direct PT covariance. TT enters indirectly through PT. The [wrapper](https://github.com/carronj/planck_PR4_lensing/blob/e08f1dc256f0c442662a708eb22e2cb488408fee/planckpr4lensing/iswlens_jtliks/lik.py) inherits PT–PP covariance for 8–39 and 40–84 while using native PP signals and PP covariance for 8–40 and 41–84. Preserve this approximation in the registered test. Matching the release cannot validate this boundary choice or the seven zero rows without independent covariance information. The initial auxiliary elementwise symmetry check failed on a maximum asymmetry of 9.673×10⁻¹⁴ rounded up before any score. Require absolute asymmetry below 10⁻¹¹ and average the two triangles for whitening. Preserve unmodified native inverses for comparison. Both native checks agree to 10⁻¹² and all Cholesky factors exist.

| History | Base χ² | Refined χ² | Refined upper tail | Residual movement | Refined marginal χ² |
| --- | ---: | ---: | ---: | ---: | ---: |
| Rolling | 10.087579 | 10.036609 | .34753 | .023559 | 9.827737 |
| Flat ΛCDM | 9.316984 | 9.283485 | .41153 | .023086 | 9.075687 |

Both clear the .025 upper-tail floor and the .05 movement and .2 score-change limits. The marginal scores reuse all nine bands. In order L=8–40, 41–84, 85–129, 130–174, 175–219, 220–264, 265–309, 310–354 and 355–400, the refined conditional measured-minus-predicted residuals are

    rolling  −.025902  .086713  .050988 −.044113 −.024820  .002079  .163127  .174008 −.057623
    vacuum   −.032635  .080674  .044353 −.051673 −.033427 −.007661  .152249  .162261 −.069813

[Derived whitened residuals](../data/clock-planck-pp.csv) encode the covariance weighting for replay of the fixed quadratic comparison, without replacing the release for any recalibration.

**Judgments.** Conditional computed supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-planck-pp.md). Both points reproduce the auto-power under this fixed Gaussian calibration. No combination with ACT, a second lensing amplitude or an independent-training interpretation is justified. The PR3 primary training overlaps this sky. Simulation covariance, model response, HMcode and training uncertainty are not independently calibrated here. A smaller score does not establish predictive superiority. Neither candidate derives the common reconstruction or the primordial calibration.
