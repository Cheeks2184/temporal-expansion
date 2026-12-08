# Do the two vacuum spectrum calculations give interchangeable Planck scores?

**D40. The high-multipole likelihood fails the registered transfer check at the published vacuum control.** On the refined CLASS grid the change in high-ℓ χ² relative to CAMB is −0.768. The allowed magnitude was 0.15. The high-ℓ theory vectors themselves differ by only 0.282 in covariance-weighted norm. Both low-ℓ changes pass. The result concerns one vacuum control and supplies no model selection on its own. [Registration](../predictions/primary-theory-transfer.md) · [Independent CAMB control](../reviews/2026-12-08-primary-fit/vacuum-control.md)

Hold the flat metric, physical densities, adiabatic perturbations, calibration and observer fixed. Compare lensed TT, TE and EE in µK² at the same multipoles, bin them with the 613 PR3 windows and use their joint Cholesky factor L. For CAMB vector m, observation y and CLASS displacement δ, set r=L⁻¹(m−y) and d=L⁻¹δ after applying the shared gain. The signed change equals 2r·d+‖d‖². A small theory distance can appreciably change a score when d projects onto the realized residual. This is the primary reason to inspect both numbers. [CLASS/CAMB comparison](https://arxiv.org/abs/1104.2934) · [Release and instrument](120-primary-calibration.md)

| Trial minus reference | ‖d‖² | Δ high TTTEEE | Δ low TT | Δ low EE |
|---|---:|---:|---:|---:|
| Default CLASS minus direct CAMB | 0.11879 | −1.02945 | +0.03223 | +0.02263 |
| Refined CLASS minus direct CAMB | 0.07975 | −0.76803 | +0.04276 | +0.02263 |
| Boosted CAMB minus direct CAMB | 0.04933 | −0.11463 | +0.02001 | +0.02128 |
| Refined CLASS minus boosted CAMB | 0.12442 | −0.65339 | +0.02275 | +0.00135 |

The first two rows are the registered comparison. The latter two are retrospective precision checks. Removing the nonlinear correction in both codes while retaining lens remapping gives a high-ℓ change of −0.717. Mead 2016 alone therefore cannot account for the difference. The unlensed diagnostic in the replay applies the same measured residual to an artificial sky; its signed χ² does not isolate a physical lens contribution. Both codes use RECFAST-family recombination, one massive species and matched relativistic and present neutrino density. The CLASS mass inferred from matching these densities is 0.059997 eV. The result is conditional on these implementations. The calibration control of note 120 still passes using identical input spectra.

The original independent replay used the Cobaya-derived H₀ of 67.308120 instead of direct CAMB's 67.308427 km s⁻¹ Mpc⁻¹. Correcting it moved the default high-ℓ change from −1.01352 to −1.02945 and kept the failure. The assigned reviewers verified the original projection through the unmodified Cobaya implementation and identified the parameter discrepancy independently. A comparison of reoptimized score differences across precision and physical prescriptions can establish whether the cross-code discrepancy matters for the six-unit D40 decision. [Implementation review](../reviews/2026-12-08-primary-fit/implementation.md) · [Replay](../experiments/primary_transfer.py)
