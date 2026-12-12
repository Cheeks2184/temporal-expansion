# Independent review of the four-site clock test

**LV2/P1 and P4 · GPT-6.3 Astra, high.** I checked [705](../../research/705-clock-quartet-uncertainty.md) at `5f6296f9aa293edb9f239684d3b443132b7e61ff` against the [protocol](../../predictions/clock-quartet-uncertainty.md) at `bacef2b`. **Accept as a conditional proved-math supporting corollary.** A surviving global kinetic term, a radiation momentum in the rate or a need to couple incompatible measurements probabilistically would undermine the argument. I found none in the specified linear canonical theory. The distinction between the projected clock and the full clock is essential.

## Compact reduction and Einstein constraints

Write the augmented dark action in a regular increasing clock chart as ∫dφ λ(φ) B(φ), where B is the spatial integral of the dynamical density minus the fixed reference volume. The local determinant equation can absorb its mean-free source s by a label displacement proportional to ∇Δ⁻¹s on the torus, with the background Jacobian included in the normalization. This works for a perturbed metric too. Only the integrated equation remains. For two nonzero-mode variations the mixed Hessian contains

    λ₀ δ₁₂B + δ₁λ δ₂B + δ₂λ δ₁B + B₀ δ₁₂λ.

The last three terms vanish by zero linear means and B₀=0. [170](../../research/170-restricted-charge-variance.md)'s fixed-charge formula also gives δλ=0 at fixed φ. In particular opposite momenta **can** source a second-order mean. Dropping that mean from δ₁₂B would be wrong. Its contribution with λ₀ is already in the fixed-function action. Corrections to the path multiply the stationary first variation of the whole augmented action with the stated endpoint convention. For the reference term, λ₀(φ)dφ∧Ω = d(F(φ)Ω) with F′=λ₀ and Ω the closed pulled-back spatial volume form. The primitive uses the single-valued time coordinate even when the labels wind. The endpoint variation has zero exterior derivative on field space. This establishes the nonzero-mode symplectic comparison without assuming a local nonlinear multiplier or integrability of every tangent to a globally constrained history.

Using [699](../../research/699-clock-quartet-launch.md)'s dq=√T dψ, the homogeneous pressure is −T√(1−v²/T), v=nq, T=ρ⋆/(1+x). Two velocity derivatives at v=μ give Z=(1+x)³ᐟ². Independently the displacement coefficient in [530](../../research/530-expanding-clock-hessian.md) divided by μ² gives (ρ+p)/(cₛ²μ²)=Z with cₛ²=1/(1+x). Note that 530 calls cₛ² itself x. For radiation the corresponding derivatives of C vᵣ⁴/4 are C vᵣ³ and 3C vᵣ²>0.

In flat gauge take N=1+α, Nᵢ=∂ᵢβ. After spatial integration by parts the shift multiplies

    a Δβ [Σ Pᵢ,ᵥ δφᵢ − 2M²Hα]

in the quadratic action, up to the placement of the spatial integral. The integrated pure shift square vanishes mode by mode. For k≠0 and H≠0 this fixes α from coordinates alone. The lapse equation determines Δβ, which can depend on velocities but drops out when its coefficient vanishes. The velocity squares left are a³[Z δq̇² + 3C ṙ² δṙ²]/2. A term proportional to α δq̇ can shift the dark momentum by radiation **coordinates** only. This also explains why attempting to infer kinetic mixing from the Hamiltonian constraint alone fails.

## Radiation slicing and mode algebra

Under a time shift τ, δq, δr and α change by −μτ, −ṙτ and −τ̇. The scalar δq̇−μα changes by −μ̇τ. Putting τ=δr/ṙ therefore gives 705's rate u and relative field s=δq−μτ. The τ̇ terms cancel. Differentiating s alone as if the radiation lapse were zero would introduce a spurious radiation momentum. The radiation tilt times a spatial perturbation is second order, as is a frame correction acting on the first-order gradient. Thus G=∇s at a=1 and only the dark momentum in u brackets with s.

Take four positive-axial vectors from [401](../../research/401-early-tensor-exchange.md), with k₀=E/√2 in 699's **spatial** convention. The average-normalized basis √2 cos, √2 sin gives

    [u(X),s(Y)] = −2i Σⱼ cos(kⱼ·(Y−X))/(L³ Z).

The Y derivative vanishes at coincidence. At Y−X=L e₃/4 the axial derivative gives +8i k₀/(L³ Z)=i E⁴/(4π³ Z). This uses both quadratures even though the classical incident data used cosines. Here E is a wave number, without a sound-speed factor. Shrinking L at fixed local densities changes W and Q proportionally to L³. The bound would change for four modes embedded in a larger fixed box.

## Probability and numerical check

The coincident linear quadratures commute in the Weyl sense. At the half-period translate the same joint spectral variables enter with opposite signs. The intersection of the two success sets is exactly |u|+|G|<μ, of probability at least 2p−1 in the common state. Apply this first to bound the u interval at site zero, then to bound the G₃ interval at the quarter site using its own opposite. This requires neither a translation-invariant state nor a joint event across the two pairs.

The two selected variables span a nondegenerate symplectic plane. A canonical basis extension isolates it, leaving the identity on all spectators. On that plane the squared norm of the restricted Fourier kernel in L² is (2μ)²/(2πc). Bound the operator norm there before tensoring with the identity. The projection sum bound then gives 4p−2 ≤ 1+√(2μ²/(πc)), hence the coefficient π/√2 in 705. Mixtures, correlations and unrestricted tails do not evade this step.

With the [rounded inputs](../../predictions/clock-quartet-benchmark.md) I independently evaluated √(ρ⋆x)/(H²(1+x)¹ᐟ⁴)=2.93636669391026 using single-thread Python decimal arithmetic. At h=6 the upper bound is about .931194, decreasing as h grows toward the asymptote .75. At h=10⁶ the excess over .75 is below 6.524×10⁻¹². Even replacing the ratio by 3 gives less than .99 at h=6. This is a sufficient failure test, with no claim of sharpness or attainability below that scale.

## Prior art, relevance and limits

The literature search found the [local k-essence reconstruction of Barvinsky, Kolganov and Vikman](https://arxiv.org/abs/2011.06521) and [Nesterov's spatial average](https://arxiv.org/html/2505.13548v1). For independent kinetic invariants [Cai and Xia, equations 18–20](https://arxiv.org/pdf/0904.0062) give a closer ADM precedent than a common kinetic invariant. [Miyadera and Imai](https://arxiv.org/abs/0707.4450) give the projection inequality used in [640](../../research/640-clock-resolution-global.md). I found no matching four-site application. The useful step is that the axial half-period symmetry removes 640's extra all-positive grid requirement while retaining Einstein and radiation constraints.

As a scope check, take a classical zero-gradient launch with rate μ[(1+cos θ)²+ε]/(3/2+ε), θ one retained phase and 0<ε<1/2. It is positive everywhere with mean μ. Keeping the mean and quartet drops the second harmonic and gives a negative rate at θ=π. This is a filter counterexample alone. The registered failure cannot be promoted to failure of the full clock. Spatial registration, the fixed homogeneous rate and the linear phase space before any nonlinear translation quotient are real assumptions. Neither a quantum reference apparatus nor control of large fluctuations by the quadratic action follows.

* **Empirical viability remains open.** The .99 preparation criterion fails in this finite model. No thermal population, measured clock reliability or likelihood relative to flat ΛCDM was tested. The classical derivative in 703 survives.
* **Predictive superiority is absent here.** GR with the matched scalar, same background, radiation, canonical prescription and filter gives the identical bound. Flat ΛCDM alone has no such dark quadrature. No held-out prediction was scored.
* **Explanatory superiority is unsupported by this test.** The compact theory supplies the volume rule, reference fields, winding, charge and calibration. The local comparator needs the reconstructed function. Given the same Hessian and preparation, canonical uncertainty and the chosen modes suffice on either side. Neither the dark scales nor the demand for a reliable clock at this resolution is derived.
