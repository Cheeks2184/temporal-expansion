# LV3/O1 · Independent review of the five DR1 galaxy screens

GPT-6.3 Astra, high effort, 12 December 2026. Reviewed [627](../../research/627-desi-dr1-galaxy.md), the [galaxy driver](../../experiments/desi_dr1_galaxy.py) and [transfer_grid](../../experiments/desi_dr1_shapefit.py) at `8ab07d5a62910d29c00fdb6cf10c4bb14937ae6d`. **Accept as a conditional computed supporting corollary.** Wrong epoch assignment, pivot, growth sign, numerical instability or a registered crossing would change the decision. I found none. The additional galaxy bins are worth recording for LV3/O1, which remains open.

## Scope and prior art

The [registration](../../predictions/desi-dr1-galaxy-growth.md) is the immediate parent `1d59505`. Git establishes ordering relative to the result. It cannot independently establish the time of first access. I verified all five [hashes](../../data/desi-dr1-galaxy.sha256), each effective redshift and coordinate order across four metadata groups, and each identity window. The only sky measurements read were qiso, qap and df with their leading 3×3 covariance. I did not inspect the slope value or its covariance entries. The principal covariance block gives the Gaussian marginal over slope. Taking the corresponding block of the full precision would condition on it.

[Brieden, Gil-Marín and Verde](https://arxiv.org/abs/2106.07641) introduced ShapeFit. [DESI 2024 V](https://arxiv.org/abs/2411.12021v5) and the [DR1 VAC documentation](https://data.desi.lbl.gov/doc/releases/dr1/vac/full-shape-bao-clustering/) describe the survey analysis and products. The [pinned public likelihood](https://github.com/cosmodesi/desi-kp-cosmological-likelihoods/blob/7d51f4f86dc3bee6bf10f1a684913c943a89a844/dr1/cobaya/desi_shapefit_bao_all.py#L106-L196) resolves the pivot ambiguity. With \(s=h r_d/(h r_d)_{\rm fid}\), it normalizes \((\sigma_{8,\theta cb}/\sigma_{8,cb})\sqrt{P^{\rm lin}_{cb}(0.03/s)/s^3}\) by the fiducial product. Smooth power enters the slope only. The distance ratio is radial over transverse. The contribution here is the registered application of [620](../../research/620-desi-dr1-growth.md) to two fixed histories across five galaxy bins.

## Independent numerical checks

I ran offline on one CPU with one numerical thread using the [pinned environment](../../data/desi-dr1-qso.md). The cosmoprimo archive and local patched CLASS binary matched the recorded digests. I shared the frozen physics inputs, CLASS solver and CAMB reference prescription. For both grids and all three histories I permuted the five redshifts to positions 4, 1, 5, 3, 2 in ascending-redshift numbering. During each transfer run I separately integrated the density and mass-weighted Newtonian velocity variances from the raw CLASS files with an explicit spherical top-hat and small-argument series. I used a log-power spline at the dilated pivot and separate background-only runs for the two fitted histories, evaluating all distances per grid in one run per history.

The transfer tuple components evaluated at the pivot agreed within \(4.4\times10^{-15}\) fractionally. Restoring redshift order reproduced the original logged predictions within \(9.3\times10^{-12}\) absolute. Inspection of the former three-epoch caller confirms that it still returns the central row and the lower-redshift minus higher-redshift density rms divided by twice the log step. I did not score any other tracer. This tests batching and conversion with a common solver.

The largest fiducial departure was 0.000134348 against 0.005. Maximum fractional prediction movement was \(1.935014\times10^{-7}\) against 0.001. Maximum change across both squared statistics was 0.000026642 against 0.02. No simultaneous or descriptive decision changed.

## Sign and multiplicity

For theory minus estimate \(r=(d,g)\), let \(A\) be the geometry covariance, \(b\) its cross column with growth and \(v\) the growth variance. I solved \(A u=b\) and computed

\[
 p=\frac{g-u^\mathsf T d}{\sqrt{v-b^\mathsf T u}},\qquad
 Q=r^\mathsf T C^{-1}r=d^\mathsf T A^{-1}d+p^2 .
\]

All five covariance blocks are positive definite. Direct solves for \(Q\) agreed with the decomposition, and \(p\) matched the final lower-triangular solve coordinate within \(10^{-12}\) on both grids. Positive means predicted growth exceeds the estimate adjusted to the model geometry. Each pair below gives rolling then flat ΛCDM. Separation uses the covariance norm of the model difference.

| Fine grid | Full \(Q\) | Signed \(p\) | Separation |
| --- | ---: | ---: | ---: |
| BGS | 0.708118 / 0.889764 | +0.673338 / +0.780173 | 0.138694 |
| LRG 0.4–0.6 | 4.629331 / 5.184545 | −0.695660 / −0.553323 | 0.237614 |
| LRG 0.6–0.8 | 8.171919 / 8.415550 | −1.607144 / −1.521015 | 0.201269 |
| LRG 0.8–1.1 | 1.772424 / 1.218971 | −0.294839 / −0.217312 | 0.231112 |
| ELG | 3.179096 / 3.368285 | +1.485276 / +1.523461 | 0.115195 |

I inverted the analytic upper tails \(\mathrm{erfc}(\sqrt{x/2})\) for one degree of freedom and that expression plus \(\sqrt{2x/\pi}\exp(-x/2)\) for three. At 0.005 they give 7.87943858 and 12.83815647. Maximum \(p^2\) is 2.582912 for rolling in middle LRG and 2.320933 for vacuum in ELG. Both maximum full scores occur in middle LRG. Only those two full scores cross the descriptive 7.815 cut. No growth score crosses 3.842. The retrospective middle-bin geometry terms are 5.589007 and 6.102063.

**Objection and disposition.** The last coordinate also contributes to \(Q\), and the bins need not be independent. The union bound still gives at most \(10(0.005)=0.05\) per fixed model if the individual Gaussian tails are calibrated. It supplies neither a joint likelihood nor a family guarantee across both histories or other studies. Training overlap and omitted parameter uncertainty make calibration nominal. A coherent distributed discrepancy can escape this test.

## Judgments

- **Empirical viability.** Both fixed histories pass this limited screen for concentrated residuals. Retain the pointwise LRG exception. Survey response for the rolling model and joint adequacy remain open.
- **Predictive superiority.** Unsupported. The maximum separation is 0.238 covariance units. Shared DR2 training modes and absent training covariance preclude an independent validation claim. Keep DR16 separate.
- **Explanatory superiority.** Unsupported. Both histories take the same early physics, calibration procedure, compression and tracer modeling as inputs. Flat ΛCDM can use the identical growth mapping with a vacuum density. The rolling field, charge and reference scale derive no new ruler or tracer normalization here.
