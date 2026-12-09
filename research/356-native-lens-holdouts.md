# Do independent native mass tables resolve the off-center lens likelihood?

**LV3.** The [registered controls](../predictions/restricted-cluster-gas.md) compare tabulations in native log mass with direct native likelihood integration at each of two fixed backgrounds. They test the independent numerical response needed to integrate the shared priors of the cluster sample. They are retrospective controls on the existing cluster release, with numerical choices committed before the corresponding runs. Individual likelihood terms and sums are evaluated at the same four offset/scatter pairs for both cosmologies. No new cosmological data were exposed or fitted.

The [first calculation](297-cluster-shell-geometry.md) at registration e68cd27 failed at least one gate in each of eight cases. The maximum log error was 0.00198348 for a required tolerance of 0.0001. A single log-mass panel did not adequately resolve even the un-interpolated native integral at broad scatter. The follow-up registered at 750c93b retains every holdout and tolerance. It uses 512 and 1024 table panels and integrates each draw on eight subintervals of the same clipped log-mass interval. The direct rule uses 16 and 32 nodes per subinterval; both table resolutions use 32. Each check below gives the greater of the worst individual error and the absolute error in the twelve-lens sum.

| Geometry | Log offset | Scatter | Direct refinement | Mesh refinement | Fine vs direct |
| --- | ---: | ---: | ---: | ---: | ---: |
| Vacuum | −0.137 | 0.0003 | 9.60e−14 | 1.67e−6 | 3.48e−7 |
| Vacuum | 0.083 | 0.031 | 1.16e−14 | 1.79e−6 | 1.02e−7 |
| Vacuum | −0.271 | 0.29 | 1.78e−12 | 1.69e−5 | 3.33e−6 |
| Vacuum | 0.319 | 0.71 | 5.31e−12 | 2.25e−5 | 4.77e−6 |
| Induced | −0.137 | 0.0003 | 1.65e−13 | 1.72e−6 | 1.12e−7 |
| Induced | 0.083 | 0.031 | 8.66e−13 | 1.77e−6 | 1.16e−7 |
| Induced | −0.271 | 0.29 | 1.50e−12 | 1.87e−5 | 3.23e−6 |
| Induced | 0.319 | 0.71 | 4.51e−12 | 2.57e−5 | 4.68e−6 |

All eight cases passed the original gates on refinement. This identifies adequate resolution on the specified off-center points. In particular the direct check and the interpolated calculation share the native per-draw aperture, concentration, shear and clipping definitions. They do not supply two independent cosmological evidence estimates. The larger relative error of a likelihood extremely far from the calibration center can survive a small absolute tail bound. The ±12-width clipped integral may even vanish when the full integral is strictly positive. Applying it unchanged to all production draws would need a prior-weighted budget for omitted likelihood or a genuinely full-support evaluation.

**Reproduction and decision.** All 49 files in the [release manifest](../data/restricted-cluster-inputs.json) matched the archived fingerprints. Use the native C++ build command and pinned release in [note 297](297-cluster-shell-geometry.md), and one numerical thread. Run `python -m experiments.cluster_native_mass_tables /path/to/fgas-cosmo /path/to/native-control --refined` for the second table. Omit the switch to reproduce the original failed control. The [implementation](../experiments/cluster_native_mass_tables.py) prints all individual maxima and summed errors per case. The cluster likelihood has not established absolute empirical viability or predictive superiority for either endpoint. Explanatory comparison is unaffected. The next numerical question is how to account for tail support and evaluate all production points efficiently before assessing the registered error budget.
