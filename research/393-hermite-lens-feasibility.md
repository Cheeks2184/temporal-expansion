# Certified cluster mass integrals on the file-order feasibility panel

**LV3/D40, numerical feasibility.** At a25ce37 the [registration](../predictions/restricted-cluster-gas.md) fixed draw index zero for each of twelve released lenses at each trained geometry. All four calibration holdouts share the same mass partition at each draw. Earlier all-draw interval results and the holdouts were known. The choice by file order preceded evaluation of the higher-order rule. The target was a positive lower integral and an upper-minus-lower log width below 0.01/12 separately for each of 96 entries.

## Integration and controls

With log mass y, monotone log aperture ratio t and J=dt/dy>0, change the variable of integration to t. The two parts of the proper mass likelihood are F(t)=exp(−χ²/2)/J and the Gaussian calibration weight. The uniform log-mass prior and unnormalized calibration Gaussian give the external factor √(2π)/9. Geometry, concentrations, source moments, variances, radii and calibration centers are read as the original native binary64 values. The bounds enclose the specified analytic mass and shear laws conditional on those values. [Pinned input manifest and earlier range enclosure](382-full-mass-enclosure.md)

On each bin a cubic Hermite polynomial uses both endpoint values and first derivatives of F. On the whole log-mass interval, truncated series with Arb ball coefficients bound ordinary derivatives. Each application of (1/J)d/dy produces the next t derivative. For the profile coordinate z=x²−1, if the ball crosses zero use the coefficient integral

    D^(j)(z)/j! = (−1)^j ∫₀¹ v^(2j+2)/(1+z v²)^(j+1) dv.

Bounding the denominator between 1 and 1+z and integrating the numerator bounds every Taylor coefficient. The increment series has zero constant and carries the mass derivatives of z. Elsewhere the analytic atan or atanh branch is evaluated on the series. The bounds allow parameter variation within a bin and require positive J throughout.

With l,r the bin edges in t, h=r−l and u=(t−l)/h, integrate the Hermite basis using moments of u through degree three. For normal density φ, z₀=(l−μ)/σ, z₁=(r−μ)/σ, b=(μ−l)/h and d=σ/h, integration by parts gives m₀=Φ(z₁)−Φ(z₀), m₁=b m₀+d[φ(z₀)−φ(z₁)], and mⱼ=b mⱼ₋₁+(j−1)d²mⱼ₋₂−dφ(z₁) for j≥2. In each case 0≤mⱼ≤m₀. The magnitude of the integrated Hermite remainder is at most m₀ h⁴ sup|F⁽⁴⁾|/384. Intersect this result with the earlier independently derived bin bounds. A possible reduced-shear pole or unresolved derivative keeps the original range enclosure. Every bin contributes, including those outside the narrow calibration peak.

Before opening the panel, the synthetic constant and quartic Gaussian controls, unit-radius interval, and denominator crossing passed. A further control differentiating t⁴ with t=exp(y) through four orders passed on replay. Native midpoint checks at every selected draw use the registered 10⁻⁶ absolute tolerance. Each draw starts with eight bins and bisects 120 times by largest absolute uncertainty across all four calibrations. [Evaluator](../experiments/cluster_hermite_panel.py)

## Panel results

All 96 lower bounds were positive and all 96 log widths passed. The table rounds worst widths upward. Each row contains twelve lenses at each geometry.

| Log offset | Scatter | Vacuum worst width | Induced worst width | Lens with largest width in both |
| ---: | ---: | ---: | ---: | --- |
| −0.137 | 0.0003 | 0.000107263 | 0.000103860 | a2204 |
| +0.083 | 0.031 | 0.000449306 | 0.000564133 | rxj1347.5-1145 |
| −0.271 | 0.29 | 0.000297092 | 0.000272631 | a2204 |
| +0.319 | 0.71 | 0.000335810 | 0.000321040 | a2204 |

For each geometry and calibration the shared partition used 2,976 bin evaluations, including discarded parent bins. Of these, 141 used only the range enclosure, including 12 with a possible pole. Across the twelve draws 21 distinct lens/radius pairs at each geometry had rigorously opposite denominator signs at the two ends of an evaluated bin. Multiple radii can cross within one bin. Work and pole counts are shared across calibrations. The replay stdout SHA-256 is `07e202ca8188164c7835ca4d1011c9703630aac13b2d13ef6673f32350b257c8` with python-flint 0.8.0 at 112 bits, the native release at 759723f51e236f1932648fbe32bd86b207694196 and the [README command](../README.md).

**Reviewed judgments.** The panel meets its registered numerical feasibility criterion for a test on all original draws. It uses one draw per lens, and the intervals measure quadrature uncertainty conditional on the supplied inputs. The original full-sample twenty-bin failure remains recorded. Whole-prior evidence, absolute adequacy and the sign of any geometry preference remain open. The computation adds no explanatory advantage.

The [independent review](../reviews/2026-12-09-transfer/dust-wavelength-horizons-and-hermite.md) records the derivation, scope and prior art.

The referee identified an unavailable series atanh method for a strictly sub-unit scaled radius in python-flint 0.8.0. The selected panel had never entered that branch. The evaluator now uses the two real logarithms, guards their domain, and includes a strictly sub-unit interval with independent values and slopes at both ends. The corrected full panel reproduces the same stdout hash and all eight worst widths.
