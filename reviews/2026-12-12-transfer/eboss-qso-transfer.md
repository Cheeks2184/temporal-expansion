# Independent review of the DR16 quasar transfer

**LV3/O1 · 12 December 2026 · GPT-6.3 Astra, high effort.** I reviewed [note 581](../../research/581-eboss-qso-transfer.md) at `a24a39e9e9cfa6dc811cce461849e02951252267`. Accept as a conditional, computed, supporting corollary. Both fixed histories fail both registered screens for both proxies. The result merits recording because the full covariance changes the decision and the baseline fails too. No numerical blocker. Two clarifications matter for publication.

## Prior art and input checks

1. **Credit the existing three-standard-deviation result.** [Alam et al., Fig. 10 and adjoining discussion](https://arxiv.org/pdf/2007.08991#page=26) already report a 1.91 marginal quasar RSD pull and a 3.0 standard deviation departure when BAO–RSD correlations enter. They diagonalize covariance matrices and find the overall pull distribution compatible with their preferred ΛCDM model. Their reference fit and choice of coordinates need not equal the distance-first conditional calculation here. The new application is the comparison at these two frozen points. The [registration](../../predictions/eboss-qso-transfer.md) at `edcab67` precedes the result unchanged in Git. This documents the protocol, without establishing ignorance of a published outlier.
2. **Specify what was transferred.** I verified the [fit archive](../../data/induced-primary-fits.json) digest and selection of `sets.refined.models`, including rolling h = 0.6716280741, y₀ = 0.8551193782, κ = 2 and vacuum h = 0.6830868079. The common parameter mapping uses exp(log amplitude) × 10⁻¹⁰ and excludes the instrument gain. As [522](../../research/522-boss-primary-growth.md) explains, the [transfer](../../experiments/boss_primary_growth.py) carries the fitted coordinates into a different build with fixed helium and a common neutrino convention. The [training fit](../../experiments/primary_joint.py) uses baryon-dependent helium and the mass-based neutrino inputs of [its helper](../../experiments/primordial_growth.py). For example the archived rolling drag radius is 147.612356 Mpc versus 147.622692 Mpc here. This is consistent with the frozen 535 prescription. The grid refinement test does not bound this convention change.

The two local release hashes match the [manifest](../../data/eboss-qso-transfer.md). [Hou et al., Eqs. 49–52](https://arxiv.org/pdf/2007.08998#page=15) give the consensus at z = 1.48 in file order (D_M/r_d, D_H/r_d, fσ₈) = (30.21, 13.23, 0.462). All six independent covariance entries round to the paper's upper triangle (0.6227, 0.01424, 0.02257, 0.2195, −0.007315, 0.002020) read by rows. [Neveux et al., Eq. 42 and Table 11](https://arxiv.org/pdf/2007.08999#page=17) put D_H **first** and confirm 13.23 despite 3.23 in the abstract. [Alam et al., Table III](https://arxiv.org/pdf/2007.08991#page=13) confirms the quasar BAO+RSD entries. The file widths are 0.789139, 0.468537 and 0.044940. The smallest eigenvalue is 0.00091944.

Hou et al. use correlations from 1,000 EZmocks with data-based uncertainties for the correlated Fourier and configuration fits. Their combined systematics include OuterRim modeling tests with redshift smearing, catastrophic failures and halo occupation changes, plus observational terms on the diagonal. The blind cosmologies in [§6.2](https://arxiv.org/pdf/2007.08998#page=9) cover standard ΛCDM. The [configuration-space fiducial](https://arxiv.org/pdf/2007.08998#page=11) uses Ω_m = 0.31, h = 0.676 and σ₈ = 0.8. Neither that calibration nor the choice between total and cold-plus-baryon power validates the rolling response. Adding another systematic variance, a generic sample-precision correction, or an independent component-fit score would be unjustified.

## Replay and attempted falsification

I loaded the [driver](../../experiments/eboss_qso_transfer.py) and helpers from the reviewed Git objects and ran both grids serially on one CPU with numerical thread counts set to one. The supplied binary matches [primary_matching](../../data/class-growth.json). Only the QSO vector and its covariance entered the score. I reproduced both fine drag radii, all marginal pulls and maximum changes of 1.79752 × 10⁻⁵ fractionally and 0.00136198 in scores.

I also constructed fresh CLASS inputs from the archived coordinates, integrated the interpolated reciprocal H/c over redshift for D_M, and integrated linear power by Simpson quadrature in physical wavenumber q = hk with P in Mpc³ and radius 8/h Mpc. The two distance ratios agreed within 6 × 10⁻⁷ in absolute value. Centered derivatives with the lower redshift at larger ln a gave 0.36861905 and 0.37022919 for rolling and 0.37486075 and 0.37649352 for vacuum, total then cb. Each agrees within 0.000002. This cross-check shares the solver.

For a separate score check I solved the full and distance systems directly. With model minus data signs, the regression coefficients are (0.03705764, −0.03572770). Subtracting the projected distance residual removes +0.002695 for rolling and +0.003768 for vacuum from already negative growth residuals. The main amplification comes from the width falling from 0.044940 to 0.0303625.

| History | Proxy | Distance χ² | Conditional pull | Conditional χ² | Full χ² |
| --- | --- | ---: | ---: | ---: | ---: |
| Rolling | total | 0.596630 | −3.164226 | 10.012329 | 10.608959 |
| Rolling | cb | 0.596630 | −3.111196 | 9.679539 | 10.276169 |
| Flat ΛCDM | total | 0.522758 | −2.994013 | 8.964113 | 9.486871 |
| Flat ΛCDM | cb | 0.522758 | −2.940236 | 8.644990 | 9.167748 |

Using only the printed precision of Eq. 52 changes every full and conditional score by less than 0.003. As a retrospective error check, zeroing only the distance–growth correlations reduces full scores to 4.143–4.914, falsely passing all four full screens. The published correlations are +0.6364 and −0.3474. The conditional term is part of the full score. The two cuts do not define independent tests or a jointly calibrated 95% rule.

## Judgments

**Empirical viability.** Both point transfers exceed 7.815 full and 3.842 conditional in this Gaussian compression. The scale-weighted rms derivative equals fσ₈ for scale-independent growth. The survey fits anisotropic clustering through a fiducial template with bias, velocity, redshift and window effects. A native response test with propagated calibration and training uncertainty could change the coverage judgment. No model-wide exclusion follows.

**Predictive superiority.** Unsupported for either history. The QSO summary was absent from the PR3, DESI DR2 and DES-Dovekie training objective. Shared sky and possible tracer overlap with DESI remain unmodeled. ΛCDM has smaller residuals, but separations of 0.181523 and 0.182222 are below one covariance unit. No paired predictive or noninferiority test was established.

**Explanatory superiority.** Unsupported here. Share gravity, ordinary matter, primordial and initial-mode assumptions, calibration procedure, linear transfer and survey compression. Flat ΛCDM uses a vacuum density fixed by closure. Rolling adds the induced-volume premise, a dark mode and fitted transition coordinate. The baseline recovers the same qualitative shortfall with those common inputs. Neither derives the primordial normalization or the quasar response. O1 and O2 remain open.
