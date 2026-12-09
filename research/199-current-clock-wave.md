# 199. Does the populated current clock admit a growing wave with a mobile carrier?

**LV2 and the new LV1 construction.** A negative density Hessian suggests an energetic instability of the material clock. A homogeneous, unoccupied clock can nevertheless have stable waves. The [registered test](../predictions/current-clock-wave.md) at d06e7dd asks whether a finite-occupation solution of the actual field and carrier equations grows from cycle to cycle at fixed wavelength. Its baseline is the same local system with zero occupation or zero wave number. This is a classical flat-space model test without gravity, cosmological expansion or observational data.

Use the second variation derived by the [independent referee of note 197](../reviews/2026-12-09-transfer/current-clock.md). The unperturbed local oscillator is u₀=A cos(ωτ), v₀=−A Bω sin(ωτ)/(m²−ω²), with ω the lower frequency. Its cycle-averaged energy sets A. For a cosine field pair U,W and a sine longitudinal carrier displacement ξ of physical wave number p, the equations are

    Ü = −(Ω²+p²)U − BẆ + Bp v̇₀ ξ,
    Ẅ = −(m²+p²)W + B U̇ − Bp u̇₀ ξ,
    ξ̈ = −c_f²p² ξ + (Bp/h)(v̇₀ U−u̇₀ W).

Here h is the carrier enthalpy density, c_f its unperturbed sound speed, and B the current coupling at the chosen uniform density. The velocities in the last terms are those of the background orbit. Real time-dependent coefficients have a common period 2π/ω. Propagating the identity matrix for one period maps initial perturbations to final perturbations. An eigenvalue of that matrix outside the unit circle gives exponential amplification under repeated periods of this same background. The [replay](../experiments/current_clock_wave.py) includes the velocity-to-canonical-momentum change and checks the symplectic form and reciprocal eigenvalue pairs.

| Clock energy / carrier enthalpy | p/ω=0 | 0.05 | 0.10 | 0.20 |
| --- | ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 0 | 0 |
| 0.02 | 0 | 0.026805 | 0.051869 | 0.088604 |
| 0.20 | 0 | 0.083084 | 0.165631 | 0.326974 |

Entries are log spectral radius per clock period. The six occupied nonzero-wave-number entries exceed the registered threshold of 0.001. Controls vanish to the displayed precision. The largest absolute change between 1024 and 2048 steps per cycle was below 6.2×10⁻¹⁰ and shifting the clock phase by one quarter period changed the result by less than 2.1×10⁻¹⁴. At the refined step the determinant, symplectic and pair errors were below 7×10⁻⁹. The fastest registered example grows in amplitude by a factor of about 1.39 each period, or by one e-fold in about 3.06 periods. The weakest takes about 37.3 periods per e-fold. Positive sound speed of the carrier and real fixed-current oscillator frequencies do not suffice for stability of this populated state.

**Decision.** The claimed stability of this minimal material at the six preparations would fail this computed linear test. The result limits the [current-clock mechanism](197-current-clock.md); it does not test the original constrained cosmology, all carrier preparations or the finite-gap spin theory. For cosmological application one must identify the physical pinning, occupied mode, carrier equation of state, wavelengths, expansion rate, coherence time and nonlinear outcome. The registered example has c_f²=1/3 and Ω/m=1/4. No measured baryonic or dark carrier has been assigned those values. GR with the same interacting material gives the same instability. The local calculation contributes a domain restriction and leaves empirical and explanatory superiority over ΛCDM open.

A [fresh referee](../reviews/2026-12-09-transfer/current-clock-wave.md) independently obtained the six growing multipliers with a fourth-order symplectic integrator. At the referee's suggestion the archived replay now asserts the accepted occupied-case threshold, in addition to its numerical checks and controls.
