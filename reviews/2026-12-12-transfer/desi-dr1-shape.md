# LV3/O1 · Independent review of six DR1 ShapeFit slope tests

GPT-6.3 Astra, high effort, 12 December 2026. Reviewed [636](../../research/636-desi-dr1-shape.md) and its [driver](../../experiments/desi_dr1_shape.py) at `1c10cf0ebf39c588d45959e48baa16e0a5288228`. The [registration](../../predictions/desi-dr1-shape.md) at `a7942c5` precedes the result in git. I can verify that ordering, not the time of first human access. Only the six authorized DR1 files entered the sky calculation.

**Disposition.** Accept as a conditional computed result, supporting LV3/O1. The additional slope residuals are worth recording as a target-specific corollary. I found no calibration, sign or decision error. The shared template's physical accuracy for the rolling theory remains open.

## Calibration challenge and prior art

[Brieden, Gil-Marín and Verde](https://arxiv.org/abs/2106.07641v2) introduced the extra shape information. [Lai et al.](https://arxiv.org/abs/2404.07283v6) tested compression against full modelling on simulations for ΛCDM and selected extensions. Those checks do not calibrate this rolling history. For the reported coordinates I followed the pinned [DR1 likelihood](https://github.com/cosmodesi/desi-kp-cosmological-likelihoods/blob/7d51f4f86dc3bee6bf10f1a684913c943a89a844/dr1/cobaya/desi_shapefit_bao_all.py#L83-L197) and [peakaverage implementation](https://github.com/cosmodesi/cosmoprimo/blob/95124ce76f09c86e0f7a3bded89bf30dc4092744/cosmoprimo/bao_filter.py#L519-L590). The distinction from the smooth growth convention discussed in [620](../../research/620-desi-dr1-growth.md) matters even when a fiducial self-test passes.

* The active call uses \(s=h r_d/(h r_d)_{\rm fid}\) with \(r_d\) in Mpc. A local assignment without \(h\) in the dispatcher never enters the slope or growth calculation. I obtain \(s=1.00059497\) rolling and \(1.01692524\) vacuum. Geometry uses the fiducial-normalized \(D_V/r_d\) and \(D_H/D_M\).
* At \(k_*=0.03/s\) in \(h/{\rm Mpc}\), take the log slope of smoothed linear cb power between \(0.99k_*\) and \(1.01k_*\), then subtract the CAMB DESI slope at the undilated pivot. Removing the primordial tilt difference would change the observable. Growth uses the fiducial-normalized \((\sigma_{8,\theta cb}/\sigma_{8,cb})\sqrt{P_{cb}(k_*)/s^3}\) with full linear power. There is no further slope factor.
* The filter locates peaks on the fiducial at zero redshift and rescales them for trials. Its [auxiliary analytic transfer](https://github.com/cosmodesi/cosmoprimo/blob/95124ce76f09c86e0f7a3bded89bf30dc4092744/cosmoprimo/eisenstein_hu.py#L17-L55) uses baryon plus cold density and emitted the massive-neutrino warning in my run. The CLASS trial values of \(\Omega_{\nu,0}\) were .001428118 and .001380606. Massive neutrinos influence evolution in both solvers. The cb field itself excludes their density from its sum. The smoothing reference divides and restores power around an interpolation step, so exact cancellation of reference-shape errors is not guaranteed.

## Independent replay

I verified the [five galaxy hashes](../../data/desi-dr1-galaxy.sha256), [QSO, likelihood and cosmoprimo hashes](../../data/desi-dr1-qso.md), and [local CLASS binary hash](../../data/class-growth.json). All four label arrays per file gave qiso, qap, df, dm at common effective redshift, with identity window and symmetric positive definite covariance. I used one numerical thread, the frozen physics inputs, the repository CLASS launcher and column reader, and separate code for the grids, transfer calculation and scoring. I ran the pinned likelihood's actual `_get_f_m` on six-redshift arrays with the CAMB reference and CLASS trials. I reconstructed velocity power by squaring the mass-weighted Newtonian transfer divided by \(aH\), retaining the cross term. Using the interpolators' rms in place of direct log-grid top-hat integration changed df by less than \(1.73\times10^{-9}\) on these spectra. This checks the mapping on the supplied grids. It does not replay the full Cobaya provider or bound the error outside the CLASS integration band.

For theory minus measurement \(r=(u,v)\) and covariance blocks \(C=(A,b;b^T,c)\), I solved for \(\beta=A^{-1}b\). The signed conditional pull is \(p=(v-\beta^T u)/\sqrt{c-b^T\beta}\). Direct full solves reproduce \(r^TC^{-1}r=u^TA^{-1}u+p^2\) in each case. I used the same covariance on the prediction difference for the model distance. Fine solver and 1024 samples below, rolling then flat ΛCDM.

| Tracer | Full χ² | Conditional pull | Conditional standard deviation | Model distance |
| --- | ---: | ---: | ---: | ---: |
| BGS .295 | 1.22973 / 1.52528 | +.72223 / +.79720 | .11445 | .15766 |
| LRG .510 | 4.84411 / 5.31817 | −.46345 / −.36557 | .06330 | .25699 |
| LRG .706 | 8.59977 / 8.69734 | −.65411 / −.53085 | .06242 | .23602 |
| LRG .919 | 1.77257 / 1.22788 | −.01178 / +.09439 | .04989 | .25433 |
| ELG 1.317 | 3.52822 / 3.62744 | −.59086 / −.50907 | .05973 | .14128 |
| QSO 1.491 | 5.60915 / 5.25709 | −1.84066 / −1.74982 | .04709 | .11568 |

The highest-redshift LRG is a useful sign check. The marginal rolling slope pull is +.19760, but conditioning moves it just below zero. For QSO the largest conditional square is 3.38804. The .706 LRG leading scores remain 8.17191 and 8.41554, above the three-dimensional pointwise cut. Adding a positive increment while changing the reference distribution to four dimensions accounts for the different decision.

The maximum fiducial deviations were .00013403 in df and .00014355 in dm as upper bounds. Solver refinement moved the first three coordinates by at most \(2.630\times10^{-7}\) fractionally and dm by \(6.285\times10^{-7}\) absolutely. Doubling the filter grid on the fine solver moved dm by at most .000046411. Corresponding maximum absolute changes over both squared statistics were .000021954 and .00360828. All decisions survive. The .05/12 upper-tail cuts are 15.27331 and 8.20972 per history. The nominal .05 cuts are 9.48773 and 3.84146. Bonferroni does not require independent bins, but interpreting those tails as calibrated probabilities would still require valid fixed-point sampling laws.

## Judgments

* **Empirical viability.** Both fixed histories pass the registered individual-tracer checks under the released Gaussian compression. Training overlap, missing cross-bin and training covariance, and unverified nonlinear tracer response for this action limit the inference. O1 remains partial.
* **Predictive superiority.** Unresolved. The leading coordinates already entered 620 and 627. The conditional increment is included in each full score. Neither repeated use nor the small model distances establish an independent advantage or noninferiority.
* **Explanatory superiority.** Unsupported here. With the same early physics, primordial input prescription, survey calibration, filter and tracer assumptions, flat ΛCDM obtains the same kind of check using a vacuum density. The rolling mode and its calibrated transition derive neither primordial tilt nor the tracer mapping. A controlled survey response and an independent test with training uncertainty would change the empirical and comparative assessment.
