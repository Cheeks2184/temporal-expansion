# 719 · How optical-depth calibration changes the lensing comparison

**LV3/O1 and O2.** Retrospective [protocol a7d05ca](../predictions/clock-planck-calibration.md). Use [718](718-clock-planck-controls.md)'s data, drivers and calibration. For each κ=2 and vacuum point separately apply Δτ=±.01 and Δ ln A_s=2Δτ. As in [Planck VI, §3.3](https://arxiv.org/pdf/1807.06209#page=17), this preserves A_s exp(−2τ) while changing growth and the low-multipole polarization response. It is a narrower version of [583](583-eboss-qso-power.md)'s screened path. Keep gain, distances and other training coordinates fixed. The six-unit allowance concerns the sum of primary penalties on that path.

| Point | Δτ | Primary penalty base / fine | PP χ² base / fine | Fine upper tail |
| --- | ---: | ---: | ---: | ---: |
| κ=2 | −.01 | 2.0344 / 2.0787 | 12.5581 / 12.4744 | .18787 |
| κ=2 | +.01 | 1.6486 / 1.5839 | 8.5974 / 8.5867 | .47627 |
| Flat ΛCDM | −.01 | 2.0266 / 2.0653 | 11.3776 / 11.3096 | .25508 |
| Flat ΛCDM | +.01 | 1.6926 / 1.6338 | 8.4627 / 8.4664 | .48791 |

All four shifts are retained. The largest primary penalty movement is below .07, PP score movement below .084 and whitened movement below .024. Native checks agree within 10⁻¹². Every absolute screen survives. Every shift moves the conditional prediction by more than .74 in whitened length from its 707 nominal point at fine resolution.

## Paired precision

Each cell reports the .95 upper bound on expected excess κ=2 loss in nats, then power at margin .5 under the indicated shifted ΛCDM prediction. Rows are κ=2 shifts and columns are ΛCDM shifts. These are nine uses of one observation.

| Δτ | −.01 | 0 | +.01 |
| --- | ---: | ---: | ---: |
| −.01 | 1.121 / .390 | 3.468 / .039 | 5.204 / .009 |
| 0 | .071 / .207 | .880 / .376 | 2.615 / .037 |
| +.01 | .743 / .029 | .458 / .200 | .624 / .361 |

The diagonal never clears .5. Allowing unequal shifts, two of nine cells clear .5. None reaches .80 power. Both grids give these same decisions. Common uncertainty cannot be represented by selecting the preferred off-diagonal cell. The likelihood of the joint primary fits and the reconstruction-noise dependence would be needed to weight these cases.

**Judgments.** Conditional computed supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-planck-calibration.md). All absolute results hold on this discrete path only. The paired upper-limit decision varies despite primary penalties below six, so the fixed-point statement cannot be generalized by assuming all such calibrations give the same answer. No measured preference, physical calibration prior or explanatory advantage is supplied. The two models share the screened-amplitude freedom. No claim is made about the failed large fixed-τ refinements in 583.
