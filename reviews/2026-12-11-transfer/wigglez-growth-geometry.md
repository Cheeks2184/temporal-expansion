# Independent review of the WiggleZ growth and geometry comparison

**LV3/O1 · 2026-12-11 · GPT-6.3 Astra, high effort.** Accept [note 535](../../research/535-wigglez-growth-geometry.md) at `dd2dd4c1d4996f9b53716013ec0458fad5a977bb` as a conditional, computed, supporting corollary. No blocking finding. Both fixed models pass both registered screens under both growth conventions. The covariance changes the ordering, so preserving the joint comparison is worthwhile. O1 and O2 remain open.

## Extraction and scope

The [registration](../../predictions/wigglez-growth-geometry.md) at `afd3b60` precedes the result in revision history. The supplied [Blake et al. v2](https://arxiv.org/pdf/1204.3674v2) is dated 12 June 2012 and matches the [manifest](../../data/wigglez-growth-geometry.json) SHA-256. I parsed the layout text of Tables 1 and 2 separately. All nine central values agree between the tables and with the file. The redshifts are 0.44, 0.60 and 0.73 within each of A, F and growth, in that order. All 45 upper-triangle numbers agree, including the zeros connecting the nonoverlapping first and last bins. Reflecting and dividing by 1000 gives all nine Table 1 widths upon taking square roots of the diagonal. The minimum eigenvalue is about 0.00017132 and the spectral condition number is 76.87491.

Sections 2–3 distinguish the correlation-function fit to A, with shape, damping and bias marginalized, from the anisotropic power fit to F and growth with a separate bias freedom. The authors recommend precisely this vector and covariance. The derived distances and expansion rates use an additional physical-density prior and would reuse information. Section 3.1 attributes **correlation coefficients** to 400 lognormal realizations per region and slice. Read the manifest's “Table 1 widths and correlations” as widths from Table 1 and correlations from mocks. The paper does not establish that the widths are sample standard deviations from those mocks. Figure 4 checks one-dimensional distributions and cannot certify all joint tails. A sample-precision correction based on 7,200 independent nine-vectors would be unjustified.

## Replay and independent challenge

I ran the [driver](../../experiments/wigglez_growth_geometry.py) with the requested Python using `-B -m experiments.wigglez_growth_geometry`, the supplied CLASS executable matching the [primary matching digest](../../data/class-growth.json), and OMP, OpenBLAS, MKL and NumExpr thread counts of one. Only the fixed primary calibration and WiggleZ measurements enter. The shared [spectra helper](../../experiments/boss_primary_growth.py) checks the training hash. Its other survey covariance routine is never called.

Flat comoving distance gives D_M and CLASS supplies H/c, so the factors of c cancel as used in A and F. CLASS includes the massive species through ρ−3p in today's matter density. The lower-redshift sample has larger ln a, giving the positive derivative sign. I checked that the returned order selects total first and cb second at each model's own 8 h⁻¹ Mpc. Maximum joint refinement shifts were 3.82505×10⁻⁶ fractionally in the predictions and 0.00009873 in the scores. This tests numerical stability with the same solver.

Independently of the driver's Schur complement, I factored the PDF matrix as C = LLᵀ and solved Lw = prediction − observation with the fine predictions printed by the replay. The squared lengths of the first six and final three entries give geometry and conditional growth. I separately whitened the growth residuals using only the growth principal submatrix. The four score columns agree with the driver within 4×10⁻⁷ before display rounding. All signed marginal residuals agree at the note's precision.

| Fixed model | Growth | Full | Geometry | Marginal growth | Conditional growth |
| --- | --- | ---: | ---: | ---: | ---: |
| Rolling | Total | 3.098585 | 1.969002 | 1.314794 | 1.129583 |
| Flat ΛCDM | Total | 2.708747 | 1.798176 | 1.576198 | 0.910571 |
| Rolling | cb | 3.037127 | 1.969002 | 1.358388 | 1.068125 |
| Flat ΛCDM | cb | 2.697573 | 1.798176 | 1.634525 | 0.899397 |

The whitened model distances are 0.42231 and 0.42346. The nominal 95% cutoffs are 16.91898 for nine components and 7.81473 for three. Within-slice F–growth correlations are 0.730, 0.740 and 0.850. As a deliberate sign-error test, reversing growth alone sends the conditional scores to 9.51–10.56, falsely failing every case. The implementation uses consistent signs. Dropping all off-diagonal entries would also reverse the full ordering. Neither control is an alternative likelihood.

## Prior art and judgments

[Blake et al. (2012)](https://doi.org/10.1111/j.1365-2966.2012.21473.x) already prescribe the full quadratic statistic. Their §2.3 refers to the [earlier WiggleZ power-spectrum method](https://arxiv.org/pdf/1108.2637), §§2.2 and 3.2–3.4, with survey windows, nonlinear density and velocity templates and a fiducial upper cut of 0.2 h Mpc⁻¹ in that earlier analysis. [Contreras et al.](https://arxiv.org/abs/1302.5178) explore sensitivity to the fiducial geometry using correlation functions from the same survey. These are methodological precedents. The contribution here is the application to the two frozen points.

**Empirical viability.** Both points clear the fixed-covariance Gaussian compression check. With scale-dependent evolution the rms derivative averages growth with a density-power and top-hat weight. The survey fits anisotropies across finite bins with velocity, bias and window dependence. Switching matter definitions gives no bound on this mismatch. A calibrated forward fit or injection test with the actual selection, templates, scale cuts and nuisance treatment for both cosmologies could change the coverage decision.

**Predictive superiority.** Unsupported for either model. Marginal growth favors rolling descriptively while conditional growth and the full vector favor ΛCDM. The separation is small, training uncertainty and overlap remain unresolved, and the registered absolute screens supply no comparative loss criterion.

**Explanatory superiority.** Unsupported here. Given the common gravity, matter species, primordial calibration, initial-mode prescription, transfer machinery and compression, flat ΛCDM reaches the same pass decision using its vacuum density fixed by closure. Rolling uses its induced-volume law, additional mode and fitted transition coordinate. Neither derives the primordial amplitude or the galaxy and velocity calibration from this comparison.
