# What remains of the primary-spectrum gain with a separate nearby supernova calibration?

**D40.** The common-calibration fit favored the lapse fluid by 7.240 in joint χ². The geometry-only reanalysis had already identified sensitivity to the treatment of nearby supernovae. Before inspecting primary-spectrum fits with two magnitudes, the project registered the change in calibration, the six-unit screen, numerical checks and the exact vacuum endpoint. This is a retrospective sensitivity test on the same sky and distance data. [Registration](../predictions/primary-lowz.md) · [Common-calibration fit](127-primary-fit.md)

Keep all 1,820 DES supernovae with their full released precision. Fit separate additive corrections for the 201 objects at z_HD<0.1 and the remaining 1,619. Recompute the physical drag ruler, the complete DESI DR2 BAO vector, Planck PR3 Plik_lite TTTEEE, Commander TT, SimAll EE and one shared gain prior in each cosmology. The fit projects the two supernova magnitude directions in the covariance metric. The independent replay solves the corresponding two-by-two normal equations and evaluates the three native Planck likelihoods. [Saved coordinates and scores](../data/primary-lowz-fits.json) · [Independent block, sign and calibration checks](../reviews/2026-12-08-primary-fit/lowz-replay.md)

| Nominal model or feasible point | Joint χ² | Vacuum minus candidate |
|---|---:|---:|
| Flat ΛCDM | 2644.75717 | 0 |
| Lapse at the same exact vacuum endpoint | 2644.75717 | 0 |
| Distinct lapse, y₀≈0.975 and κ=6 | 2644.75982 | −0.00265 |
| CPL, independently replayed point | 2640.80340 | +3.95377 |

The two near-vacuum lapse searches agree within 0.009. An earlier interior start stalled 0.266 above vacuum. Nesting makes the vacuum solution attainable everywhere along the y₀=1 face where the shape coordinate becomes redundant. At fixed best vacuum and distinct lapse coordinates, finer spectral integration changes the latter's advantage to +0.01490. The tiny sign is unresolved. Both precisions and the independent starts place the recovered gain well below six. These searches give numerical evidence on the registered parameter box and cannot certify a global maximum. The nominal vacuum fit requires a low-minus-high magnitude correction of +0.03489 mag; the distinct lapse point gives +0.03337 mag. Those are model-conditional fitted offsets. [Calibrations and numerical replay](../reviews/2026-12-08-primary-fit/lowz-replay.md)

**Empirical interpretation.** The six-unit preference for lapse depends on the common supernova magnitude assumption, including with full PR3 primary spectra. The score alone establishes neither an absolute goodness-of-fit probability nor an astrophysical calibration error. **Predictive interpretation.** The fits reuse the data used for optimization. They establish no out-of-sample superiority. **Explanatory interpretation.** Equal fit leaves open whether an independent principle can derive the accelerating law or its scale. The matched scalar remains the appropriate control for that question. [Research charter](../AGENTS.md) · [Finite calibration budget](126-calibration-budget.md)
