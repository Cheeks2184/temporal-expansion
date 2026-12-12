# Independent review of 746 · LV3/O1

**Verdict.** Accept as a conditional computed supporting corollary. I reviewed [746](../../research/746-growth-primary-refinement.md) at `79b247b7a2ff11c1621438a138a2f8c790d04d13` as the independent Astra high-effort reviewer. The [retrospective protocol](../../predictions/growth-primary-refinement.md) at ancestor `de428b1` would fail on any probability span ≥.001 or any changed .05/7 or .05/14 decision. Neither occurred in the four registered combinations. Worth retaining because [740](../../research/740-growth-calibration-screen.md) failed the earlier precision comparison. Those failures stand.

## CLASS and calibration audit

I checked the pinned fit and local executable hashes against the note and read the two drivers, shared input builder, CLASS 3.3.4 precision declarations, lapse implementation, output order and primary likelihood. No native run, new sky vector or independent regeneration of the six PR3 scores. The old binary reference through 719, 718, 707 and 444 matches the new one. The new driver checks the fit hash and PR3 archive sizes and hashes. It trusts the supplied executable.

* Both paths use refined physical fits, remove the final gain, and shift τ by t and ln(10¹⁰ A_s) by 2t. This preserves A_s exp(−2τ). The rolling branch overrides the default κ=6 with 2 and uses y₀=.8551193782, zero Λ, no PPF and no matching perturbation. Vacuum gets no lapse fluid. Helium, RECFAST, massive neutrino and HMcode 2016 settings agree.
* Accurate lensing stays on. The multipole margin goes from 1000 to 1200, linear and log steps from 25 and 1.025 to 20 and 1.02, k cutoff factor from 3 to 3.5, subhorizon k and linear q steps from .025 and .25 to .020 and .20, and integration tolerance from 10⁻⁶ to 5×10⁻⁷. The new reader selects TT, EE and TE from the CAMB-format lensed file, skips BB and passes TT, TE, EE in μK² D_ℓ through 2508. This removes 719's conversion to C_ℓ and back. Plik_lite, Commander and SimAll each divide by gain squared once. The weights ignore all PR4 columns.
* Both inherit the [legacy halo approximation](../../research/123-halo-history.md). The matched source uses the present CPL tangent in the concentration correction and standard CPL fields in its internal growth calculation. A precision comparison cannot bound that physical error. SimAll also uses a discrete lookup. The vacuum central lowE term moves by +.007438309 while the endpoints stay fixed, so omitting that block would distort both penalty changes.

I keyed [719](../../data/clock-planck-calibration.csv) and [746](../../data/growth-primary-refinement.csv) by history, resolution and t, differenced each block against its own center, summed and normalized prior × exp(−Δχ²/2). Triples are ordered −.01, 0, +.01. All four noncentral penalties remain below six.

| History and run | Penalties at − and + | Weights 1/4/1 | Equal-prior weights |
| --- | --- | --- | --- |
| Rolling 719 fine | 2.078669, 1.583941 | .073584, .832182, .094234 | .195772, .553513, .250715 |
| Rolling 746 | 2.079888, 1.579084 | .073525, .832029, .094446 | .195557, .553242, .251201 |
| Vacuum 719 fine | 2.065319, 1.633783 | .074212, .833705, .092083 | .198046, .556216, .245738 |
| Vacuum 746 | 2.061440, 1.624067 | .074312, .833211, .092477 | .198117, .555338, .246545 |

The penalty changes are (+.001218545, −.004857359) and (−.003878606, −.009715673).

## Independent growth reconstruction

Ran the requested replay with one numerical thread.

```sh
/home/joshua/.cache/uv/archive-v0/6ysOlNv2bNzZyIG6/bin/python -B -m experiments.growth_refined_screen /tmp/te-dr1-gal /tmp/te-dr1-qso.h5 /tmp/te-dr16q
```

Separately I sorted the six HDF5 measurements by effective redshift, checked the coordinate labels, and read the DR16 mean and total covariance directly. For geometry and optional slope X, growth g, covariance C and prediction p, I used B=C_gX C_XX⁻¹, b=[g−B(X−p_X)]/p_g and s²=(C_gg−B C_Xg)/p_g². Omitting slope removes its row and column before regression. I evaluated the two weighted erfc tails at means exp(t), taking their minimum, and used distance to the allowed mean interval for the supremum. This avoids the production Cholesky and normal CDF paths. All 420 probabilities across five distinct grid pairs including 740's coarse pair agreed within 2.3×10⁻¹⁵.

| History and slope | Max span 1/4/1 | Equal | Best shift | Minimum DR1 probability |
| --- | ---: | ---: | ---: | ---: |
| Rolling included | .000207514 | .000246005 | .000188243 | .07293772 |
| Rolling omitted | .000023435 | .000060637 | 0 | .10885566 |
| Vacuum included | .000206029 | .000246925 | .000181188 | .07892336 |
| Vacuum omitted | .000026600 | .000066106 | 0 | .12760194 |

Every nonzero maximum is the LRG bin at z=.918585. The fine filters differ only in slope, explaining the exact zeros. Reinstating 740's original pairing reproduces its equal-prior misses .001272882, .001051773 and .001178192 in the first three rows. The replay prints precision booleans without asserting them. I explicitly required finite probabilities and all twelve refined maxima below .001.

With [649's rounded density derivatives](../../research/649-clock-growth-conventions.md), DR16 gives (b,s)=(1.25502677,.08199353) rolling and (1.23699487,.08062921) vacuum. New probabilities in table order of prescriptions are (.001910803,.001980520,.002810345) and (.003355257,.003465049,.004882719). Only DR16 trips .05/7, in both histories under every prescription. At .05/14 only the favorable vacuum shift escapes among DR16 cases. The closest decision, vacuum equal prior, lies .00010638 below .05/14. Its actual span is about .00000121. The generic .001 tolerance alone would be insufficient to guarantee this decision. I checked both masks across both slope treatments and all grid pairs.

## Prior art and judgments

[Planck VI §3.3](https://arxiv.org/abs/1807.06209) discusses the screened-amplitude degeneracy. [CLASS III](https://arxiv.org/abs/1104.2934) benchmarks precision against CAMB in ΛCDM. [DESI 2024 V](https://arxiv.org/abs/2411.12021) and [Neveux et al.](https://arxiv.org/abs/2007.08999) describe the underlying compressions. I found no independent validation of this particular rolling transfer or these discrete priors in those sources. The contribution is the finite numerical check on reused estimates.

* **Empirical viability.** Both fixed histories miss the conditional DR16 screen and clear the DR1 growth screens. O1 remains open pending estimator response, training dependence and broader uncertainty propagation. The comparison supplies no continuum error bound or cosmological exclusion.
* **Predictive superiority.** Unsupported for κ=2 versus flat ΛCDM here. The observations were reused, with no independent paired validation. Mixture coverage applies to its specified predictive law. The best shift protects individual allowed means and can vary by bin.
* **Explanatory superiority.** Unsupported for this comparison. Shared gravity, matter, initial spectrum, screened path, priors and compression suffice for the same calibration argument in ΛCDM. Rolling supplies the dark mode and calibrated charge and transition in place of a vacuum density. This refinement derives none of those inputs.
