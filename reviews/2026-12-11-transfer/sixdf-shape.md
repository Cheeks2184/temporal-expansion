# Independent review of 6dFGSv velocity shape transport

**LV3/O1 · 2026-12-11 · GPT-6.3 Astra, high effort.** Accept [524](../../research/524-sixdf-shape.md) as a supporting mathematical corollary and conditional computation. The fixed-noise bound survives. A fitted dispersion defeats its generalization. All registered numerical screens pass. One minor table correction is warranted. The last ΛCDM departure rounds to **0.1965** at four decimals (0.19654315 with the driver's rounded proxy). The listed 0.1966 is a conservative upper rounding.

I reviewed the [registration](../../predictions/sixdf-shape-transport.md) at `7d4b2ae21e3f7cf3e630a1b92157856621cad66f` and the working note and [driver](../../experiments/sixdf_shape_transport.py) over it. Their respective SHA-256 digests were `85370c5bda014ee57532eece20426123e77978258e21c0aaffc8aebdad0a128c` and `a4586f0b2265565b0e8a504877ad5d3ff095965b2dc8270482b30445f097e8ec`. No BOSS vector was opened.

## Mathematical challenge

For the population objective at t ≥ 0, define wᵢ(t) = tr(C⁻¹ S C⁻¹ Sᵢ). Each weight is nonnegative by the squared Frobenius norm of S¹ᐟ² C⁻¹ Sᵢ¹ᐟ². Their sum is the squared Frobenius norm of C⁻¹ᐟ² S C⁻¹ᐟ² and is strictly positive. Direct differentiation gives Σᵢ wᵢ(t)(t−rᵢ²). Thus every stationary point is a convex average of squared ratios, with weights evaluated at that point. The signs outside the interval and continuity on the closed interval ensure existence and confinement of global minimizers. No commutation, uniqueness or true Gaussianity is required. Fixed linear compression preserves the argument on retained coordinates with positive definite noise and nonzero signal. The result concerns the minimizer of the expected objective. Neither a realized estimate nor the mean or median of estimates inherits this proof.

For the dispersion example the true diagonal is (2, 3.2). Solving n+t=2 and n+2t=3.2 yields (n,t)=(0.8,1.2). For each true variance d the scalar objective log x+d/x is globally minimized at x=d, so the joint fit is exact and unique. Its amplitude √1.2 exceeds √1.1. Here n denotes a variance. Free positive dispersion suffices for failure even with diagonal signal and noise. This establishes a possible failure, without quantifying the bias of the survey fit.

## Independent replay

I ran the driver and then a separate calculation serially with OMP_NUM_THREADS, OPENBLAS_NUM_THREADS and MKL_NUM_THREADS set to 1, using `/home/joshua/.cache/uv/archive-v0/LmjxAna0UB1xBna8/bin/python -B` and `/tmp/temporal-class-334/class_public-3.3.4/class`. The binary digest matched [primary_matching](../../data/class-growth.json). I rebuilt the input files directly from the [refined fit archive](../../data/induced-primary-fits.json) and the specified species and recombination conventions, with no project Python imports. This independently checks the calculation around the same perturbation solver.

The reference has (ωb+ωcdm+ων)/h²=0.3175. Integrating linear total power in physical Mpc with the spherical Bessel top hat of radius 8/h Mpc gave raw σ₈ of 0.812052022 and 0.812034341 on the two grids. The corresponding amplitude factors are 1.027520378 and 1.027542750. Simpson integration gave 0.812030262 on the fine grid. I applied the square of the amplitude factor to primordial power for the reference alone. Native CLASS t_b and t_cdm are velocity divergences. Weighting them before squaring retains the cross term. At common q=k/h the physical wavenumber in the speed and primordial spectrum is hq, while d ln k=d ln q. This leaves no extra volume factor for dimensionless power per log interval. The angular response and coordinate map must remain common.

I reconstructed the signed speed using velocity power and the transfer sign, then used cubic Hermite interpolation with independently computed weighted harmonic slopes in log q. Both grids were internal to the CLASS coverage and all signs agreed. For [523](../../research/523-sixdf-velocity.md) I fitted a quadratic to synchronous cold plus baryon rms at ln a = 0, −0.005, −0.010. Its derivative at zero was 0.4146656917 for rolling and 0.4154634485 for vacuum. Simpson quadrature shifted each by under 0.0000022. The table uses the unrounded trapezoidal proxies.

| Model | Lower q | Fine ratios | Effective interval at 0.443 | Maximum departure / 0.068 |
| --- | ---: | --- | --- | ---: |
| Rolling | 0.0005 | 0.93582748–0.95110966 | 0.41457157–0.42134158 | 0.098175 |
| Rolling | 0.005 | 0.93582749–0.95110966 | 0.41457158–0.42134158 | 0.098175 |
| ΛCDM | 0.0005 | 0.93262238–0.96806155 | 0.41315171–0.42885127 | 0.196880 |
| ΛCDM | 0.005 | 0.93262238–0.96800990 | 0.41315171–0.42882838 | 0.196543 |

The largest change in an extremum was 0.0000364967 against 0.002 allowed. Both grids pass [0.292, 0.586] and the 0.25-width cap. These are discrete extrema. Even separate monotone interpolation on a segment need not make a ratio monotone.

## Prior art, relevance and judgments

[Johnson et al. §§3.3–3.5 and 5.4](https://arxiv.org/pdf/1404.3799v2) give the Planck parameters, squared growth rescaling in Eq. 27, perturbative velocity template, smoothing and the 0.443 reference. Their §6 also quotes 0.4439 for a large-scale comparison. Substituting that label as a sensitivity check raises the largest fine departure to 0.209693 widths or less. Both decisions survive. The registered label is appropriate for this exercise. Fixing total σ₈ alone does not enforce that exact growth rate for the adopted microphysics. [Abate et al.](https://arxiv.org/abs/0802.1935) already examine gridded velocity covariance and nonlinear effects on amplitude inference. [Zwiernik, Uhler and Richards](https://arxiv.org/abs/1408.5604) treat Gaussian linear covariance likelihoods more generally. The useful contribution here is the scoped bound and its application to these two calibrated spectra. I found no basis for claiming a new general estimation method.

**Empirical viability.** Both models pass the retrospective linear shape sensitivity test on these grids. Absolute survey adequacy remains open. The actual fitted dispersion, geometry, distance response, zero point, nonlinear spectrum and selection need a calibrated likelihood. The Newtonian velocity at the lowest q alone is insufficient for a light-cone observable.

**Predictive superiority.** Neither model gains a second observation or a held-out win. This challenges one proxy using the same 6dFGSv compression. The intervals describe possible population optima under fixed noise, with no sampling distribution or training uncertainty attached.

**Explanatory superiority.** Unsupported here. Both sides supply gravity, ordinary species, initial power and mode prescription, calibration and a common response. Flat ΛCDM obtains the same bound by covariance positivity with vacuum closure. The extra rolling law and fitted transition derive neither the reference normalization nor the dispersion model. Reopen the survey inference with the actual nuisance response and physically controlled velocity spectra.
