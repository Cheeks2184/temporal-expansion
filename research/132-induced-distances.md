# How much of the distance fit survives fixing the shape?

**D3-A and D47.** The [induced-volume law](131-induced-volume.md) fixes κ=2. With a shared supernova magnitude, its gain over flat ΛCDM is **7.166 in χ²**, just 0.438 below the broader family's gain. With separate nearby and distant magnitudes the gain is **0.225**. The geometric derivation removes a shape choice while retaining nearly all the original in-sample gain. The dependence on the relative supernova calibration remains. [Protocol frozen at 8245864](../predictions/induced-volume-distances.md) · [Independent likelihood and optimization](../reviews/2026-12-08-primary-fit/induced-distances.md)

| Calibration | Model | Ωm | −w₀ | SN χ² | BAO χ² | Total χ² | Nominal degrees of freedom |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Shared | Flat ΛCDM | .30605 | 1 | 1634.045 | 11.232 | 1645.278 | 1830 |
| Shared | Fixed κ=2 | .30711 | .80812 | 1629.234 | 8.877 | 1638.111 | 1829 |
| Two magnitudes | Flat ΛCDM | .29809 | 1 | 1626.920 | 10.276 | 1637.196 | 1829 |
| Two magnitudes | Fixed κ=2 | .30080 | .92848 | 1627.245 | 9.726 | 1636.972 | 1828 |

Both estimated rolling optima are interior and accelerating. The shared-calibration six-unit criterion is met. Profiling the nearby group removes the gain by that criterion. The 13 DESI measurements and 1,820 DES-Dovekie corrected moduli enter once each, with full within-release covariance, zero assumed cross-survey covariance, and independently profiled common ruler and magnitude scales. Exactly 201 supernovae have zHD<0.1. The primary refit doubled distance quadrature for both surveys. Independent nested profile searches reproduced every total within 0.000001. [Code](../experiments/induced_distances.py) · [DESI release manifest](../data/desi-dr2-radial.json) · [DES release manifest](../data/des-dovekie.json)

**Empirical viability.** None of the four fits has an excess of residual power under the nominal Gaussian upper-tail diagnostic. All four have unusually *small* residual power: their lower-tail probabilities are respectively 0.000812, 0.000553, 0.000522 and 0.000546. These diagnostics treat the released compression and covariance as a fixed calibrated Gaussian experiment. The low totals occur for both cosmologies. No survey simulation calibrated this goodness-of-fit distribution here. The resulting conditional distance comparison does not verify raw-event scatter, high-redshift perturbations or absolute distances.

**Predictive superiority.** The surveys were examined previously and no data were withheld. These descriptive fits cannot establish held-out prediction. **Explanatory superiority.** A separately postulated volume law fixes the previously variable sharpness. The baseline with the same square-root constraint gives identical distances, and the fit provides no independent reason for that postulate. A new calibration or measurement with a controlled shared covariance could test the fixed shape prospectively.
