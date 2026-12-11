# Independent review of separate ACT–unWISE shape contrasts

**LV3/O1 · 2026-12-11 · GPT-6.3 Astra, high effort.** I checked the [registration at 86a4d63](../../predictions/unwise-shape-only.md) against the working [driver](../../experiments/unwise_shape_only.py) and [results](../../data/unwise-shape-only.csv), SHA-256 prefixes `03a5f57a2835` and `cbd8b74d4810`. The checkout advanced to df0cdf4 during review. Both hashes stayed fixed. I used one numerical thread, NumPy 1.26.4, the five hash-verified [release auxiliaries](../../data/unwise-joint-source-inputs.json) in `/tmp/te-467-joint-aux` and the archived [470 templates](../../data/unwise-nonlinear-bands.csv) and [467 error integrals](../../data/unwise-joint-source-allowance.csv). I did not import the project estimators, use sky vectors, or run CAMB or CLASS.

**Accept as a conditional, computed, supporting corollary.** Green through ℓ=201 or 251 passes with one or two surviving contrasts respectively. No Blue prefix passes. The two Green cuts are nested and cannot be counted as independent observations. This is worth recording because [477](../../research/477-unwise-linear-cuts.md) left no passing common cut with an independent shape contrast. The gain comes from changing the sample selection and discarding both amplitude directions without bounds. Cosmological discrimination remains open.

## Independent reconstruction

I used raw marginal covariance rows and columns 60 through 59+n (zero based) from each sample's 118×118 file. The other sample is discarded, so its cross-covariance does not enter. I reconstructed each matrix by band label and component and read the bias ranges and Gaussian slope parameters directly from the YAML files. The rectangle in (b,5s−2) is [0.5,3.9] × [−0.1709,0.7209] for Blue and [0.7,4.2] × [0.62506,1.90494] for Green. The slope cut is ±1.96 standard deviations. The target uses these bounds. The linear fit is unrestricted.

With linear columns X, I whitened by the covariance eigensystem and subtracted the least-squares fit to each whitened target. Independently I formed Q by stacking −(X₁:₂ᵀ)⁻¹ X₃:ₙᵀ above the identity, with subscripts denoting row ranges starting at one. Then QᵀX=0 and the squared norm for v is (Qᵀv)ᵀ(QᵀCQ)⁻¹(Qᵀv). This eliminates any need to copy the driver's Cholesky, SVD or QR basis. All ten designs had rank two. Maximum linear leakage was below 7.3×10⁻¹⁴, the two computations agreed within 6.8×10⁻¹⁴ over all tested vectors, and every stored nonlinear maximum, box maximum and sum agreed within 1.9×10⁻¹⁴.

| Sample | n | Dimension | Takahashi | HMcode-2020 | 10% box | Larger template norm + box |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Blue | 3 | 1 | 0.441008 | 0.469789 | 0.258036 | 0.727824 |
| Blue | 4 | 2 | 1.106064 | 1.144696 | 0.288397 | 1.433093 |
| Blue | 5 | 3 | 1.835792 | 1.869385 | 0.380025 | 2.249410 |
| Blue | 6 | 4 | 2.686750 | 2.705911 | 0.529084 | 3.234995 |
| Blue | 7 | 5 | 3.788163 | 3.778172 | 0.731481 | 4.519643 |
| Green | 3 | 1 | 0.033429 | 0.007676 | 0.126641 | **0.160071** |
| Green | 4 | 2 | 0.177251 | 0.157022 | 0.135026 | **0.312276** |
| Green | 5 | 3 | 0.509307 | 0.492025 | 0.167634 | 0.676941 |
| Green | 6 | 4 | 0.812403 | 0.775623 | 0.212156 | 1.024559 |
| Green | 7 | 5 | 1.107557 | 1.056469 | 0.251397 | 1.358954 |

Each projected norm is convex in its input, so the four nuisance vertices and all 2ⁿ sign choices of the absolute-integral box suffice for the respective maxima. The triangle inequality covers their additive combination without statistical independence. The 10% box is referenced to the archived linear powers. The nonlinear templates already contain off-grid contributions. Only an additional error contained in that box is covered, and the two prescriptions supply no bound on the unknown physical error.

**Objection to interpreting a miss as a physical failure.** Blue n=3 misses only after adding the box. With one contrast, a box corner can align with the largest projected template shift exactly. Real power errors couple bands. As a retrospective check I replaced the independent band signs by a constant ±10% fractional shift for each of the two off-grid powers using the signed integrals at the same nuisance vertex. Maximizing the combined shift over all four sign pairs, both templates and four vertices gives only 0.47237845 (HMcode, b=3.9, s=0.54418, both fractional shifts positive). This subset cannot certify the full class or overturn the registered miss. For Blue n≥4 and Green n≥5 at least one template alone exceeds 0.5.

## Covariance convention and scope

The [ACT implementation](https://github.com/ACTCollaboration/unWISExLens_lklh/blob/6302c30d9e70f8e4ff2d4a84a9977b4471705179/unWISExLens_lklh/unWISExLensLklh.py#L236-L256) uses 400 simulations for ACT and counts selected bandpowers before fitting. The driver correctly cancels the 14-band inflation and applies 399/(398−n) to the marginal covariance. This reproduces the registered metric for profiling the n-band vector. [Hartlap, Simon and Schneider](https://arxiv.org/abs/astro-ph/0608064v2) derive an inverse-covariance correction under independent Gaussian sampling. For a separately estimated precision of fixed contrasts Qᵀv under those assumptions, the dimension is n−2 and the covariance factor would be 399/(400−n). Every norm would increase by √[(400−n)/(398−n)]. The two Green sums become 0.160475 and 0.313068. No decision changes. Neither convention turns 0.5 into a significance threshold.

## Prior art and judgments

[Alsing and Wandelt](https://arxiv.org/abs/1903.01473) discuss projecting nuisance sensitivity out of compressed statistics. Here linearity makes cancellation exact for these two fixed columns. [Farren et al.](https://arxiv.org/abs/2309.05659v2) provide the ACT–unWISE analysis with additional nuisance responses. The incremental result is the passing Green selection under this particular combined budget. Calling it calibration-independent without specifying the two removed columns would overstate it.

- **Empirical viability is open.** This retrospective test compares synthetic approximations at fixed flat ΛCDM. It does not test either cosmology against measured cross spectra.
- **Predictive superiority is open.** Any change confined to the reference column span vanishes, including pure rescaling. A positive remaining dimension guarantees no minimum response to κ=2. The [reciprocal test](../../predictions/unwise-shape-leverage.md) addresses this with matched inputs. A usable sky test would also need validated errors for each fit, redshift and bias responses and a common fixed observable.
- **Explanatory superiority is unsupported here.** Both descriptions can use the same windows, covariance, selection, nuisance elimination and error allowance. No law, scale, state or calibration is derived by the projection.
