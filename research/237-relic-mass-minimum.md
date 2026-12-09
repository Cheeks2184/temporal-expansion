# Can a relic population set the scale through its changing mass?

**LV1/D47–D49.** Fardon, Nelson and Weiner propose that the cosmological abundance of a relic sets the equilibrium of a field controlling its mass. Compare this mechanism with the restricted rolling source. First grant a zero-momentum population. Then restore its conserved distribution and ask whether the same proper-time stress can persist on a smooth late branch. Give the GR reference the identical relic with constant mass, so that positive thermal stress common to both accounts is included once. This is an exact background test in the adiabatic, algebraic minimum approximation. [Mass-varying neutrinos](https://arxiv.org/abs/astro-ph/0309800v2) · [Prior analysis of adiabatic stability](https://arxiv.org/abs/astro-ph/0506663v1)

### A constructive cold control

Set ℏ=c=1, n=n₀/a³ the proper particle density for dimensionless a, and m_b≥0 the constant reference mass. In terms of n the restricted excess energy can be written E(n)=S n/√(n²+nₜ²) with S a density and nₜ a number density. Define mₛ=S/nₜ. A cold gas with scalar potential U and mass m at a stationary value of its scalar has total density U+nm and pressure −U. Differentiating the stationary energy gives its slope m. Matching the excess over the reference therefore requires m=m_b+E′(n)=m_b+mₛ[1+(n/nₜ)²]^(−3/2). The potential along that solution is U=E−nE′.

One explicit action realizes that entire homogeneous cold curve in the algebraic limit. In the particle worldline action use −∫m(θ)ds and include −∫√−g U(θ) in the metric action. On the scalar interval 0<θ<π/2 set

    m(θ) = m_b + mₛ cos³θ,        U(θ) = S sin³θ.

At positive n the total energy derivative is 3sinθ cosθ (S sinθ−nmₛ cosθ). It changes from negative to positive at tanθ=n/nₜ. The interior critical point is a strict minimum. Substitution gives exactly nm_b+E(n), and the pressure there is nE′−E. This construction was obtained by inverting the target. The cubic functions do not follow from the relic mechanism. An independently measured mass difference and relic abundance could identify the dilute dust coefficient n₀mₛ. S and the transition relative to n₀ still require physical input. A nonrelativistic rest-mass phase measures m; its excess normalized by mₛ is the *cube* of the target normalized rate. A separate physical readout is needed. The relaxed cold excess has adiabatic pressure derivative nE″/E′=−3n²/(n²+nₜ²). This does not reproduce the positive dark sound cone of the calibrated action. Stability of a local scalar minimum at fixed n tests a different variation from a density perturbation.

### The finite-momentum test

For one homogeneous collisionless species let q≥0 denote the magnitude of conserved comoving momentum. Normalize a fixed isotropic number measure to one, including all spin and momentum weights in n₀ and the measure. Assume finite fourth moment and ⟨q²⟩>0. For p=q/a and ε=√(p²+m²), the particle density and enthalpy are n⟨ε⟩ and n h(a,m), where h=⟨ε+p²/(3ε)⟩. These follow from the worldline action or isotropic kinetic stress. A massless zero-momentum contribution is defined by continuity. The potential contributes zero enthalpy. At each fixed a the enthalpy per particle increases strictly with positive m, since its derivative is ⟨(m/ε)(1−p²/(3ε²))⟩.

Every smoothly followed strict minimum with positive scalar Hessian K of U(θ)+n⟨ε⟩ obeys a sign constraint wherever m>0. Using a prime for d/d ln a and differentiating the stationarity equation gives

    m′ = −(m_θ)² K⁻¹ ∂_{ln a}[n⟨m/ε⟩] at fixed m,
    ∂_{ln a}[n⟨m/ε⟩] = n⟨(m/ε)(−3+p²/ε²)⟩ < 0.

Consequently m cannot decrease on this branch. This allows m_θ=0. The derivation holds also with several algebraic scalars controlling a *single* particle mass if the scalar factor (m_θ)²/K is replaced by the nonnegative quadratic form in the inverse Hessian.

To match the target excess at all sufficiently large a one must have

    h(a,m(a)) − h(a,m_b) = E′(n) = mₛ[1+(n/nₜ)²]^(−3/2).

Since m ≤ h(a,m) ≤ m+4⟨q⟩/(3a) uniformly for m≥0, this requires m(a)→m∞=m_b+mₛ. Monotonicity then requires m≤m∞. Test the largest admissible enthalpy by substituting m∞. For fixed positive mass, expansion under the integral gives h(a,m)=m+5⟨q²⟩/(6ma²)+O(a⁻⁴); the fourth moment bounds the remainder by Taylor's inequality. If m_b>0, the left side at m∞ is

    mₛ − [5⟨q²⟩/6](1/m_b−1/m∞)a⁻² + O(a⁻⁴).

If m_b=0 it is mₛ−4⟨q⟩/(3a)+O(a⁻²). In either case the strictly positive deficit eventually exceeds the target deficit, which is only O(a⁻⁶). Even at m∞ there is insufficient excess enthalpy. A matching mass would have to approach its limit from above. This excludes exact matching on an entire late tail of a smooth stable minimum, including a massless reference gas and arbitrary fixed positive reference masses. The failure can be arbitrarily small as the momentum dispersion tends to zero. A finite observed interval need not contain it.

**Scope and costs.** Both descriptions have ordinary gravity, the same distribution and spectator histories, and fixed matter clocks. The proposed mechanism adds the scalar, the mass coupling, the scalar potential, state selection and any scalar kinetic normalization needed for a dynamical realization. The stationary approximation neglects kinetic stress and requires control of tracking errors for a propagating field. Multiple species with different mass couplings, time-dependent occupation, or nonadiabatic kinetic stress change the equations above. A potential offset is an independent gravitating constant. No observed or withheld score was computed. The cold example is an explicit reconstruction in equal-input GR. It gives a finite-density target for microscopic derivation, while its warm obstruction limits this route to a physical scale. The [independent review](../reviews/2026-12-09-transfer/relic-minimum-and-curvature-limit.md) constructs an exact warm fit on every preassigned compact scale-factor interval with sufficiently small shell momentum and a reconstructed potential. Thus the tail obstruction alone supplies no exclusion on an observed interval.
