# Independent review of the DR16 quasar radius and displacement test

**LV3/O1 · 2026-12-12 · GPT-6.3 Astra, high effort.** Accept [582](../../research/582-eboss-qso-radius.md) at `8f632634ceb8934b1868a1196625da684f627ea4` as a **conditional, computed, supporting corollary**. The case for recording it is that a published alternative to the h-dependent smoothing convention could have reversed [581](../../research/581-eboss-qso-transfer.md)'s absolute failure for one or both histories. It does not. No blocking numerical finding. Clarify that the tabulated distance minimum allows both distances to move. The single-coordinate answer is also affirmative, at greater cost.

## Evidence and prior art

I checked the three [manifest](../../data/eboss-qso-transfer.md) hashes against the supplied DR16 files and Hou PDF. [Hou et al. v2](https://arxiv.org/pdf/2007.08998v2#page=15), equations 49–52, agree with the released order, means and covariance at printed precision. At z=1.48 the combined vector is (30.21, 13.23, 0.462) in D_M/r_d, D_H/r_d, fσ₈. [Appendix D2](https://arxiv.org/pdf/2007.08998v2#page=21) explicitly credits Sánchez (2020, arXiv:2002.07829) for the radius motivation. I checked that attribution in Hou only. D15–18 give (30.21, 13.23, 0.458) with upper triangle (0.6227, 0.01424, 0.02235, 0.2195, −0.007246, 0.001958), including systematics. All entries match the driver. D11–14 are configuration space alone. D7–10 use H r_d. Neither substitutes for these inputs. Minimum covariance eigenvalues are 0.00091944 and 0.00087898 in the two bases. The 12 Mpc matrix has only published precision.

The [radius specification](../../predictions/eboss-qso-radius.md) at `794f5e6` explicitly reuses inspected data and inherits the [581 gates](../../predictions/eboss-qso-transfer.md). The fixed-radius idea and alternative consensus are prior work. [535](../../research/535-wigglez-growth-geometry.md) already applies Gaussian block conditioning. The added result is the robustness check and minimum shifts for these endpoints. I used only the supplied paper, project sources and specified inputs.

## Replay and independent calculation

I ran the [driver](../../experiments/eboss_qso_radius.py) with one numerical thread, NumPy 2.5.5, SciPy 1.18.1 and the supplied CLASS executable matching the [local digest](../../data/class-growth.json).

```sh
OMP_NUM_THREADS=1 OMP_THREAD_LIMIT=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 BLIS_NUM_THREADS=1 \
  python -B -m experiments.eboss_qso_radius /tmp/temporal-class-334/class_public-3.3.4/class /tmp/te-dr16q
```

All table values reproduce. Maximum fractional prediction and absolute score changes are 0.0000181818 and 0.001414914, inside 0.0005 and 0.01. The 8 h⁻¹ Mpc scores reproduce 581 in total then cb order. The optional radii leave the old default of [the spectrum routine](../../experiments/boss_primary_growth.py) intact.

I separately ran the fine CLASS inputs, interpolated the background with PCHIP and converted native wavenumber and power to Mpc⁻¹ and Mpc³ by multiplying by h and dividing by h³ respectively. Integrating k³P(k)W²/(2π²) over d ln k with W(t)=3(sin t−t cos t)/t³ and t=kR gives the variance at R=8/h or 12 comoving Mpc. Thus the second radius in native units is 8.059537 for rolling and 8.197042 for flat ΛCDM. There is no factor of 1+z. Differencing the rms at 1+z=2.48 exp(∓0.005) in that order and dividing by 0.01 gives (0.366742214, 0.368343492) and (0.368640388, 0.370243919) at 12 Mpc. This tests the conversion and derivative with the same underlying solver. For scale-dependent growth, interpreting either derivative as the fitted tracer observable remains an assumption.

For residual r = model minus observation and precision P = C⁻¹, I used rᵀPr and (Pr)₃/√P₃₃ for the full score and signed conditional pull. Conditional widths are 0.03036246 and 0.02968618. I solved for the first growth rescaling by scalar root finding and minimized dᵀD⁻¹d in the original distance coordinates by constrained SLSQP, with D the marginal distance covariance. Both full ≤7.815 and pull² ≤3.842 were imposed. The independently computed minima agree at table precision.

In detail, let c be the unwhitened distance-growth covariance column and a=D⁻¹c. A displacement d changes the conditional numerator by −aᵀd. To correct a negative miss by Δ requires −aᵀd ≥ Δ. Equality at d=−Δc/(aᵀc) minimizes the marginal norm. The full scores at that boundary range from 4.96723 to 5.47683. At fixed geometry the original distance score stays below 7.815−3.842, so growth alone also first passes at the conditional boundary. These feasibility checks are essential to both minima.

**Scope of “either distance.”** Holding the other distance fixed instead gives dᵢ=−Δ/aᵢ and cost |dᵢ|√(D⁻¹)ᵢᵢ. Across all eight cases, shifting D_M/r_d alone by −0.987 to −0.803 costs 1.018–1.251 marginal geometry units and gives full scores 5.883–6.730. Shifting D_H/r_d alone by +0.833 to +1.023 costs 1.779–2.186 and gives 5.133–6.138. Each passes both gates at the unrounded boundary. The joint minimum in 582 is smaller. None of these independent coordinate changes demonstrates an attainable cosmological fit.

## Judgments

- **Empirical viability.** At 12 Mpc the four full scores span 10.021–10.608 and conditional pulls span −3.164 to −3.082. Both fixed histories fail both descriptive screens in both bases. The same quasars, rounded covariance, fixed training endpoints and unvalidated tracer transfer limit generalization. A calibrated estimator replay with training uncertainty could change the assessment.
- **Predictive superiority.** The 12 Mpc separations are 0.069059 and 0.069090, below the one-unit leverage screen. No independent replication, cumulative score or preference follows from this retrospective change of basis.
- **Explanatory superiority.** Unsupported here. Flat ΛCDM with the same calibration, matter conventions, linear solver, smoothing prescription and survey assumptions recovers the same displacement argument. Substituting the rolling clock and its boundary data for vacuum energy derives neither the smoothing scale nor the tracer response. LV3 remains open.
