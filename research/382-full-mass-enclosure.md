# How tightly do twenty adaptive mass bins bound the twelve-lens likelihood?

**LV3/D40.** The [registered finite-work test](../predictions/restricted-cluster-gas.md) at 75b4324 uses the four previously fixed pairs of calibration offset and scatter in each trained geometry. Its target is a strictly positive lower likelihood and a joint natural-log width below 0.01. The calculation is retrospective with respect to the earlier quadratures. It gives each geometry the same twelve measured shear profiles, 1,000 native mass/concentration pairs per lens, uniform log-mass measure on [30,39] and calibration prescription. [Measurement and source manifest](../data/restricted-cluster-inputs.json) · [Native shear model](https://github.com/abmantz/fgas-cosmo/blob/759723f51e236f1932648fbe32bd86b207694196/src/lensing.cpp)

The [experiment](../experiments/cluster_mass_enclosure.py) uses the binary64 geometry and mass-independent inputs returned by the pinned native release. It bounds the analytic NFW and calibration profiles at those inputs. With 112-bit ball arithmetic it computes the aperture, its Jacobian, convergence and excess surface density at each bin edge. The geometric-series remainder near the removable singularity is included. The two monotonicities and the pole treatment follow [note 364](364-native-shear-enclosure.md). The Gaussian calculation retains endpoint and standardization errors, differences same-side complementary probabilities, and sums both halves across the mean. At more than 14 standard deviations the tail interval includes zero and the positive Mills upper bound at 14. All bins and original draw weights enter the sum. Each draw starts with eight equal bins and bisects its largest absolute uncertainty across the four calibrations twelve times. All mass endpoints are dyadic. The exact Gaussian normalization and the release's floating-point profile constants are distinct inputs. [Arb interval arithmetic](https://arxiv.org/abs/1611.02831)

| Geometry | Log offset | Scatter | Joint log lower | Joint log upper | Width upper |
| --- | ---: | ---: | ---: | ---: | ---: |
| Vacuum | −0.137 | 0.0003 | −105.560175 | −99.901226 | 5.658949 |
| Vacuum | 0.083 | 0.031 | −106.034990 | −94.816300 | 11.218690 |
| Vacuum | −0.271 | 0.29 | −110.099676 | −96.545053 | 13.554623 |
| Vacuum | 0.319 | 0.71 | −116.101573 | −99.590678 | 16.510895 |
| Restricted | −0.137 | 0.0003 | −105.731279 | −100.036383 | 5.694896 |
| Restricted | 0.083 | 0.031 | −105.932606 | −94.828238 | 11.104368 |
| Restricted | −0.271 | 0.29 | −110.193331 | −96.650564 | 13.542767 |
| Restricted | 0.319 | 0.71 | −116.092823 | −99.574426 | 16.518397 |

All 24,000 central checks at log mass 34.5 passed. The largest discrepancies from the original binary were below 1.92×10⁻¹⁵ in log aperture ratio and 4.91×10⁻¹⁴ in shear χ². Every integrated lower bound is positive. The table rounds outwards to millionths. Each of the eight computed brackets exceeds its width gate. This measures the precision of the enclosure, with the upper and lower integrands allowed to differ across each whole bin. The previous pointwise quadrature comparison and this full-support check answer different questions.

**Scientific assessment.** The eight controls give no change in empirical adequacy or predictive standing relative to ΛCDM. No production prior integral, evidence contrast or new calibration has been evaluated. The gravitational and material input comparison is unchanged. The calculation uses the analytic lens law conditional on the shared native geometry. It leaves the unvisited literal floating-point projection branches, upstream distance integration and joint nuisance prior outside its certification. Before extrapolating to production, investigate a higher-order bound on the *integrated* shear response against the calibration density within a smooth pole-free bin. Further mesh refinement alone has no validated cost or error scaling here. Independent arithmetic review is pending.
