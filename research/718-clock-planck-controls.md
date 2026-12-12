# 718 · Refined primary calibrations in the nine PR4 lensing bands

**LV3/O1 and O2.** Retrospective [protocol a7d05ca](../predictions/clock-planck-calibration.md). Apply [707](707-clock-planck-pp.md)'s conditional likelihood to all four refined joint points, retaining the native covariance including the [boundary convention](713-clock-planck-boundary.md). Use [153](153-induced-primary.md)'s common Plik_lite, Commander, SimAll, gain, DESI DR2 and DES-Dovekie training. The two extra controls are CPL with PPF crossing prescription and the flexible lapse fit at κ=6. Neither adds a lensing-fit parameter. See the [PR4 reconstruction](https://arxiv.org/abs/2206.07773) and [joint analysis](https://arxiv.org/abs/2209.07395).

## Replay

Use 707's pinned external tree, patch, solver and environment plus [583](583-eboss-qso-power.md)'s PR3 [archive manifest](../data/primary-planck.json) and usage terms. The [additional fit file](../data/primary-fits.json) has SHA256 181ac1e47bf1715c6cc6090159bd224a25b02304fe1eb20123373ae60c0dd3ec. Run python -m experiments.clock_planck_calibration CLASS_BINARY PR3_DIRECTORY NEW_CSV on one thread with the patched checkout on PYTHONPATH. The [driver](../experiments/clock_planck_calibration.py) computes both primary and lensing terms from each same CLASS run. Raw C_ℓ receive the ℓ(ℓ+1)/(2π) factor for PR3. Both likelihoods apply their own gain convention once. The [score replay](../experiments/clock_planck_calibration_scores.py) uses the [derived CSV](../data/clock-planck-calibration.csv) and SciPy without rerunning CLASS. It includes [719](719-clock-planck-depth.md)'s sensitivity grid.

| Refined training point | Base PP χ² | Fine PP χ² | Fine upper tail | Movement |
| --- | ---: | ---: | ---: | ---: |
| κ=2 | 9.95498 | 9.90709 | .35806 | .02329 |
| Flat ΛCDM | 9.27944 | 9.24706 | .41479 | .02309 |
| CPL | 8.62082 | 8.64344 | .47082 | .02545 |
| Flexible lapse | 9.74678 | 9.70384 | .37499 | .02295 |

All four pass both absolute checks. The largest fine difference from any of the twelve archived primary components is .009083 rounded up. Native quadratic discrepancies are below 10⁻¹². Movement here is numerical at fixed parameters, below .05 in whitened length and .2 in χ². Separately, changing from nominal to refined training coordinates at fine solver settings moves κ=2 by .05399, exceeding the .05 materiality threshold. The ΛCDM change is .02007.

Use [708](708-clock-planck-paired.md)'s .5 nat margin, now taking each comparator as fixed truth in turn for the power calculation. Positive loss favors the comparator.

| Comparator | Distance | κ=2 excess loss | Upper 95% | Power |
| --- | ---: | ---: | ---: | ---: |
| Flat ΛCDM | .33434 | .33002 | .87996 | .37579 |
| CPL | 1.53503 | .63183 | 3.15672 | .01846 |
| Flexible lapse | .09119 | .10163 | .25162 | .99993 |

At both precisions only the flexible control passes the upper-limit and power criteria. The high power there is for a tolerance larger than the expected loss difference. It does not establish ability to distinguish the models. No extra .01 upper-limit precision claim is made for CPL, whose base upper limit was 3.18843.

**Judgments.** Conditional computed supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-planck-calibration.md). All four points are adequate under this absolute conditional calibration. No independent training or validation is implied. Fixed-point noninferiority against the flexible control does not settle parity with ΛCDM, or predictive superiority over any comparator. Each uses the same primary calibration, nonlinear prescription and reconstruction. κ=2 obtains the fixed shape from a supplied volume rule, while the flexible control fits the shape. Neither this test nor CPL's fitted equation of state derives the scales or physical preparation.
