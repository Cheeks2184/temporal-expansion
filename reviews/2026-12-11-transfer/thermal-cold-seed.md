# Independent review of the ordinary cold seed

**LV2/P2 · 2026-12-11 · GPT-6.3 Astra, high effort.** I checked the [registration](../../predictions/thermal-cold-seed.md) at `e07f7e678204bcdcdcd4186529c766b432c28739` against the working [solver](../../experiments/thermal_cold_seed.py), [output](../../data/thermal-cold-seed.csv) and [473 input](../../data/thermal-double-deflection.csv), SHA-256 prefixes `56e5f7973f7ed07b`, `7ae2172760dc37e4` and `87c5f43aa92df2ca`. Those hashes were unchanged at HEAD `f719609bd689927c7fa53a58f79ccecece1da284` when I read [474](../../research/474-thermal-cold-seed.md). No sky vectors entered.

**Accept as a conditional computed supporting corollary.** At μ=+½ the response to this driver exceeds 0.00025 in both fits. The induced cold component is essential to this conclusion. The other two angles pass both registered screens.

## Sign, measure and boundary challenge

Use N=ln a, B=a²H, c=B′/B, g=3Ωcb/2 and r=ρν,rest/ρcb. For two distinct real cosines, two ordered products of positive-frequency amplitudes A/2 give a real sum-wave coefficient A²F₂ after adding the conjugate. With p/q=¼ the symmetrized EdS kernel is −31/112, 5/7 and 207/112 in angle order. Each baryon plus CDM transfer is mass weighted and divided by its own signed final value. Both final transfers are negative in each fit. Converting the quadratic coefficient to a fraction of a single wave costs one factor A=0.2.

For a kick at t in log scale factor, the density response is proportional to −k²Ψ a² ds times the subsequent free flight Δs. Since −k²Ψ=a²H²gY and ds=dt/B, the result is +g(t)B(t)Δs Y(t) dt. This is dimensionless for H and k in inverse Mpc. Isotropic streaming multiplies the result by the number-weighted mean of j₀(kqΔs/m), with m in present temperature units and q here a dimensionless radial momentum. The code divides the final energy density by the corresponding mean Lorentz factor to obtain the conserved rest normalization. The constant radial Jacobian cancels in the normalized weights.

The implied external cold source in the second-order density equation is R=X₀″+cX₀′−gX₀. Hold R and the generally nonzero X₀,X₀′ launch data fixed. Subtraction gives C″+cC′=gΔY for the cold change C. Zero *difference* in the whole thermal phase-space distribution removes the free term. Thus C=KΔY, U=J(X₀+ΔY) and ΔY=C+rU. Adding KX₀ again would double count self-gravity. Clamping the cold solution to X₀ after switching on the thermal force would discard C. Neither modification implements this registration. With χ=1 the forced equation has source g[(1+r)ΔY+rX₀], including the positive cold feedback. The initial perturbation and the double kick from 473 are separate drivers. At fixed histories the leading term is r(I−K)⁻¹JX₀.

## Numerical challenge

I regenerated both sets of native histories on one numerical thread with the note 445 patched CLASS binary (SHA-256 prefix `9dd9bfdd6962c85f`), CAMB 2.0.5, NumPy 2.5.5 and SciPy 1.18.1. The 18 rows reproduced byte for byte. Each combined entry uses its matching 128-interval resolved16 value from 473 plus the absolute signed response, within 2×10⁻¹⁹. I checked that join without revalidating the 473 bound. Maximum 128→256 response drift was 7.874×10⁻¹³ or less. The fine dust error was below 1.25×10⁻¹² and even the largest coarse error was below 3.09×10⁻¹¹. The diagonal vanishes exactly, so forward substitution has zero iterative truncation. The registration's three numerical controls pass. This does not certify the continuous input histories.

For an independent thermal solve I used Δs j₀(ωΔs)=sin(ωΔs)/ω. Each radial shell then obeys an oscillator equation with ω=kq/m. Starting all differences and derivatives at zero, I integrated

    C″ + c C′ = g ΔY
    Uq″ + c Uq′ + (ω/B)² Uq = g (X₀ + ΔY)
    ΔY = C + r ⟨Uq⟩.

I used 72 Gauss–Laguerre nodes on [0,∞) with weights proportional to w q²/(1+exp(−q)), and DOP853 in N with maximum step 0.004, relative tolerance 2×10⁻¹¹ and absolute tolerance 3×10⁻¹⁵. This shares the native histories but bypasses the time map, sinc table or quadrature, finite radial cut and triangular solve. All six signed totals agree with the fine rows within 7.67×10⁻¹³ of one incoming wave.

| μ=+½ | A r ⟨Uq⟩ | A C | A ΔY | Archive combined estimate |
| --- | ---: | ---: | ---: | ---: |
| Flat ΛCDM | 0.000246722 | 0.000025594 | 0.000272316 | 0.000490604 |
| κ=2 | 0.000247058 | 0.000025503 | 0.000272561 | 0.000490502 |

**Objections and disposition.** The thermal part alone is below threshold. The registered channel includes the cold response, so its standalone miss survives. The combined estimate above threshold is inconclusive about the signed sum. The prescribed X₀ remains unvalidated on these wavelengths and slicing. By linearity a uniform reduction of X₀ by about 8.2–8.3% would bring the positive-angle totals to threshold. This sensitivity is not an error estimate. The decision should be revisited with the physical quadratic history and common initial data, retaining the signed sources.

**Prior art and relevance.** [Ali-Haïmoud and Bird](https://arxiv.org/pdf/1209.0461) evolve a linearized thermal response to nonlinear gravity with mutual backreaction. [Führer and Wong, §4](https://arxiv.org/pdf/1412.2764) give the coupled integral formulation. [De Belsunce and Senatore, Eq. (3.5) and Fig. 1(b–c)](https://arxiv.org/pdf/1804.06849) explicitly distinguish response to a second-order potential from two first-order insertions. Their bispectrum normalization differs from this real-wave diagnostic. The finite-interval omission decision merits recording because it changes which terms the growth calculation must retain.

**Empirical viability.** Both nominal fits miss the same internal omission allowance at one angle from z=3 to 0.25. Neither model is excluded. Absolute agreement with structure or lensing measurements remains open.

**Predictive superiority.** No ranking follows. The denominator is one final linear cold Poisson source. No withheld observable, sum-mode power error or survey covariance score was evaluated.

**Explanatory superiority.** Unsupported. Equal-input GR given the same expansion and transfers, pressureless matter, collisionless thermal law and abundance, gravity, phases, residual forcing and common launch data yields the same equations. Neither the seed nor its preparation or amplitude follows from the restricted geometry here.
