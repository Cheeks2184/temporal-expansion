# Planck PR3 retrospective reference likelihood

Independent calibration cell, GPT-6.2 Astra at high effort, 8 December 2026. Examined registration revision `709b644ffc40685aa9793912f382a4653c757781`. D3-A asks whether a lapse–volume fluid explains acceleration with separately gravitating matter. The predeclared instrument check would fail if any native Planck component differed from its published flat ΛCDM reference by 0.15 or more. The largest observed discrepancy was 0.093. This clears the calibration step only. [Registered decision](../../predictions/primary-planck.md)

| Native block | Source target | Measured −2 ln L | Measured minus target |
| --- | ---: | ---: | ---: |
| Plik_lite v22 high-ℓ TTTEEE | 584.64 | 584.643122 | +0.003122 |
| Commander low-ℓ TT | 23.25 | 23.157041 | −0.092959 |
| SimAll low-ℓ EE | 396.05 | 396.030832 | −0.019168 |

**Calculation.** I installed Cobaya 3.6.2 and CAMB 1.6.6, independently hashed the three native `v1` ZIPs against the recorded release digests, and used the unmodified Python likelihood classes. The following reproduces the three-block call with `packages_path` pointing to the installed native data. Each ZIP is extracted directly under its component-specific `packages_path/data/` directory (`planck_2018_pliklite_native`, `planck_2018_lowT_native`, `planck_2018_lowE_native`), with Cobaya's `version.dat` set to `v1`. The run used one OpenMP and one BLAS thread. [Archive identifiers, exact checksums and likelihood provenance](cmb-frontier.md) · [Cobaya v3.6.2 test driver](https://github.com/CobayaSampler/cobaya/blob/v3.6.2/tests/common_cosmo.py)

```python
from cobaya.cosmo_input import cmb_precision, create_input, planck_base_model
from cobaya.model import get_model

blocks = ["planck_2018_highl_plik.TTTEEE_lite_native",
          "planck_2018_lowl.TT", "planck_2018_lowl.EE"]
info = create_input(planck_names=True, theory="camb", **planck_base_model)
info["theory"]["camb"]["extra_args"].update(
    **cmb_precision["camb"], halofit_version="mead2016",
    bbn_predictor="PArthENoPE_880.2_standard.dat")
info.update(likelihood=dict.fromkeys(blocks), packages_path=packages_path)
model = get_model(info)
point = dict(omegabh2=0.022383, omegach2=0.12011, theta_MC_100=1.040909,
             logA=3.0448, ns=0.96605, tau=0.0543, A_planck=1.00044)
loglikes, _ = model.loglikes(point)
print(dict(zip(model.likelihood, -2 * loglikes)))
```

**Parameter and calibration conventions.** CAMB solves for the Hubble constant from `cosmomc_theta=0.01040909`, giving 67.30812009 km s⁻¹ Mpc⁻¹. Substituting the rounded CLASS reference value of 67.32 changes the calculation. The primordial amplitude is `exp(3.0448) × 10⁻¹⁰`. CAMB used a 2.7255 K photon temperature, the historical PArthENoPE BBN table giving helium mass fraction 0.245400536, and a single massive neutrino species with summed mass 0.06 eV. The CAMB effective relativistic counts are 2.029333333 massless plus 1.014666667 for the massive species (total 3.044). Lensed scalar spectra used `lens_potential_accuracy=1`, internal `max_l=2658`, and `NonLinear_lens` with Mead 2016. All blocks take lensed Dℓ in μK² and divide the predicted powers by `A_planck²`. The separate Gaussian calibration penalty relative to unit calibration is 0.030976 at this point and is excluded from the table.

**Spectra for cross-implementation comparison.** The theory requested multipoles through 2508. CAMB used `AccuracyBoost=lSampleBoost=lAccuracyBoost=1`, `max_eta_k=18000`, adiabatic scalar initial conditions, RECFAST recombination, tanh reionization and `Alens=1`. Export `model.provider.get_Cl(ell_factor=True)` immediately after scoring. The `tt`, `te`, and `ee` arrays have indices ℓ=0…2550 and hold uncalibrated lensed Dℓ = ℓ(ℓ+1)Cℓ/(2π) in FIRAS μK². At ℓ=2 these are 1015.96060673, 2.62116614 and 0.03087698, respectively. For a likelihood-only difference, supply those identical arrays and `A_planck=1.00044` to each implementation and subtract per-block −2 ln L. This comparison isolates binning, covariance, table lookup, zero points and calibration from the spectral predictions. For a solver-to-solver comparison, report absolute differences in Dℓ or normalize TE differences by √(Dℓ^TT Dℓ^EE) of the reference, which stays finite across TE zero crossings. The supplied recipe was rerun from the displayed code and reproduced all three likelihoods.

**Synthetic convention check.** I multiplied each input TT, TE and EE spectrum by `1 + 0.02 sin(ℓ/77)` to make a distinct test vector. Scaling this vector by `1.005²` and setting `A_planck=1.005` recovered all three unit-calibration scores to within 2.3 × 10⁻¹³. Varying calibration alone moved the three scores by +28.6543, −0.7349 and −0.01958. The test checks the direction and power of the shared temperature calibration. It does not exercise synthetic parameter recovery or foreground-model transfer.

**Objection and disposition.** The upstream high-ℓ reference comes from the lite-only test. The low-ℓ references come from the full TTTEEE and lensing test at the same published polarization point. The present joint three-block run clears the project's absolute tolerance and falls within the source's respective 0.01 and 0.11 tolerances. The residual in Commander is retained. Its precise origin remains undetermined. These numbers are convention-dependent likelihood scores at one fixed point. They provide no p-value, preferred cosmology or bound on candidate-specific numerical errors. Independent evaluation of the same spectra, matching-surface validation and converged joint candidate and control fits address separate parts of the registration. [Upstream targets, inputs and tolerances](https://github.com/CobayaSampler/cobaya/blob/v3.6.2/tests/test_cosmo_planck_2018.py)

**Prior art and relevance.** Planck published the hybrid angular likelihood and its assumptions. Cobaya published the regression point, native component implementations and expected scores. Reproduction is supporting numerical evidence for the instrument, with no new physical result and no change to D3-A's open classification. [Planck 2018 likelihood paper](https://arxiv.org/abs/1907.12875) · [Native data release](https://github.com/CobayaSampler/planck_native_data/releases/tag/v1)
