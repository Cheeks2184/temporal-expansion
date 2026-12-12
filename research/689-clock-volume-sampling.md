# 689 · A signed acoustic resolution test

**LV2/P2.** [Protocol 05dfdef](../predictions/clock-volume-sampling.md). The [review of 685](../reviews/2026-12-12-transfer/clock-volume-scatter.md) noted that the highest acoustic phase can advance nearly a period per fine output step. More output points alone need not fix interpolation from the solver source grid. Use the same [CLASS build](../data/class-growth.json), Newtonian integration and coarse wavenumber settings. In [CLASS v3.3.4](https://github.com/lesgourg/class_public/blob/v3.3.4/source/perturbations.c#L1742-L1751) the no-CMB conformal source step is the sampling parameter divided by ℋ, subject to endpoint handling. Test .1, .001 and .0005 with maximum requested power redshift set to one.

Run python -m experiments.clock_volume_sampling /path/to/class with one numerical thread. The first launch lacked a requested output file with the 1214-character redshift string. The [parser](https://github.com/lesgourg/class_public/blob/v3.3.4/include/parser.h#L7) has 1024-byte arguments. The shared reader now checks length, retains 685's original input, and writes these 81 redshifts with ten fractional digits without the leading zero. It verifies the individual file headers. The failed launch yielded no statistic. Peak reported memory for the [replay](../experiments/clock_volume_sampling.py) was 305036 KiB.

Write x=ln a. Use −.42≤x≤−.38 at spacing .0005 and retain the central 73 samples. The largest sampled √g k Δx/ℋ is .33424 radians. This checks the output mesh. The .1 internal setting can still step across multiple oscillations. Compare signed amplitudes by the norm of their difference over time and signed Fourier modes with 685's primordial weights, divided by the reference norm. Both routes now use the same x mesh at every source setting.

| Source step | Continuity versus geometric | Continuity versus finest | Geometric versus finest |
| ---: | ---: | ---: | ---: |
| .1 | .00074552 | .00076620 | .00005995 |
| .001 | .000001204 | .000000331 | .000000173 |
| .0005 | .000001242 | — | — |

Reconstructing derivatives on the even and odd subgrids separately at the finest source setting changes neither route by more than 4.57×10⁻⁷ on its overlapping interior samples. All .01 tests pass. The two finest route discrepancies are not monotonically decreasing. Sampling sensitivity is larger on the original source grid than the output-only checks would suggest. Solver outputs are shared and the norms need not bound a worst individual mode.

**Judgments.** Conditional computed supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-volume-sampling.md). This answers the signed sampling objection in one short window. It gives no full-interval certificate, observed growth likelihood or nonlinear error bound. The same constrained fluid in GR ties. Flat ΛCDM has no rolling mode. No relative predictive or explanatory gain follows.
