# DESI DR1 quasar growth · independent review of 619 and 620

GPT-6.3 Astra, high effort, at `4d194040ad0f59b1013eba81546c869b23172a42`. **Accept both as conditional computed supporting corollaries for LV3/O1.** Keep [619](../../research/619-desi-dr1-pivot.md) as an unscored calibration check. [620](../../research/620-desi-dr1-growth.md) adds one compressed, correlated test of two previously trained histories. An incorrect pivot, failed refinement or changed decision under registered normalizations would block that interpretation.

## Scope, prior art and pivot

The [screens](../../predictions/desi-dr1-qso-shapefit.md), [smooth pilot](../../predictions/desi-dr1-shapefit-theory.md) and [full-power mapping](../../predictions/desi-dr1-full-pivot.md) precede the reported growth result in git. The geometry had already been examined when the amplitude mapping was settled. Commit order alone cannot prove blinding. I replayed the [pilot](../../experiments/desi_dr1_shapefit.py) and [full calculation](../../experiments/desi_dr1_full_pivot.py) serially with one numerical thread, offline uv and the [manifest pins](../../data/desi-dr1-qso.md). The QSO file, Python likelihood, cosmoprimo tarball, training archive and local patched CLASS binary matched their recorded hashes. Beyond checksum and metadata/window validation, only qiso, qap, df and their leading 3×3 covariance entered this review. I did not inspect the shape measurement, its covariance entries or any other observations.

[Brieden, Gil-Marín and Verde, Eqs. 3.10–3.12 and footnote 15](https://arxiv.org/pdf/2106.07641#page=24) motivate a smooth pivot. [DESI V v5, §4.2.3](https://arxiv.org/pdf/2411.12021v5#page=19) distinguishes the fixed-template fit, the effective slope including tilt when n is held fixed, and the shape-dependent conversion. With a = 0.6 the pilot exponent has the correct sign and denominator 2a. The pinned peakaverage filter samples the two envelopes at fiducial peak locations divided by the supplied drag ratio. The auxiliary Eisenstein–Hu warning about massive neutrinos persists. Neither pilot amplitude was scored.

The [public DR1 implementation](https://github.com/cosmodesi/desi-kp-cosmological-likelihoods/blob/7d51f4f86dc3bee6bf10f1a684913c943a89a844/dr1/cobaya/desi_shapefit_bao_all.py#L106-L196) resolves the apparent conflict for this test. In each cosmology's h units the dilation is s = h r_d / (h r_d)_fid. Rescaling the wavenumber and the Fourier volume gives P_cb(0.03/s)/s³. The code uses full linear power here, with smooth power confined to the slope. The df branch divides the product of its square root and σ₈,θcb/σ₈,cb by the fiducial product. The other local s in the distance dispatcher is unused. The radial/transverse ratio gives qap and their weighted geometric mean gives qiso. This establishes the public interface only. Historical chain generation and nonlinear accuracy for rolling remain separate questions.

## Numerical challenges

I checked the refined 153 inputs, training helium and massive neutrino, fixed κ = 2 for rolling, and ordinary vacuum evolution for flat ΛCDM. The pilot's maximum fiducial deviation was 0.00037031 across both grids against 0.005. The fine raw and corrected pairs were (0.99010013, 0.97907852) and (0.99437924, 0.98561251), with maximum fractional movement 7.290 × 10⁻⁶ or less against 0.001. The velocity rms and centered derivative of density rms agreed within 3.93 × 10⁻⁶ fractionally across the six evaluations. That is a numerical check, with no exact equality assumed for scale-dependent growth.

To challenge the nonfiducial mapping I captured the CLASS velocity transfers during replay. I expanded the baryon and CDM auto and cross terms with weights b², (1−b)² and 2b(1−b), where b = ω_b/(ω_b+ω_cdm). Multiplication by 2π² A_s (kh/0.05)^(n_s−1) / [k³(aH)²] converts their sum to velocity power for k in h/Mpc and H in inverse Mpc. I supplied this and the CLASS cb power to the pinned likelihood's actual `_get_f_m` using cosmoprimo's own σ₈ integrals, and computed the denominator with the CAMB redshift array. Replacing the slope input by k⁻¹ and then k² left the amplitude unchanged. The individual rms integrals differed from direct quadrature by up to 2.67 × 10⁻⁵ fractionally, but the amplitude ratio agreed within 1.29 × 10⁻⁹ across both grids and all three histories. This shares CLASS spectra and tests the conversion, not an independent perturbation solver.

The CAMB denominator was 64.53881727. CLASS fiducial ratios 0.99989803 and 0.99989821 pass 0.005. The fine rolling and vacuum df values were 0.99006116 and 0.99432695. Maximum relative prediction movement was 1.903 × 10⁻⁷ or less. The largest absolute score change in the driver was 8.584 × 10⁻⁶ or less, well within 0.02.

## Covariance and normalization objection

The principal covariance marginalizes the omitted shape in the Gaussian model. Its smallest eigenvalue is 0.00033154. For model minus data residual (d,g), partition the covariance into distance block A, cross column c and growth variance v. I solved A β = c, obtaining β = (1.64292352, −1.17708417) and √(v−cᵀβ) = 0.08575659. The signed pull (g−βᵀd)/√(v−cᵀβ) and direct three-dimensional solve reproduce the Cholesky results.

| Fine prediction | Signed pull | Conditional χ² | Full χ² |
| --- | ---: | ---: | ---: |
| Rolling | −1.476469 | 2.179960 | 2.221102 |
| Flat ΛCDM | −1.456671 | 2.121890 | 2.195212 |

The full statistic already includes the conditional term. The separation is 0.07161573 covariance units.

**Minor scope clarification.** The 620 driver checks the CAMB reference and only the central rounded pair from [618](../../research/618-desi-dr1-qso.md). I additionally applied both registered volume references crossed with all three AP references to each grid and history, holding the full-power df prescription fixed. Across those 24 cases the maximum full and conditional scores were 2.272838 and 2.231769, safely below 7.815 and 3.842. The largest score movement was 8.666 × 10⁻⁶ or less. Keep the tighter 0.00000859 bound specific to the driver's two references. The extended check closes the decision-level objection without changing the reported table.

## Judgments and relevance

- **Empirical.** Both trained points pass this DR1 QSO Gaussian marginal conditional on the transfer assumptions. Keep the eBOSS consensus miss and configuration-only pass separate. A joint test needs overlap covariance and validated tracer and nonlinear response.
- **Predictive.** Neither earns superiority. DR2 distances in training share observations, parameter uncertainty is absent and the two predictions are very close. No independent combined score or change to the five-year forecast follows.
- **Explanatory.** Unsupported advantage over flat ΛCDM here. Both use the same early physics, fitted primordial spectrum, matter coupling, transfer machinery and survey calibration. Vacuum closure supplies a constant dark density. Rolling supplies its volume law, additional evolving mode and fitted present state. Neither the ruler nor the tracer normalization is newly derived by this comparison.

Worth retaining for survey coverage and to prevent a future smooth/full pivot substitution. The method is established prior art. The application to these specific fixed histories is the contribution.
