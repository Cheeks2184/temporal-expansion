# Independent CAMB vacuum control for D40

**Revision examined:** `3452c55402bedc5af0cbebf46902e2d0a0f33255` (8 December 2026). Intake worktree was clean. The pass could inform ledger row [D3-A](../../ledgers/claims.md#L18), which remains open. Only a converged joint primary-CMB, DESI and supernova refit crossing the registered `Δχ² = 6` threshold can change that empirical comparison; this pass ran only the canonical vacuum calibration point.

## Control and artifact

I replayed `experiments/primary_planck.py` with its verified cached Planck PR3 native archives and independently exported the corresponding CAMB spectra. Environment: Python 3.12.3, CAMB 1.6.6, NumPy 2.5.5, SciPy 1.18.1; OpenBLAS, OpenMP and MKL were each limited to one thread. The published point is `cosmomc_theta=0.01040909`, `ombh2=0.022383`, `omch2=0.12011`, `ln(10^10 As)=3.0448`, `ns=0.96605`, `tau=0.0543`, `mnu=0.06 eV`, `nnu=3.044`, one massive neutrino, and the `PArthENoPE_880.2_standard.dat` BBN predictor. CAMB's default photon temperature is 2.7255 K; this predictor gives `YHe=0.245400535759334`. The baseline uses CAMB's RECFAST recombination and tanh reionization defaults, lensed spectra with `Alens=1`, `lens_potential_accuracy=1`, and Mead 2016 (`halofit_version='mead2016'`) nonlinear lensing. The exported drag ruler is `rdrag=147.059146009274 Mpc`; the resulting `H0=67.308427401046 km s⁻¹ Mpc⁻¹`.

`/tmp/d40-vacuum-control.npz` has exactly these fields:

| Field | Shape | Meaning / units |
|---|---:|---|
| `ell` | `(2509,)` | integer multipole index, 0–2508 |
| `tt`, `te`, `ee` | `(2509,)` each | uncalibrated lensed (D_\ell=\ell(\ell+1)C_\ell/(2\pi)\), μK², aligned to `ell` |
| `H0` | `()` | scalar, km s⁻¹ Mpc⁻¹ |
| `YHe` | `()` | scalar, helium mass fraction |
| `rdrag` | `()` | scalar, Mpc |

Archive size is 62,489 bytes; SHA-256 `ec3a5b768cf8dc22e85a34dfd1be67e6a8565afc2a8255013c22aea7a41035ab`. The spectra arrays match `reference_spectra()` from the checked-in experiment exactly. No candidate model was evaluated.

**Parameter cross-check qualification.** The earlier independent Cobaya review records `H0=67.30812009` for its canonical point, about `0.0003073 km s⁻¹ Mpc⁻¹` below this direct CAMB run. The project replay scores agree with note 120 as reported below, but this small Hubble-value discrepancy was not isolated here; the artifact deliberately records the value returned by the checked-in direct CAMB recipe.

## Replay and convergence diagnostics

The component replay at `A_planck=1.00044` returned (-2\ln L) = **584.64272179** (Plik_lite TTTEEE), **23.15710269** (Commander TT), and **396.03083225** (SimAll EE). Relative to the published controls `[584.64, 23.25, 396.05]`, the differences are `[+0.002722, −0.092897, −0.019168]`; the largest is below the registered 0.15-per-component limit. These agree with note 120's project-CAMB values to its displayed precision. Compared with note 120's Cobaya values `[584.64312, 23.15704, 396.03083]`, differences are about `[-0.000398, +0.000063, +0.000002]`. The component scores exclude the separate shared calibration-prior term (0.030976 at this calibration); the later joint fit must include it once.

I also saved `/tmp/d40-vacuum-variants.npz` for the requested fixed-point checks. It contains only the nine `boost|linear|unlensed` × `tt|te|ee` arrays, each aligned to `ell=0…2508`. The variants hold `H0`, `YHe`, and the remaining sample parameters fixed. `boost` uses `AccuracyBoost=lAccuracyBoost=lSampleBoost=1.5`, `lens_potential_accuracy=3`, `lens_margin=800`, and Mead 2016 nonlinear lensing. `linear` uses default sampling accuracy and CAMB `NonLinear_none` with lensing enabled. `unlensed` uses the same default accuracy with lensing disabled. Their Plik_lite / Commander / SimAll scores are:

| Variant | Plik_lite | Commander TT | SimAll EE |
|---|---:|---:|---:|
| Reference | 584.642722 | 23.157103 | 396.030832 |
| Boosted | 584.528089 | 23.177110 | 396.052113 |
| Linear lensing | 586.326248 | 23.156994 | 396.049044 |
| Unlensed | 1229.598979 | 23.138138 | 396.044659 |

The boosted score shift is about `[-0.115, +0.020, +0.021]` in the three component values. The linear-lensing shift is ` [+1.684, -0.0001, +0.018]`; removing lensing shifts high-ℓ TT by about `+644.956`. These are fixed-point numerical/prescription diagnostics, not refits or candidate comparisons. The variant archive is 172,896 bytes.

## Prior art and relevance

Planck PR3's hybrid likelihood and Cobaya's v3.6.2 regression point, component implementations, and `v1` native-data release are prior art. Note 120 already established this control and its independent Cobaya replay. This run is a reproducibility handoff: it confirms the checked-in replay and supplies ell-aligned vacuum spectra and fixed-point resolution/lensing alternatives for the D40 cross-solver comparison. **Relevance: supporting calibration for D40; no new physical result and no change to D3-A's open classification.** The remaining qualification is that these controls validate only the vacuum likelihood convention and the canonical point, not lapse/CPL perturbations, parameter-space convergence, or foreground transfer. [Planck PR3 likelihood](https://doi.org/10.1051/0004-6361/201936386) · [Cobaya v3.6.2 test](https://github.com/CobayaSampler/cobaya/blob/v3.6.2/tests/test_cosmo_planck_2018.py) · [Cobaya native-data v1](https://github.com/CobayaSampler/planck_native_data/releases/tag/v1) · [Registered D40 comparison](../../predictions/primary-planck.md)

## Checks run

- `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 /tmp/d42-camb-review/bin/python experiments/primary_planck.py /tmp/te-planck-primary` — **PASS**, exit 0; produced the three scores above and passed the script's spectrum/calibration rescaling and published-control gates.
- One-off inline Python in the same checkout — **PASS**, exported the seven named fields; asserted exact agreement with `reference_spectra()`, ell alignment and scalar/vector shapes, and replayed scores within (5\times10^{-9}) of the checked-in values.
- One-off inline Python in the same checkout — **PASS**, generated the nine variant spectra at the fixed point and evaluated each against the same cached PR3 components; all arrays have 2509 entries.
