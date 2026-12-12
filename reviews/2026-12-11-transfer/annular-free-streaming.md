# Independent review of the collisionless annulus

**LV2/P3 · Accept [503](../../research/503-annular-free-streaming.md) as conditional proved-math, supporting corollary.** A nonzero fourth-order pressure contrast at equal density is possible with dust, Λ and initially isotropic collisionless radiation. The [502](../../research/502-equal-density-pressure.md) perfect-fluid result survives. The counterexample breaks the zero test but has a limited amplitude in this mixture. P3 remains open.

I reviewed the working files as GPT-6.3 Astra at high effort on base `6e7284b3db2fe4f78a6556ff43ba032a7f6b87e9`. SHA-256 at intake for [501](../../research/501-annular-ricci.md), 502 and 503 respectively was

    60f7c43dd6d56e858d3ab990cf9a1f52858547870e655effed5aeb2734d656a4
    97f9637a91f504c6293c31ce68b54ba23c5640a3dcdaa05d356e0766122e8d9e
    5bb49c1e62d90a1c6bdc31472262ebba0f90d5c708485e02ca957770c8bc9d32

I also checked the focusing conventions in 501 as integrated at `842a1c7`. The calculation assumes a smooth development about interior points of [499](../../research/499-expanding-compensated-annulus.md), before dust crossings. All time orders below refer to elapsed dust proper time. Along a ray the derivative uses that synchronous time, equivalently the affine derivative divided by the local photon energy.

## Quadrupole, flux and gravity

The initial intrinsic Ricci tensor has eigenvalues (−2,1,1) times a=m₀/R³. By the trace-free Gauss equation it equals E at launch because the extrinsic curvature and total spatial stress are isotropic there. Thus σ̇=−E. The collisionless quadrupole equation gives π̇=0 and π̈=−8ρr σ̇/15 at launch. Indeed the initial dipole and octupole and their first derivatives vanish throughout the patch, and the hexadecapole multiplying σ vanishes too. Full brightness isotropy matters. Matching initial stress alone leaves higher moments free.

As an independent angular check, for radial cosine μ the bolometric intensity perturbation is 2ρr a(1−3μ²)τ². Averaging against μ² gives 2(1/3−3/5)=−8/15 in units of ρr aτ². The tangential eigenvalues are each +4/15. This fixes both the sign and the factor of two in π=(4/15)ρr Eτ²+O(τ³). Outward stretching cools the radial directions preferentially.

The dangerous term is a potential cubic flux with a quartic effect on energy. In the spatial metric of 499 the radial divergence of E in an orthonormal frame is

    √(1−2m₀/R) [∂R(−2a) + 2(−2a−a)/R] = 0.

Dropping the connection term would change the conclusion. The initial flux and its first derivative vanish by homogeneity and isotropy. Conservation then gives uniform ρr, ρ̇r and ρ̈r at launch. Hence Dρr=O(τ³) and div π=O(τ³), since the quadratic coefficient uses the launch connection. Integrating the momentum equation gives q=O(τ⁴), also after spatial differentiation on smooth interior patches. The resulting energy transport starts no earlier than fifth order in density.

Trace freedom alone would leave a varying energy density possible. Here the uniform monopole derivatives guarantee uniform radiation contributions to J through second order, since M²Jr=ρr. The six-direction average in 501 gives M²Br=4ρr/3 exactly. Individual directions can already see π at quadratic order. In the shear equation π/(2M²) starts at second order and cannot change the linear shear. Thus σᵢⱼσⁱʲ=Tτ²+O(τ³) and dust Raychaudhuri gives Δθ=−ΔT τ³/3+O(τ⁴). The lower scalar derivatives needed for the clock lapse in [500](../../research/500-tidal-clock-compression.md) remain uniform. The fifth-order clock mismatch and the higher-order pressure boost in 501 introduce no quartic correction.

## Event matching and a limit on imitation

The expansion term gives 4ρr Z/3. The shear work −σᵢⱼπⁱʲ gives +ρr ΔT τ⁴/15 after differencing and integration, or +4ρr Z/5. Thus Δρr=(32/15)ρr Z+O(τ⁵). Write A=4ρr/5 and keep the launch enthalpy F of 502. The time slope C uses F because the shear work vanishes initially. The second event moves by

    δτ = −(1+A/F) Z/θ + O(τ⁵).

It occurs earlier for the smaller radius chosen first. The extra pressure at equal time is AZ/3, and advancing the comparison to equal density subtracts CAZ in addition to 502's subtraction. This gives exactly [4y Fd+(1/3−C)A]Z through fourth order. The coefficient is positive for dust and free radiation of positive densities with Λ alone as the dark component. The sign of the difference follows ΔT.

For that comparator only, put f=4ρr/(3F) in (0,1). Then C=f/3. Using the **original equal-time** density contrast as denominator, the limiting ratio obeys

    R = f(1−f)/(5+3f) ≤ 1/(√5+√8)² ≈ 0.038988.

Indeed 1/R=5/f+8/(1−f), minimized at f=√5/(√5+√8). Both single-component limits give zero. Thus this mixture alone cannot reach either rounded dust-plus-rolling ratio in 502 even with a free radiation fraction. This additional review check concerns ideal leading coefficients only. Other stresses, initial gradients or an uncontrolled elapsed interval can invalidate the bound. A quadrupole subtraction would require directional information discarded in B. At leading order τ²Δ(Eᵢⱼπⁱʲ)/4=AZ+O(τ⁵) with E evaluated at launch, provided the stress quadrupole is isolated and absolutely normalized.

## Prior art and judgments

[Maartens, Gebbie and Ellis, equations (74)–(75)](https://arxiv.org/pdf/astro-ph/9808163#page=14) supply the exact collisionless energy and momentum equations. [Clarkson and Maartens, equation (4) and Appendix A](https://arxiv.org/pdf/1005.2165#page=3) give the shear source and higher moments. Their prolonged isotropy argument does not apply on one initial slice. [Malik and Wands, equations (9.5)–(9.8)](https://arxiv.org/pdf/0809.4944#page=60) explain relative nonadiabatic pressure. The mechanism is established. The application worth retaining is the explicit coefficient and flux cancellation for this prepared nonlinear annulus. I found no basis for a broader priority claim.

**Empirical viability remains open.** No local radiation history, curvature calibration, finite-time remainder or observational uncertainty has been established for either cosmology.

**Predictive superiority remains unestablished.** The Λ counterexample defeats an unrestricted zero criterion. A conditional amplitude separation survives in the narrow comparison above. There is no withheld measurement. Identical stress laws and preparation in GR give identical predictions.

**Explanatory superiority is unsupported here.** Both accounts require Einstein gravity, the compensated expanding data, dust markers, radiation initial distribution and kinetic law, and the same curvature protocol. Λ supplies a constant density. The rolling branch supplies its constraint, charge, winding and reference scale. Ordinary collisionless evolution already derives the contaminating term with the same inputs. No independent law or calibration has been eliminated.
