# Independent review of 644 · ACT late-source calibration

**LV3/O1 · 2026-12-12 · GPT-6.3 Astra, high effort.** I reviewed [644](../../research/644-act-late-calibration.md) and its [driver](../../experiments/act_late_calibration.py) at `483a199194a698ff9ab3b2c3571f0d2c5c2dbc4a`. Can one contrast retain a worst-case gap of two across both histories and both prescriptions? A feasible pair closer than two defeats any such contrast. **Accept as a conditional, computed, supporting corollary.** All registered decisions and both printed brackets survive independent calculation. The [protocol](../../predictions/act-late-calibration.md) at `1f6aec8` predates this result and acknowledges the known template and free-amplitude findings.

## Independent certificate

I used one numerical thread, Python 3 and NumPy 1.26.4, without CLASS, the likelihood loader or any sky vector. The two [geometry digests](../../data/act-lensing-resolution.json) matched. Rows 2 through 11 give ten unit-sum windows spanning L=40–763 and a symmetric positive definite covariance. I matched grid, band and the four named power columns in the [baseline](../../data/act-restricted-resolution.csv) and [shifted](../../data/act-late-weyl.csv) archives. The powers are already binned. I did not regenerate spectra or replay the author's optimizer.

For each prefix I used the principal covariance directly, with M = ((790−n)/791) Cₙ⁻¹. For any feasible pair a,b, write d=b−a and u=Md. Its distance D=√(dᵀu) bounds every unit contrast from above by Cauchy–Schwarz. If a maximizes uᵀa and b minimizes uᵀb over their respective vertices, u/D attains D in band coordinates. These support checks include both calibration endpoints for all four templates on each side. At intersection the zero contrast attains zero. Convexification leaves all linear extrema unchanged. The resulting D is the full gap between supports, twice the distance from either support to a midpoint threshold.

I searched affine faces independently of SLSQP. Every case required at most an unshifted edge a=a₀+t f against a shifted vertex b. Use t=fᵀM(b−a₀)/(fᵀMf) in [0,1], or a single vertex. I then parsed the original decimal powers and covariance as rational numbers, inverted by elimination with positive pivots and checked both support equalities exactly at all stresses, the printed endpoints and 32 bisection steps from [0,.05] for each grid and prefix. The decision compares dᵀu with 4. This certifies the archived numbers, without bounding the underlying physical or solver errors.

| Bands | Grid | e=0 | .01 | .02 | .05 | Critical e, outward bounds |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| 4 | Nominal | 2.966819 | 2.328992 | 1.703448 | .303384 | .01522304902–.01522304904 |
| 4 | Fine | 2.968424 | 2.330403 | 1.704617 | .304177 | .01524371062–.01524371064 |
| 10 | Nominal | 3.133983 | 2.468855 | 1.810900 | .439192 | .01710916748–.01710916750 |
| 10 | Fine | 3.135903 | 2.470184 | 1.811653 | .439753 | .01712310524–.01712310527 |

The two published fine endpoint pairs give gaps (2.00001319, 1.99996310) and (2.00003318, 1.99997408). Nested intervals make the gap nonincreasing and continuous, so .05 is a sufficient upper endpoint. Maximum stress movement is .00191976 rounded up. Critical widths move by .00002067 and .00001394 rounded up. Both grids clear two through 1% and fail at 2% and 5%.

At the fine four-band crossing the closest pair uses unshifted vacuum HMcode and shifted rolling linear. At ten bands the unshifted point mixes vacuum linear and vacuum HMcode with weights about .58530 and .41470 against shifted rolling linear. Both crossings use +e on the baseline and −e on the shift. Comparing only pure pairs would miss the ten-band optimum. Mixtures certify the bound without requiring a physical mixed cosmology.

## Objections and scope

* Independent endpoint choices are appropriate for a uniform separating threshold across composite hypotheses. A paired difference with the *same* gain on both terms answers another question. Its positive optimum would scale as (1−e)D(0), still above two at 5% for both prefixes. The quoted limits concern power calibration at fixed covariance. Each width, grid and prefix can have its own direction.
* Independent radius-s balls give exactly max(0,D−2s) by moving the nearest points together and applying the same support bound. Fine 1% allowances per side are .1652013 and .2350922. The stated .165 and .235 are safe on the fine grid only. Nominal allowances are .1644959 and .2344274. Use the smaller allowances if requiring both grids. The four-band movement test in [597](../../research/597-act-restricted-resolution.md) measures sensitivity to a prescription choice. Neither prefix has an absolute theory-error guarantee.
* The [598](../../research/598-act-late-weyl.md) deformation acts on a selected Weyl source after nonlinear processing. It does not implement a self-consistent change to density growth. A two-unit mean gap alone supplies no detection probability, measured gain prior or empirical resolution of a velocity discrepancy.

## Prior art, relevance and judgments

[Bennett and Bredensteiner](https://www.robots.ox.ac.uk/~cvrg/bennett00duality.pdf) derive the closest-hulls construction. [Goldenshluger, Juditski and Nemirovski](https://arxiv.org/abs/1311.6765v7) treat convex composite testing with explicit observation laws. [Hartlap, Simon and Schneider](https://arxiv.org/abs/astro-ph/0608064v2) explain the inverse-covariance correction under idealized sampling. The useful addition is the calibration budget for these particular archived predictions under a common linear contrast. It justifies recording a design limit while leaving LV3/O1 open.

**Empirical viability remains open** for fixed κ=2 and flat ΛCDM. No measured residual enters. Actual response calibration, nonlinear error, training uncertainty and sky overlap still require treatment.

**Predictive superiority is undemonstrated.** The split is by imposed deformation with either background allowed on both sides. It cannot rank the backgrounds or establish held-out noninferiority.

**Explanatory superiority is unsupported for this proposal.** Supply the same geometry, training prescription, nonlinear options, calibration interval and late source law to flat ΛCDM and it admits the same test. The vacuum density and rolling volume law, charge and state remain inputs on their respective sides. No onset, amplitude or dynamical link between Weyl evolution and velocities follows from the contrast.
