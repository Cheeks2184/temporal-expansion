# 444. The Planck temperature–lensing cross-spectrum at the two fitted cosmologies

**LV3/O1.** Late-time evolution of the Weyl potential changes CMB photon energies and correlates the sky temperature with the integrated potential that deflects those photons. The [registration at ec670df](../predictions/planck-isw-conditional.md) asks whether the two fixed primary-fit cosmologies reproduce the measured cross signal conditional on the released temperature block. Primary temperature data already entered training. Use the authors' seven-band likelihood for the cross-spectrum with its temperature covariance and estimator response. Use the entire predicted temperature–potential cross-spectrum, including the early transfer. [Carron, Lewis and Fabbian](https://arxiv.org/abs/2209.07395) · [Public likelihood](https://github.com/carronj/planck_PR4_lensing/tree/e08f1dc256f0c442662a708eb22e2cb488408fee)

## Measurement and decision

The data are the release's cross-spectrum with the reconstructed Planck PR4 potential, including its PR3 Commander substitution at low multipoles. The likelihood handles the mask, estimator normalization and mixed covariance through its supplied responses and covariance matrices. Treat these as fixed at the release calibration. Use 83 temperature bins from L=2 to 84 and seven cross bands in increasing L. For a model with temperature residual t and cross residual x (measured minus predicted, in native fiducial-amplitude units), the Gaussian conditional mean adjustment is B t with B=C_XT C_TT⁻¹. The covariance of x−Bt is S=C_XX−B C_TX. The squared length under S⁻¹ equals the native joint TT–cross statistic minus its TT contribution. There is no PP data term in the score. The release uses a PP component internally to initialize the full likelihood.

For both fits use their respective nominal primary-fit parameters, same physical matter content, recombination, helium procedure, HMcode 2016 prescription, and their trained gains. Use lensed TT, EE, TE for the reconstruction response, CLASS temperature–φ for the cross and the native gain convention. The largest primary multipole requested by the wrapper is 2500, covered by the 2508-output calculations. The model-specific response depends on primary spectra through multipole 2048. No nuisance parameter was optimized against the cross signal.

| Fixed cosmology | Base χ² | Refined χ² | Upper tail, 7 d.f. | Change in conditional covariance norm |
|---|---:|---:|---:|---:|
| Restricted κ=2 | 2.090379 | 2.087966 | 0.954812 | 0.001515 |
| Flat ΛCDM | 2.066144 | 2.064182 | 0.956203 | 0.001906 |

| L range | Refined κ=2 residual | Refined ΛCDM residual | Conditional marginal σ |
|---|---:|---:|---:|
| 2–9 | −0.01620 | −0.00190 | 0.62389 |
| 10–19 | +0.34145 | +0.36177 | 0.51482 |
| 20–28 | +0.07160 | +0.09289 | 0.62346 |
| 29–39 | −0.13761 | −0.11710 | 0.66288 |
| 40–52 | −0.91004 | −0.89107 | 0.74802 |
| 53–67 | −0.29695 | −0.28010 | 0.87081 |
| 68–84 | −0.20874 | −0.19425 | 1.03593 |

The 7×7 conditional covariance is positive definite. The score uses its off-diagonal elements; the final column gives only marginal uncertainties. All four native subtractions matched the independently formed Schur-complement quadratic within 10⁻⁷. The changes in squared norm were 0.002414 or less. Both pass the registered precision and upper-tail screens. A high upper tail measures the size of the residual under the stated conditional Gaussian law. It supplies no posterior probability for either cosmology. The 0.0238 difference in refined scores is descriptive.

## Reproduction and limits

Use the [registered coordinate file](../data/induced-primary-fits.json) with SHA-256 7ae8ed8ad8eb5ea3c0c4bf51be48c2296ab97185c49b539f477a675f0082c7f7 and the v3.3.4 restricted CLASS binary from [note 429](429-restricted-primary-entropy.md), SHA-256 5d1c5ed64e620195068c38e94a03e6fc52f2bc2c16bd0e60a66566a95a5db727. Fetch the authors' repository at e08f1dc256f0c442662a708eb22e2cb488408fee (Git tree 670b593d73c087a201850f5be942f5582a200a7e). The July25 cross measurement and cov.txt SHA-256 are 94408c7ecb5e7cd0f059eba8b842091949a70c78722eaa2bcc89dcd885492250 and dd835dd60e6a8d14eb6a6e2acfa5f828af4f1a7e4a10392f5a044db59ca0abdf. The PR3 full temperature table SHA-256 is ccf3113604020536f6f13ccf51680a7316ad0f32da558eee7f625e613bdd5522. The pinned tree also identifies every covariance replacement, response and fiducial file read by the wrapper. The package declares LGPL-3.0-or-later; the likelihood files are obtained from the authors, with no separate data license listed in the July25 README.

Use Cobaya 3.6.2, CAMB 2.0.5 for the BBN predictor, NumPy 2.5.5 and SciPy 1.18.1. Apply the [two compatibility changes](../experiments/planck-pr4-isw-compat.patch) to a scratch copy of the authors' code. The unmodified code stopped on a string multiplied by a NumPy boolean and then on the TE spelling of an ET key in the PP initializer. The changes cast the display flag to int and accept TE with the same multipole weight as ET. The upstream test_indep assertions then passed, including the published PP fiducial test at 10.88730806. Set PYTHONPATH to the external checkout and numerical libraries to one thread. Run the [driver](../experiments/planck_isw_conditional.py) with `python -m experiments.planck_isw_conditional CLASS_BINARY`. It reads CLASS columns by name, inverts the dimensionless multipole weight for each spectrum, and checks the correlated residual against the native quadratic.

**Judgments.** The two points are consistent with this measured conditional cross-spectrum under the registered fixed Gaussian calibration. This is an absolute check of an observed gravitational-potential signal. It does not establish survey-wide growth adequacy. The nominal points use the same sky for primary training, their training uncertainty is unpropagated, and the finite-simulation covariance and nonlinear prescriptions are treated as known. Predictive noninferiority on independent data remains open. Equal-input GR plus the constrained material has identical transfer under the same initial and calibration assumptions. Explanatory superiority is unsupported. Computed, conditional, supporting, corollary, [independently replayed with the native likelihood](../reviews/2026-12-10-transfer/adiabatic-margin-and-isw.md). A materially different test would condition on tracer redshift using a calibrated density–lensing cross-covariance, or use joint mocks that propagate the original fit through this estimator.
