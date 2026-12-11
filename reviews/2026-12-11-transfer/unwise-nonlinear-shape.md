# Independent review of ACT–unWISE source allowances and nonlinear shapes

**LV3/O1 · 2026-12-11 · GPT-6.3 Astra, high effort.** I challenged [note 467](../../research/467-unwise-joint-source-allowance.md) at `5f02892` and the working [note 470](../../research/470-unwise-nonlinear-nuisance-shape.md) against the registrations at [dba0f77](../../predictions/unwise-joint-source-allowance.md) and [1e1cb6a](../../predictions/unwise-nonlinear-nuisance-shape.md). The working code, note 470 and derived CSVs reviewed against base `4bfd28a` match the subsequent commit `8ae7768`. I used NumPy 2.5.5 on one numerical thread, without the project estimators, CAMB, CLASS or measured sky vectors.

**Verdict and relevance.** Accept both as conditional, computed, supporting corollaries. The registered 10% off-grid class admits a violation. Even at central nuisance inputs the linear reference cannot reproduce either specified nonlinear template within 0.5 after refitting. This matters for selecting a survey prediction and scale cuts. Keep LV3/O1 open. One wording correction about priors is warranted below.

## Covariance and signed projection

I verified all hashes in both auxiliary manifests and checked the [release mapping](https://github.com/ACTCollaboration/unWISExLens_lklh/blob/6302c30d9e70f8e4ff2d4a84a9977b4471705179/unWISExLens_lklh/config_files/covmat_filenames_baseline.yaml) and [likelihood](https://github.com/ACTCollaboration/unWISExLens_lklh/blob/6302c30d9e70f8e4ff2d4a84a9977b4471705179/unWISExLens_lklh/unWISExLensLklh.py#L179-L256). Blue rows and Green columns belong in the upper right. I assembled the full 236-dimensional covariance first and selected zero-based indices 60–66 and 178–184 before inversion. A precision submatrix would condition on omitted data. The ACT factor on this marginal covariance is 399/384, with dimension 14 even when four coefficients are subsequently fitted. The matrix is symmetric, with extreme eigenvalues 1.47567×10⁻¹⁷ and 1.21426×10⁻¹⁵ and condition number 82.28553.

Whitening by eigenvectors and inverse square roots, I reconstructed the [467 components](../../data/unwise-joint-source-allowance.csv) by sample, band edge and component. The maximum absolute-integral discrepancy against [453](../../data/unwise-projected-error.csv) is 2.55338%. All 16,384 independent band corners give maximum 10.64523516. The 64 common sign and nuisance trials give maximum 7.23953881 at (3.9, 0.36582, 0.7, 0.780988) in (b_B, s_B, b_G, s_G) order, for fractional signs (−,+) or their global reverse. Thus 0.046969371 suffices at equality and above 0.069065173 the witness exceeds 0.5. The box permits incompatible signs across overlapping windows. The witness uses **two** shifts shared across samples, with opposite component signs. Neither construction measures a physical nonlinear error.

In the flat kernel, dividing the negative convergence weight by χ² gives −(1−χ/χ★)/χ. It multiplies the negative Weyl–cold-plus-baryon cross spectrum in the density term. The magnification term instead contains another negative weight −χ times the source efficiency and positive Weyl auto power. The factor 5s−2 can change sign for Blue. The implementation retains the signed angular response, applies a positive power ratio once to each spectrum at matching physical k and z before integration, and splits the vectors before taking norms. Only the enclosure uses absolute weights. I checked the source code and [release kernels](https://github.com/ACTCollaboration/unWISExLens_lklh/blob/6302c30d9e70f8e4ff2d4a84a9977b4471705179/unWISExLens_lklh/unWISExkappa_model.py). The boost relies on CAMB's default total-matter variable. Explicitly naming both `delta_tot` arguments would remove that dependency. I checked the refinement logic, but the fine [bands](../../data/unwise-nonlinear-bands.csv) alone cannot independently verify the quoted 0.000150 coarse-to-fine drift or radial integrals.

## Independent fit and challenge

For whitened designs T and R and nuisance box X in (b_B, 5s_B−2, b_G, 5s_G−2), the function min over y in X of ‖Tx−Ry‖ is convex in x. Interpolating feasible minimizers proves the inequality, hence some vertex attains the maximum. This argument would need revisiting with nonlinear nuisance terms or moving covariance. All three designs have rank four. The 81-face check is valid here because every free-column subset has independent columns.

I independently minimized in a unit hypercube by cyclic exact scalar minimizations clipped to each interval. For all [36 fits](../../data/unwise-nonlinear-scores.csv) the largest residual discrepancy was 2.14×10⁻¹⁴ or less. Every equal-input regional and total norm agreed within 9×10⁻¹⁵. The maximum projected-gradient residual for the stored solutions in physical (b,s) coordinates was below 1.1×10⁻¹² for half the squared objective. The inside and outside designs sum to the full design within 3.1×10⁻¹⁵ per whitened entry.

| Target → reference | Central equal inputs | Central refit | Maximum refit |
| --- | ---: | ---: | ---: |
| Takahashi → linear | 3.587684 | 2.708789 | 9.082535 |
| HMcode → linear | 3.591141 | 2.685396 | 9.138378 |
| Takahashi → HMcode | 0.114367 | 0.061310 | untested |
| HMcode → Takahashi | 0.114367 | 0.061645 | untested |

Both maxima have target and fit at (3.9, 0.54418, 0.7, 0.525012). Both central linear fits hit the lower Blue slope. **Minor objection.** Omitting the Gaussian penalty gives greater freedom *inside* the chosen rectangle. A Gaussian also has tails outside it, so there is no unconditional ordering. As a retrospective challenge, even freeing all four linear coefficients over the reals leaves central orthogonal distances 1.566254 and 1.568024, respectively. The central decision survives.

**Retrospective interior check.** Failure at every vertex alone would not imply failure throughout X. For each nonlinear model take the unit vector q along the stored case 1 whitened target minus fitted linear vector. By Cauchy–Schwarz, every pair has distance at least

    min over x in X of qᵀTx − max over y in X of qᵀRy.

Both scalar extrema are vertex searches. Using all 16 vertices for each gives lower bounds rounded down to 0.82669 and 0.82008, respectively. Case 1 attains 0.82669606 and 0.82008313. This numerical separation check applies only to the archived fine designs and box. It was outside the registered maximum test.

## Prior art and judgments

[Farren et al.](https://arxiv.org/abs/2309.05659) and the [ACT release](https://lambda.gsfc.nasa.gov/product/act/actadv_dr6_lensing_xunwise_info.html) supply the measurement framework and richer nuisance modeling. [Hartlap et al.](https://arxiv.org/abs/astro-ph/0608064) address precision bias from finite simulations. [Takahashi et al.](https://arxiv.org/abs/1208.2701) and [Mead et al.](https://arxiv.org/abs/2009.01858) calibrate matter prescriptions. Their calibration accuracies do not extend automatically to these two signed spectra or the entire projection, which reaches 10 Mpc⁻¹ and z=3. The contribution here is the particular blinded error allocation and refit test.

- **Empirical viability remains open.** The reference fails a synthetic approximation budget. Neither cosmology has a sky residual in this test.
- **Predictive superiority remains open.** Agreement between the two nonlinear central templates can hide shared errors. Their directed fits are distinct and give no ranking against observations. No κ=2 nonlinear target was calculated.
- **Explanatory superiority is unsupported here.** Identical background, linear transfers, kernels, covariance and nuisance freedoms are available to both prescriptions. Each adds a simulation-calibrated response and the same species-ratio assumption. Neither derives a cosmological input. A controlled nonlinear response for each cosmology or prospectively restricted support, with the remaining nuisance responses, is needed before survey scoring.
