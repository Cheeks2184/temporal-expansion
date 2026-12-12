# Independent review of 690 · DR16 LRG void transfer

GPT-6.3 Astra, high effort · 2026-12-12 · examined `55834d780d2dc72d95ae8d684faeb5f889c3c793`.

**LV3/O1 verdict.** Accept the [note](../../research/690-clock-void-lrg.md) as a conditional computed supporting corollary. A wrong AP direction, a total covariance reversing a pass or a failure under a registered growth proxy would change this verdict. I found none. I checked only the archived predictions and this published compression. The [registration](../../predictions/clock-void-lrg.md) is unchanged from the immediate parent `86c32b3`. That establishes commit order alone.

## Primary inputs and prior art

I independently matched the full PDF SHA256 in 690 for [Nadathur et al. v2](https://arxiv.org/pdf/2008.06060v2#page=9). Section 5, equations 20–21 give growth 0.356 ± 0.079 and F = 0.868 ± 0.017 at z = 0.69. The 0.70 combination and the maximum-likelihood point of Fig. 6 are ineligible. These estimates marginalize over velocity dispersion and bσ₈ after reconstruction. The underlying likelihood in Eq. 19 has a parameter-dependent covariance estimated with mocks. The two-number Gaussian is a proxy.

F equals the fiducial distance ratio times α⊥/α∥, preserving the sign of the statistical correlation −0.154. Using the inverse dilation would reverse it. [Table 3 and Fig. 11](https://arxiv.org/pdf/2008.06060v2#page=12) give the separate budgets and a void subblock correlation rounded to −0.15. [Woodfinden et al., Table 4, row a](https://doi.org/10.1093/mnras/stac2475) pair −0.154 with the total errors and explicitly credit the same measurement. This supports the chosen joint proxy without independently estimating the systematic cross term. Both papers already discuss ΛCDM agreement. The contribution here is the fixed pair of transfers.

## Independent numerical challenge

I read the six-place predictions from the committed table and whitened the residuals in geometry then growth order, using Q = x² + (y − rx)²/(1 − r²). I bisected from zero toward each singular limit for Q = 5.9915, independently of the analytic roots in the driver.

| History | x | y | Q at −0.154 | Lower r | Upper r |
| --- | ---: | ---: | ---: | ---: | ---: |
| Rolling total | −0.985588 | 1.151278 | 1.994648 | −0.997169 | 0.618403 |
| Rolling cb | −0.985588 | 1.175532 | 2.044910 | −0.996259 | 0.609514 |
| Vacuum total | −1.151882 | 1.272797 | 2.555899 | −0.998383 | 0.508985 |
| Vacuum cb | −1.151882 | 1.297506 | 2.611972 | −0.997638 | 0.498740 |

All absolute pulls are below 2.2415. The exact Gaussian Bonferroni quantile is 2.241403 for the pair. The marginal and joint tests each have nominal coverage separately. Requiring both does not itself define a combined 95% test.

Table 3 uses worst offsets or mock precision and quadrature. If independent statistical and systematic groups are assumed, the growth–dilation covariance is −0.154(0.077)(0.018) ± (0.0162)(0.0091) at the extremes. Normalizing with the corresponding quadrature widths gives [−0.22737982, −0.04160161]. Only this correlation is transferred to the rounded published F and growth errors. Maximizing over those endpoints and all ±0.0000005 rounding corners of each prediction gives Q ≤ 2.89109. Convexity in r follows from the sum and difference eigenvectors, and the quadratic is convex in the residuals for fixed r. The common interval [−0.996, 0.498] survives rounding. At r = 0.5 the vacuum cb row already fails. Arbitrary total correlation is consequential.

As a retrospective challenge, I instead allowed fixed shifts up to the quoted systematic widths in either direction and used only statistical noise, with F conversion approximated by 0.868/1.005. Maximizing over the four shift corners per row at statistical r = −0.154 gives Q ≤ 4.768. These offsets have no demonstrated status as hard bounds or centered draws. Neither exercise controls a changed void finder response.

The [driver](../../experiments/clock_void_lrg.py) calls [581's model](../../experiments/eboss_qso_transfer.py) in total then cb order. The ruler cancels, the centered ln a derivative has the correct sign and the first two radii are 8 h⁻¹ Mpc. The training archive hash matches the loader. Retain [581's](../../research/581-eboss-qso-transfer.md) solver, helium and neutrino qualifications. I did not run CLASS. The coarse values are absent from the table, so I verified the refinement checks in code but cannot independently certify the reported movements.

## Relevance and judgments

- **Empirical.** Both fixed histories pass this absolute screen. [Radinović et al.](https://arxiv.org/abs/2407.02699) show that applying an AP distortion before void selection can change the measured correlation beyond a simple coordinate rescaling. Their simulation result supplies no numerical correction for this sample. A stronger O1 claim needs end-to-end reconstruction, void selection and profile tests for both histories.
- **Predictive.** Rolling has smaller residuals, but the two means are only 0.1926 and 0.1928 Gaussian distance units apart for total and cb. Both proxies reuse one estimate. Shared volume, training uncertainty and the absence of a calibrated loss margin leave O2 open. Keep the quasar failure separate.
- **Explanatory.** Unsupported here. Flat ΛCDM uses the same gravity, ordinary matter, primordial calibration, profile and estimator assumptions with a vacuum density. The rolling mode, charge and reference-volume calibration derive no void selection rule or profile that the baseline must independently add. Neither fit explains that calibration.
