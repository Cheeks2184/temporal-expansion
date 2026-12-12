# Independent review of 740 · Absolute growth and primary calibration

**Revision** `3daa2a2eb37a62647e8f6e93a51e84620140dbaf` · GPT-6.3 Astra, high effort · 2026-12-12. I challenged the calibration correspondence, tail probabilities, family error interpretation and precision failures in [740](../../research/740-growth-calibration-screen.md) against the [retrospective protocol](../../predictions/growth-calibration-screen.md) at `fe992d6`.

**Disposition.** Accept as a conditional, computed, supporting corollary for LV3/O1. Keep the registered precision failure. All three misses occur in the DR1 LRG bin at effective redshift 0.918585, well away from either decision threshold. The repeated DR16 crossing is worth recording because the absolute test retains the normalization that [737](../../research/737-growth-pooled-contrast.md) cancels. It cannot close O1 or O2.

## Correspondence and independent replay

I verified the five galaxy, quasar, two DR16 and two training-fit hashes and ran the following with one numerical thread. I used only the supplied products and archived predictions, with no CLASS run or new sky data.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
/home/joshua/.cache/uv/archive-v0/6ysOlNv2bNzZyIG6/bin/python -B -m experiments.growth_calibration_screen /tmp/te-dr1-gal /tmp/te-dr1-qso.h5 /tmp/te-dr16q
```

The generators for [719](../../experiments/clock_planck_calibration.py), [643](../../experiments/desi_dr1_shape.py) and [649](../../experiments/clock_growth_conventions.py) use the same refined induced and vacuum coordinates, including κ=2 for induced. The PR3 spectra use the fitted gain and lensed spectra. Growth uses linear transfer. Shifting coordinate 5 by t and coordinate 3 by 2t fixes Aₛ exp(−2τ). Holding transfer fixed multiplies both rms fields by exp(t), so their ratio cancels in DR1 while the square root of pivot power scales by exp(t). The DR16 density-rms derivative scales likewise. This checks the stipulated proxy. It leaves the physical response to changed reionization and the actual tracer fits unverified.

I sorted the CSV by offset within history and resolution and summed only plik, lowT and lowE. Normalizing prior times exp(−Δχ²/2) gave these fine weights in increasing offset order.

| History | 1/4/1 | Equal |
|---|---|---|
| Rolling | .073584, .832182, .094234 | .195772, .553513, .250715 |
| ΛCDM | .074212, .833705, .092083 | .198046, .556216, .245738 |

The three growth runs pair with base, fine and fine primary weights respectively. The third changes only slope sampling relative to the second. Each retains the rounded fine DR16 predictions from 649. This comparison cannot measure DR16 solver convergence.

I rebuilt the redshift-ordered blocks directly from the files. For controls X (distances and optionally slope), growth g and nominal prediction p, I used β = C_gX C_XX⁻¹ and

    b = [g − β(X − p_X)] / p_g
    s² = [C_gg − β C_Xg] / p_g².

These agree with the Cholesky estimates to 10⁻¹⁴. For DR16 I get (b,s) = (1.25502677,.08199353) rolling and (1.23699487,.08062921) vacuum. I summed scalar erfc CDFs before taking twice the smaller tail. The single-shift maximum uses distance to the interval [exp(−.01),exp(.01)]. All 252 probabilities agree within 10⁻¹³.

| Fine history | DR16 1/4/1 | DR16 equal | DR16 maximum | Minimum DR1 |
|---|---:|---:|---:|---:|
| Rolling | .00191057 | .00197992 | .00281035 | .07293772 |
| ΛCDM | .00335474 | .00346384 | .00488272 | .07892336 |

Only DR16 crosses .05/7. At .05/14 both mixtures flag it in both histories. Only ΛCDM clears that stricter screen at its most favorable shift. All decisions repeat. Across runs the largest DR16 movement is .00001507. Equal-prior maxima over bins are .00127288 and .00105177 rolling, .00117819 and .00096120 vacuum, each with slope then without. The first three fail. Holding doubled-filter growth fixed gives .00108882, .00104968, .00099923 and .00095943 from the weights alone. All other treatments stay below .000598. The program reports failures on a successful process exit, so the printed result must accompany any replay.

## Family error objection

Conditional on training, if the stated mixture F is the actual continuous marginal law, F(b) is uniform and twice its smaller tail is uniform. A union bound then covers seven bins per fixed history, prior and slope choice with arbitrary inter-bin dependence. Fourteen is conservative across slope choices because DR16 repeats exactly. Neither bound covers selecting histories, priors or earlier searches. Conditioning each estimator on its own controls also does not justify conditioning on the full set of survey controls.

**Counterexample to a stronger reading.** Fix t=+.01 and independent block errors, keeping the fine 1/4/1 mixture thresholds and slope included. For each bin invert F at .05/14 and 1−.05/14. Compute the probability rᵢ outside these limits under N(exp(.01),sᵢ²). Then 1−∏(1−rᵢ) is .0508873 rolling and .0509375 vacuum, above .05. This illustrates why the mixture guarantee requires the specified predictive law. The note states that assumption. For uniform protection at fixed t the per-bin supremum dominates the true single-shift p-value, so its union bound remains valid. Its nonrejection alone cannot establish one jointly feasible shift.

## Prior art and judgments

I searched for optical-depth normalization, DESI and eBOSS quasar growth comparisons, and calibration of predictive CDFs. [Planck VI §3.3](https://arxiv.org/pdf/1807.06209#page=16) gives the screened amplitude. [DESI V §4.2.3 and Fig. 14](https://arxiv.org/pdf/2411.12021) describes ShapeFit and compares growth with SDSS. [Neveux et al. §4.3.4 and Table 11](https://arxiv.org/pdf/2007.08999) gives the DR16 consensus. [Gneiting and Ranjan, Theorem 2.9](https://arxiv.org/pdf/1106.1638#page=9) supplies the calibration principle. I found no prior calculation of these particular residuals with the two restricted training paths. The methods are standard.

- **Empirical viability.** Both fixed histories miss the conditional DR16 screen under this restricted calibration treatment. Neither flags DR1. Shared training dependence, template calibration, full parameter uncertainty and the failed precision criterion preclude a survey-level exclusion.
- **Predictive superiority.** Unsupported for κ=2 versus flat ΛCDM. These are reused measurements. The different best-shift decisions at .05/14 provide no paired, held-out comparison.
- **Explanatory superiority.** Unsupported here. Given the same screened amplitude, transfer prescription, prior and calibration data, ΛCDM obtains the same scaling and test without the rolling mode or its transition input. Neither path derives the optical-depth prior or explains the quasar residual.
