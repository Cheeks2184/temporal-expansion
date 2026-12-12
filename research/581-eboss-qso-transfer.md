# 581 · Growth conditional on distance in the DR16 quasar sample

**LV3/O1.** [Registration edcab67](../predictions/eboss-qso-transfer.md) preceded acquisition. [Input manifest](../data/eboss-qso-transfer.md). The [153 endpoints](153-induced-primary.md) were trained on Planck PR3, DESI DR2 distances and DES-Dovekie. These eBOSS quasar estimates were withheld from those fits. Shared volumes with DESI and possible common tracers preclude assuming independent noise. No joint score is formed.

Use the two [535](535-wigglez-growth-geometry.md) CLASS settings for background and growth at z=1.48. From the thermodynamics output take the comoving sound horizon at baryon drag, 147.622692 Mpc for rolling and 147.515141 Mpc for ΛCDM on the fine grid. In spatially flat geometry divide comoving distance and reciprocal H in Mpc by that ruler. Approximate fσ₈ with a centered ln a derivative using linear total or cold-plus-baryon power at each model's own 8 h⁻¹ Mpc. This scale-dependent proxy assumes the consensus template transfers unchanged. Run python -m experiments.eboss_qso_transfer /path/to/class /path/to/files with one thread and the [pinned solver](../data/class-growth.json). The [driver](../experiments/eboss_qso_transfer.py) checks hashes, order, covariance and refinement.

For model minus observed residual (x,y) with x the two distances, y growth, write covariance blocks D,b,bᵀ,v. Whiten in that order. The signed last coordinate is (y−bᵀD⁻¹x)/√(v−bᵀD⁻¹b). Its square adds to the distance score xᵀD⁻¹x to give the full quadratic residual. This diagnostic conditions on the model's own distance residuals.

| History | D_M/r_d | D_H/r_d | Growth | Marginal pulls M, H, growth | Conditional pull | Full χ² |
| --- | ---: | ---: | ---: | --- | ---: | ---: |
| Rolling total | 29.95936 | 12.89462 | .368621 | −.318, −.716, −2.078 | −3.164 | 10.609 |
| Rolling cb | 29.95936 | 12.89462 | .370231 | −.318, −.716, −2.042 | −3.111 | 10.276 |
| ΛCDM total | 30.00300 | 12.90982 | .374863 | −.262, −.683, −1.939 | −2.994 | 9.487 |
| ΛCDM cb | 30.00300 | 12.90982 | .376496 | −.262, −.683, −1.903 | −2.940 | 9.168 |

Distance χ² is .597 and .523 respectively. Conditional growth χ² ranges from 8.645 to 10.012. All four rows exceed both 7.815 full and 3.842 conditional thresholds. Maximum fractional refinement change is .000018 and maximum score movement .001362. Separation between the two predictions is .18152 for total and .18222 for cb, below one. The conditional pull is larger than the roughly two marginal standard errors noted by the survey. It uses the same observations and is not an additional discrepancy.

**Judgments.** Conditional computed supporting corollary. This is an absolute screen failure for both fixed transfers. Neither a fit with training uncertainty nor a survey-level exclusion follows. ΛCDM has a smaller residual here, with little separation and no demonstrated predictive superiority. Both supply the same estimator assumptions and calibration procedure. No explanatory gain follows. Check the alternative fixed physical smoothing radius and the size of the shifts needed to change the result, without counting reused data again.

**Independent check and prior art.** [Alam et al., Fig. 10](https://arxiv.org/pdf/2007.08991#page=26) already report a covariance-aware 3.0 standard deviation quasar departure and an acceptable overall distribution of pulls. This particular outlier need not be unexpected across the full set. The application here is to the two fixed endpoints with distance-first whitening. [Independent integration](../reviews/2026-12-12-transfer/eboss-qso-transfer.md) confirms both scores. As in 522, the transfer uses a different solver build, fixed helium and a shared neutrino convention. Training instead used baryon-dependent helium and mass inputs. For example the rolling training ruler was 147.612356 Mpc. Grid refinement does not measure that difference.
