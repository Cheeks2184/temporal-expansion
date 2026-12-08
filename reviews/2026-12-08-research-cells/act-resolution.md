# Independent ACT DR6 resolution review

**D42.** The registered ten-band test has low expected separation for the common primordial amplitude, intermediate separation for equal present-day linear cb rms, and low separation for either template after a free power normalization. Both prescriptions give the same classifications. The equal-rms result falls between one and two covariance standard deviations. This supports a computed, conditional entry for D42. D3-A stays open. [Registration at 3ede5c9](../../predictions/act-lensing-resolution.md)

**Assignment.** Astra 6.2 high, independent Boltzmann, likelihood and falsification review, 8 December 2026, of registration `3ede5c9` on working base `5a91988`. I computed theory vectors from the two frozen distance-fit points using CAMB 1.6.6 and reduced the release windows and covariance independently of the project's CLASS forecast. I accessed the two released arrays only. The predeclared decision required d≥2 in both power prescriptions for two-standard-deviation separation and d<1 in both for low reach.

## Observable and covariance

The ACT lens-only wrapper selects rows 2 through 11 in Python indexing from the 18×3000 convergence window, and both corresponding axes of the CMB-marginalized ACT-only covariance. Direct checks give rank 10, a symmetric positive-definite covariance with 2-norm condition number 40.19, and nonnegative windows with unit sums to rounding. The bands share their endpoint multipoles. Their nonzero support runs between successive entries of (40, 66, 101, 145, 199, 264, 339, 426, 526, 638, 763). I included every supported multipole and the full cross-band covariance. The SHA-256 hashes of the input files agree with the independent provenance report. [Source review](lensing-sources.md) · [Release wrapper at b386ddb](https://github.com/ACTCollaboration/act_dr6_lenslike/blob/b386ddbb5821c1216c709f051c9289292f174d30/act_dr6_lenslike/act_dr6_lenslike.py)

Writing C=GGᵀ for the released ten-band covariance and H=(792−10−2)/(792−1)=780/791, I formed whitened means v=√H G⁻¹ W Cᵛᵃᶜ and b=√H G⁻¹ W Cˡᵃᵖˢᵉ. The fixed-amplitude distance is ‖v−b‖. Minimizing ‖v−αb‖ gives α=(v·b)/(b·b), positive in every case. This projects out one overall power factor, keeping the covariance fixed. The wrapper supplies 792 simulations explicitly, while the standalone loader has a default of 796. The CMB-marginalized mode disables the extra fixed-CMB spectrum-response corrections. [Wrapper defaults](https://github.com/ACTCollaboration/act_dr6_lenslike/blob/b386ddbb5821c1216c709f051c9289292f174d30/act_dr6_lenslike/act_dr6_lenslike.py#L478-L514) · [Precision correction](https://arxiv.org/abs/astro-ph/0608064)

## Independent theory and resolution test

I used the matched neutrino, adiabatic primordial and recombination settings of the [independent linear review](lensing-transfer.md). Vacuum uses Λ. Lapse uses the analytic w(a) sampled at 8,193 scale factors in CAMB's PPF closure. The exact-stress calculation is the separate CLASS result. Conversion of default CAMB PP by π/2 reproduced the raw-potential conversion [L(L+1)]²/4 on every supported multipole. Coarse/fine requested lmax were 1500/2500, lens_potential_accuracy 1/3, AccuracyBoost 1/1.6, lAccuracyBoost 1/1.3, lSampleBoost 1/1.5, with 42/90 log-k samples per unit and kmax of 7h/14h Mpc⁻¹ for the cb transfer. I computed the equal-rms primordial multiplier from linear cb transfer integrals at z=0. The fine value was 1.0399980. I reran the nonlinear lapse prediction at that increased A_s. A multiplicative normalization of an already nonlinear output has a different effect on its shape.

| Matter power and calibration | Coarse d | Fine d | Coarse profiled d | Fine profiled d | Fine α |
| --- | ---: | ---: | ---: | ---: | ---: |
| Linear, common A_s | 0.24071 | 0.24057 | 0.05109 | 0.05106 | 1.006358 |
| Linear, equal σ_cb | 1.24488 | 1.24504 | 0.05109 | 0.05106 | 0.967653 |
| Takahashi, common A_s | 0.29330 | 0.29470 | 0.08595 | 0.08787 | 1.007495 |
| Takahashi, equal σ_cb | 1.23454 | 1.23707 | 0.06324 | 0.06227 | 0.968360 |

The largest refinement shift was 0.00253 in d, below the registered tolerance of 0.1. The equal-rms linear template is the common-amplitude lapse column below times 1.0399980. The entries are 10⁸ times the predicted dimensionless convergence bandpowers.

| Band | Linear vacuum | Linear lapse | Takahashi vacuum | Takahashi lapse | Takahashi lapse, equal σ_cb |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 20.38746 | 20.29675 | 20.34326 | 20.24941 | 21.05728 |
| 2 | 17.28502 | 17.19803 | 17.28829 | 17.19486 | 17.88186 |
| 3 | 13.49890 | 13.42071 | 13.55544 | 13.46828 | 14.00784 |
| 4 | 10.08782 | 10.02151 | 10.19218 | 10.11542 | 10.52238 |
| 5 | 7.42369 | 7.37008 | 7.56669 | 7.50205 | 7.80571 |
| 6 | 5.47652 | 5.43446 | 5.64709 | 5.59403 | 5.82232 |
| 7 | 4.04388 | 4.01140 | 4.23031 | 4.18721 | 4.35987 |
| 8 | 2.96068 | 2.93584 | 3.15329 | 3.11840 | 3.24864 |
| 9 | 2.16031 | 2.14136 | 2.35278 | 2.32448 | 2.42304 |
| 10 | 1.59117 | 1.57669 | 1.77904 | 1.75590 | 1.83167 |

## Objections and disposition

**Nonlinear extrapolation.** Takahashi et al. calibrated the fitting formula on N-body simulations including constant-w models. CAMB's tabulated dark energy evolves the true tabulated background for the linear transfer, but its HALOFIT routine takes a present-day w and the negative spline slope for its auxiliary approximate density fractions. For this table it receives approximately (−0.61795, −4.23638). CLASS's default HALOFIT branch evaluates the background density fractions and w(a) at the current epoch of the correction. These implementations supply distinct extrapolations to the rapid lapse transition. The separate exact-stress CLASS nonlinear results are 0.25230 and 1.27617 before profiling, then 0.06215 and 0.03601 with the two normalizations profiled. The largest difference from the independent CAMB numbers is 0.0424, greater than CAMB's refinement shift, with all registered decision bins unchanged. These discrepancies include differences in both perturbation closure and nonlinear implementation. Quantitative lensing predictions for the physical nonlinear scalar would require separate calibration. [Takahashi et al.](https://arxiv.org/abs/1208.2701) · [CAMB tabulated w](https://github.com/cmbant/CAMB/blob/1.6.6/fortran/DarkEnergyInterface.f90#L166-L184) · [CAMB HALOFIT](https://github.com/cmbant/CAMB/blob/1.6.6/fortran/halofit.f90#L265-L284) · [CLASS HALOFIT](https://github.com/lesgourg/class_public/blob/v3.3.4/external/Halofit/halofit.c#L98-L115)

**Conditioning and overlap.** The expectation assumes each distance-fit point fixed and a common survey covariance. Its magnitude depends on how the primordial normalization was selected. Neither posterior spread in the fitted backgrounds nor physical priors on A_s have been integrated. ACT's lens-only covariance propagates normalization uncertainty from ACT DR4 and Planck primary spectra, and the histories were selected with a Planck primary-distance compression. The forecast uses only the ACT covariance. A joint empirical claim would require consistent treatment of the primary likelihood and reconstruction response. No ACT measured band centers were used. [ACT cosmology, Appendix A](https://arxiv.org/html/2304.05203v2#A1) · [Reconstruction and covariance](https://arxiv.org/html/2304.05202v3#A2) · [Frozen fits](../../research/106-native-planck.md)

**Relevance and prior art.** Supporting, corollary. ACT already measured lensing and applied its likelihood to late-time structure growth. Searches for ACT DR6 convergence bandpowers for the transient Chaplygin or logistic generalized-unimodular history found no earlier application to these particular two frozen templates and calibrations. The prospective answer narrows the reach of this particular observation. A classically matched scalar shares the lensing prediction, so the result leaves the physical origin of acceleration open. [Published ACT cosmology](https://arxiv.org/abs/2304.05203) · [Classical scalar equivalence](https://arxiv.org/abs/2011.06521)
