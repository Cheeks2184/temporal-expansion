# 422. Does a slowly grown external well prepare a hydrostatic clock?

**LV2/P3.** The [registered test](../predictions/local-clock-forced-response.md) asks when the [aligned stationary response](421-static-winding-in-a-well.md) is a good description of an initially homogeneous rolling material. Use a single nonzero spatial Fourier harmonic on a flat torus. The prescribed weak metric has lapse 1+Φ and spatial metric (1−2Ψ)δᵢⱼ to first order, with Φ=Ψ for the source test. Work in background matter proper time t. Denote the background rate by μ, the sound speed by c=√(1−Aμ²), and the fixed mean label density by s=W/V=c/(bμ). Take 0<c<1. The background λ<0, dark rest density ρ and pressure p are constant, with ρ+p=(1−c²)ρ. The geometry is external and the evolution is conservative. The conclusion concerns linear response about these data.

## Retarded density response from the constrained material

Write φ=μt+η. On a nonzero spatial harmonic the label equation enforces δλ=0 because λ is constant in the background and constant on each clock leaf. To see that imposing the volume constraint does not discard the harmonic, write the perturbed label map as its homogeneous linear map evaluated at x+ξ. The multiplier variation in coordinate densities gives

    sμ ∇·ξ = Φ/(bc) − 3cΨ/b − [Aμ/(bc)+s] η̇.

Every term has zero spatial mean. A periodic longitudinal displacement exists by inverting the Laplacian on this subspace. The perturbations have zero total winding and charge changes to first order; choosing the unperturbed homogeneous sector supplies the remaining integration data. Transverse label names do not affect the stress. The constant-λ topological term has identically conserved current. For the kinetic current, the perturbed time density is proportional to η̇−μΦ−3μc²Ψ, and the spatial current to −c²∇η in the same normalization. Its conservation therefore gives

    η̈ − c² Δ η = μ (Φ̇ + 3c² Ψ̇),
    δρ = (ρ+p)/c² (η̇/μ−Φ).

The second equation follows from ρ=−λ/(bc) with the local proper rate perturbed by η̇−μΦ. The density is the rest-frame scalar; an initially static observer's frame energy agrees to first order in the induced fluid velocity. Because the background density is constant, a first-order change of time slicing adds no density perturbation here. Perturbations in wavelengths and clock readout multiply first-order responses and do not affect the linear comparison at fixed times.

As a separate check, write v=−∇η/μ. Linear energy conservation gives δρ̇=−(ρ+p)(∇·v−3Ψ̇). Euler's equation gives v̇=−∇Φ−c²∇δρ/(ρ+p). These two equations with zero initial data reproduce the clock equation and density response, including the spatial-metric term. Prior studies solve the fluid equations for dark energy in stellar and halo potentials. Here the global sector, local scalar and label response are explicit. [Novosyadlyj et al.](https://arxiv.org/abs/1404.0276) · [Covariant constrained material](https://arxiv.org/abs/2011.06521v1)

## Source duration relative to the sound-crossing time

Take Φ=Ψ=h f(t)cos(kx), k>0, where f=0 before zero and f=1 after T. The initial clock perturbation and its velocity vanish. Let ω=ck. The hydrostatic late density coefficient is D_stat=−(ρ+p)h/c². Retarded oscillator evolution gives the following coefficient for t≥T:

    D(t)/D_stat = 1 − (1+3c²) ∫₀ᵀ cos[ω(t−s′)] f′(s′) ds′.

Thus the exact amplitude of the residual divided by |D_stat| in this linear problem is (1+3c²)|∫₀ᵀ exp(iωs′) f′(s′) ds′|. Its phase retains the switch timing. Finite-duration forcing generally leaves a free oscillation. A time average over complete periods recovers the hydrostatic mean. A pointwise measurement has the residual above.

For a linear ramp the normalized residual is (1+3c²)|sin(ωT/2)/(ωT/2)|. At T=2πm/ω for positive integer m it vanishes exactly. The potential is continuous at each corner; its derivative has a finite step, so η and η̇ are continuous. The fast-ramp limit is 1+3c² and a duration-independent upper envelope at large ωT is 2(1+3c²)/(ωT). For a smooth rescaled history f=F(t/T), the Fourier integral tends to zero as ωT→∞ when F′ is integrable. If F′ vanishes at both endpoints and F″ is integrable its magnitude is bounded by ‖F″‖₁/(ωT). These are statements about specified switching shapes. An arbitrarily long total interval with all growth concentrated in a short subinterval need not have a small residual. An independently prepared incoming acoustic mode would add its own homogeneous solution.

**Judgments.** This synthetic response identifies the source duration, shape, incoming state and epoch-dependent sound speed needed to justify a static approximation. A finite residual in an ideal periodic single mode is compatible with dephasing for a localized packet. No measured source, gravitational backreaction or cosmological frame evolution is included. The limits require perturbations sufficiently small at the chosen finite c and apply at the order calculated. Empirical adequacy against GR local tests and comparative predictive performance against ΛCDM remain open. GR supplied with the same constrained material, imposed geometry and initial state inherits the transfer, giving no explanatory saving. Conditional, supporting, corollary; independently derived on the specified domain. Next use a conserved ordinary source and cosmological boundary data to compute its metric potentials with the dark response included.

**Replay.** Run `python3 -m experiments.local_clock_preparation`. A 4096-point midpoint rule and monotone inversion reproduce the static example of note 421 (dimensionless minimum winding 0.063661979 and μ=0.999047296 at winding 0.08). A time integration of the fluid conservation equations at two speeds and four switching times agrees with the post-ramp scalar amplitude within 10⁻⁹, including the zero at one complete acoustic period. These are numerical regression checks.

**Independent review.** The independent fluid solution matches density and velocity across the corners of the ramp. The density derivative jumps by the spatial-volume drive. The imposed metric does not implement a localized conserved source. [Derivation and qualifications](../reviews/2026-12-10-transfer/static-and-retarded-local-clock.md)
