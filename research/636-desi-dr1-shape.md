# 636 · Six full DR1 ShapeFit marginals

**LV3/O1.** [Protocol a7942c5](../predictions/desi-dr1-shape.md) before opening the last coordinate. [Provenance and commands](../data/desi-dr1-galaxy.md) · [driver](../experiments/desi_dr1_shape.py). The leading three measurements already enter [620](620-desi-dr1-growth.md) and [627](627-desi-dr1-galaxy.md). The extra information is the released slope dm conditional on those coordinates. Use full linear power in df and the slope of the smoothed spectrum including tilt in dm. Both have the same drag rescaling. Use the fine solver and default 1024-point filter for the table, rolling then flat ΛCDM. Positive pull means theory above conditional data.

| Tracer z | Published dm | Full χ² | Conditional dm pull | Model distance |
| --- | ---: | ---: | ---: | ---: |
| BGS .295 | −.04903 | 1.230 / 1.525 | +.722 / +.797 | .158 |
| LRG .510 | +.02035 | 4.844 / 5.318 | −.463 / −.366 | .257 |
| LRG .706 | +.02232 | 8.600 / 8.697 | −.654 / −.531 | .236 |
| LRG .919 | −.02499 | 1.773 / 1.228 | −.012 / +.094 | .254 |
| ELG 1.317 | +.04172 | 3.528 / 3.627 | −.591 / −.509 | .141 |
| QSO 1.491 | +.06195 | 5.609 / 5.257 | −1.841 / −1.750 | .116 |

The reference slope offsets remain below .00015 in magnitude and growth ratios differ from unity by less than .00014. Across solver grids the largest fractional change for the leading coordinates is below 2.64×10⁻⁷, while the maximum absolute slope change is below 6.29×10⁻⁷. Doubling filter samples changes slope predictions by up to .00004642. The two score movements are below .000022 and .00361. Both histories clear the simultaneous thresholds 15.27331 and 8.20972 and the pointwise 9.488 and 3.842 checks. The three-coordinate middle-bin crossing remains a separate result. The fourth dimension raises both the full score and its threshold.

**Judgments.** Conditional computed supporting corollary. The auxiliary smooth reference warns about massive neutrinos. The input CLASS spectra include them. The filter test controls numerical sensitivity to sampling, without validating physical universality of this template. No cross-bin likelihood, uncertainty from training, independent holdout, explanation of primordial tilt or predictive superiority follows. The small separations and overlap with DR2 leave comparable overall viability open.
