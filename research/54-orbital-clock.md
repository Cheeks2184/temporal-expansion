# Can an optical clock distinguish the solar potential from an annual laboratory cycle?

**Retrospective test.** Compare the eleven PTB Yb⁺ E3/E2 campaign means against the changing solar potential, allowing an arbitrary amplitude and phase for an annual sinusoid. The baseline allows an intercept and a secular drift. An independently measurable orbital signature would require a residual template with useful precision, stability under removal of one date, and an instrument response known more accurately than the inferred effect. All models use the same eleven observations. [Original clock comparison](https://arxiv.org/abs/2010.06620v2) · [PTB release](https://doi.org/10.7795/720.20211028)

## Observable and calibration

Write the modeled fractional ratio shift as ΔK k P g, with ΔK=−6.95, P=1.65×10⁻¹⁰, and potential positive at perihelion, following the [earlier calibration](45-annual-clock-transfer.md). For the fixed Kepler ellipse use eccentricity e=0.0167, mean anomaly M=2π(t−tₚ)/T and E−e sin E=M. Then g=(a/r−1)/e=cos E/(1−e cos E)=cos M+e cos(2M)+O(e²). The fundamental term can be absorbed exactly by the laboratory sinusoid. The small higher harmonics provide the remaining information. An arbitrary change in potential zero goes into the ratio intercept.

Independently evaluate g=(1/R−1)/e using geometric heliocentric range R in au for Earth's center from JPL DE441. The factor P/e keeps the potential scale on the same rounded calibration as the original analysis. This template includes perturbations of Earth's orbit. JPL provides a modeled distance, PTB provides a campaign-averaged frequency ratio, and k is inferred from their combination. Treat each integer PTB MJD as 00:00 UTC for evaluating the template, convert to TDB, and use T=365.259636 days for the nuisance cycle. Exposure and station corrections are absent from this benchmark. The archive records one date per ratio and omits intraday weights and the full covariance across campaigns. The error model uses independent reported combined errors. [Ranges, time conversion and request](../data/ptb-solar-ranges.json) · [JPL Horizons API](https://ssd-api.jpl.nasa.gov/doc/horizons.html)

## Measured resolving power

Divide each design column and each response by its reported standard error. Project the ephemeris and response off the nuisance columns. For projected vectors h and y the information for the coefficient in fractional-ratio units is proportional to h·h, and the gain in χ² on adding the ephemeris is (h·y)²/(h·h). The tabulated information fraction uses the intercept-plus-drift fit for the same ephemeris as its denominator. The reported errors assume the published uncertainty scale. [Offline replay](../experiments/orbital_clock.py)

| Orbit | Additional nuisance terms | Information retained | k ± benchmark standard error | χ² gain |
| --- | --- | ---: | ---: | ---: |
| Fixed ellipse | None | 100% | (1.392 ± 1.103) × 10⁻⁸ | 1.591 |
| DE441 | None | 100% | (1.395 ± 1.099) × 10⁻⁸ | 1.610 |
| Fixed ellipse | Annual sine and cosine | 0.01311% | (0.848 ± 0.964) × 10⁻⁶ | 0.774 |
| DE441 | Annual sine and cosine | 0.01454% | (0.965 ± 0.912) × 10⁻⁶ | 1.119 |
| Fixed ellipse | Annual and semiannual sine and cosine | 0.000005465% | (2.73 ± 4.72) × 10⁻⁵ | 0.335 |
| DE441 | Annual and semiannual sine and cosine | 0.00004472% | (2.87 ± 1.64) × 10⁻⁵ | 3.057 |

With one annual nuisance cycle the DE441 null has χ²=5.297 for seven degrees of freedom and the fitted model has χ²=4.178 for six. The uncertainty grows by a factor of 82.9. Deleting one date at a time gives k from −0.0393 to +1.669 in units of 10⁻⁶. Dropping MJD 58267 reverses its sign. In the two-harmonic DE441 control four residual degrees of freedom remain. The larger χ² gain measures improvement relative to that model's own nuisance-only fit. These retrospective fits share their data.

The eleven anomalistic phases are distinct, with a nearest separation of 9.48 days. Disjoint smooth periodic bumps centered on them can interpolate arbitrary eleven values, including the DE441 template after any chosen drift. Thus the numerical sensitivity above is conditional on a harmonic restriction. A calibrated constraint on the amplitude or rate of seasonal laboratory variation, repeated phase measurements with independent orbital differences, or measurements of environmental response and actual exposure windows could improve identification. These campaigns alone supply no independent attribution to a solar variation of α.
