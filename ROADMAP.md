# Frontier and decision rules

## 1. Separate mass and nuclear responses

A retrospective optical–microwave projection now resolves a mass-to-nuclear-factor combination under constant drift. The first molecular test (SF6/Cs) gives a third row but is limited by the effective nuclear mass and systematic error. Pursue another transition only with independently calibrated sensitivity or enough precision to change this conclusion. [SF6 test](research/07-molecular-rank.md) Check its conditioning, exposure and covariance, including shared references, before using its measured rate. [Completed projection and window bound](research/05-optical-microwave.md)

The scalar gauge-kinetic model has already failed the distinguishing rank test. Seek an explicit additional material coupling (for example, to a dimensionless mass ratio), calculate two independent atomic response vectors, and determine the rank **before** inspecting residuals. With two simultaneously sampled ratios, project out the alpha response. The variance of the projected statistic must include shared clocks and theoretical sensitivity uncertainty. For asynchronous data, equalize the observing kernels or explicitly restrict the signal history. Stop if the response is zero, collinear, or the nonzero component is unconstrained at useful precision. A new free coefficient per clock has no transfer prediction.

Possible evidence includes optical versus microwave comparisons and the Boulder network. The 2021 Al/Yb/Sr ratios obey one closure relation for simultaneous observations. A later NIST comparison reports discrepancies between campaigns. Verify overlap, hardware changes and systematics before treating those differences as time trends. Reserve a separate instrument or epoch for external testing. [BACON collaboration](https://doi.org/10.1038/s41586-021-03253-4) · [Later NIST comparison](https://www.nist.gov/publications/optical-clock-frequency-ratios-uncertainty-32-10-18)

## 2. Relative cones with calibrated source physics

Construct a covariant example whose characteristics predict a specified redshift or frequency dependence and a stable GR limit. Derive source-frame versus observer-frame delays. Test whether several sources with constrained intrinsic lags and independent distances can identify a propagation parameter. Include the GW waveform model behind any inferred distance. Defer large strain downloads until an identifiable statistic requires them.

## 3. Symmetry and emergence

The two-sector strain calculation found exact proportionality is required and exchange symmetry permits a split. Next evaluate a dynamical mechanism for speed convergence across inequivalent representations. Establish whether a symmetry forces equality under perturbations, and derive what clocks built from those modes measure. An approximate acoustic cone without an operational universality argument leaves B2 open. Causal-order reconstruction or a fundamentally finite-step update rule alone cannot establish the dynamical origin of causality.

## 4. Cosmological dynamics and formal checks

Only take a candidate to supernova, BAO, BBN or CMB likelihoods after deriving its background expansion, perturbations, photon and clock couplings and observable-to-data map. Test whether it predicts a clock or cone relation beyond GR plus a varying constant. The lattice coefficient theorem is now kernel-checked. A further bounded target is the homogeneous interval reparameterization or the analytic bridge from coefficient support to a precursor. Estimate the dependency and storage costs before introducing a real-analysis library.

## 5. Cosmological clocks with independent standards

The 13-supernova spectral-aging analysis has established where the nearby template calibration enters. A productive next question is whether two transitions in the same distant absorber with different sensitivities can resolve a dimensionless material change independently of the common cosmological redshift. Start with a primary absorber release, audit wavelength calibration, velocity-component structure and isotope assumptions, then derive the signed relation between the two measured line positions. Compare with the local clock results only under an explicit field history. Do not equate lookback time and redshift in an alternative model without deriving their map. [Completed spectral-aging analysis](research/08-cosmological-clocks.md)

The [right-region Fe II test](research/09-absorber.md) found a nominal contrast and a counterexample within the separate atomic sensitivity ranges. For an empirical follow-up seek UVES 1608 plus red transitions in the same material, including calibration across the arms, velocity ties and joint uncertainty. A separate re-fit of the same ESPRESSO pixels cannot serve as independent confirmation.

The [two-sector running and many-species counterexample](research/10-interacting-speeds.md) resolve the finite-scale transfer at weak coupling. A mechanism for material clocks and gravity remains open.

The [covariant test-matter model](research/11-disformal-timing.md) fixes the redshift kernel. For the flat pure kinetic scalar it also gives an exact, conditional late-time acceleration exclusion.

The [dust extension](research/12-gravitating-dust.md) supplies a rolling counterexample at one epoch and a finite-redshift exclusion for this same model. Its all-charge past-acceleration criterion has a short polynomial sign proof.

The positive-charge polynomial now has a [kernel-checked physical-interval proof](formalization/Dust.lean). The lab-to-cosmology and source/host transfers remain independent of that proof.

**Next bounded target.** Return to the material-standards question. Kotuš et al. Table 2 and pinned right-region fit include UVES Fe II 1608 and the much weaker 1611 in four sub-spectra. Determine whether the fixed 1611 fit window contains measurable absorption in the published coadd. Before examining the pixel values, use all valid centers in 3465.0–3466.4 Å, unit continuum and the direct integrated flux decrement. Check sensitivity to continuum placement and shared noise. Derive the two-line contrast and the calibration slope that can imitate it. [Primary UVES paper](https://arxiv.org/abs/1609.03860v1) · [Versioned release](https://doi.org/10.5281/zenodo.51715)
