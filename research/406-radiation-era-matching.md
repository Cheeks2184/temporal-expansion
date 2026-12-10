# 406. Can a finite-start dark displacement grow relative to the rolling solution at horizon entry?

**LV2/P1.** Compare two infinitesimal dark preparations on the same prescribed radiation geometry. Allow independent field and normal-velocity differences on a finite initial slice. Ask whether a negative dark mass squared permits the difference to grow relative to the background excursion, enthalpy or clock gradient on the way through horizon entry. A growing normalized homogeneous solution or an unbounded transfer at kη≈1 would obstruct this matching strategy. This analytic comparison uses no parameter scan or observational data. The earlier [finite-surface angular calculation](121-primary-entropy.md) instead transported specified fluid initial offsets at a fitted point into CMB spectra.

### Linear problem on a common radiation background

Use a flat radiation era with a∝η, ℋ=1/η, H=ℋ/a, natural units, fixed increasing branch, and k a comoving wave number. The reference leading small-x solution of [note 165](165-restricted-early-interactions.md) has excursion D=q−q⋆=B a⁵/5, v=dq/dτ=5HD=√F, V'=−6Hv and V''=−6H². Use the unit-kinetic field of the canonical control, or the leading reconstructed scalar at fixed radiation history. The following statements are exact for that *leading equation*. The omitted finite-x kinetic, gradient and mass corrections and gravitational response still require bounds in the full theory.

Let Q be the difference of two field perturbations referred to the same radiation slicing. With identical externally prescribed radiation and metric perturbations the common linear metric forcing subtracts. Equivalently the uniform-radiation field perturbation is δq−(q'/ρᵣ')δρᵣ, invariant under a linear time shift. Comparing equal external inputs makes its difference Q. In the full gravitational theory the metric responds to stress and equality of the external histories is an approximation. On the specified background each Fourier mode obeys

    Q'' + (2/η)Q' + (k²−6/η²)Q = 0.

Primes are conformal-time derivatives. Let L=η/ηᵢ=a/aᵢ, u=Q/D, and w=L³u=Q/(DᵢL²). Substitution removes the negative mass exactly:

    w'' + (6/η)w' + k²w = 0.

The unnormalized k=0 solutions Q∝η² and Q∝η⁻³ are useful controls. Both can grow relative to the background toward the past. For forward propagation on a finite interval, a conclusion about Q alone misses the physical normalization.

### Two bounds uniform through kη=1

Write a subscript N for d/d ln a. At launch wᵢ=uᵢ and ηᵢw'ᵢ=u_{N,i}+3uᵢ≡b. The energy |w'|²+k²|w|² has derivative −12|w'|²/η. Therefore the solution launched from displacement with zero w' has magnitude at most |uᵢ| for k>0, and is constant at k=0. To bound the independent velocity solution uniformly down to k=0, denote its Green function by G(η,s), with G(s,s)=0 and ∂ηG(s,s)=1. Put Y=(η/s)³G. Its retarded integral equation is

    Y(η)= sin[k(η−s)]/k + ∫ₛ^η sin[k(η−t)]/k · (6/t²)Y(t) dt.

On each finite interval s>0 bound each iterated integral by replacing the sine kernel with its k=0 limit η−t. Absolute convergence follows from the bounded Volterra kernel on that interval. The positive k=0 iterations sum to the exact zero-wave-number solution. Undoing the rescaling gives |G(η,s)|≤(s/5)[1−(s/η)⁵]. This comparison remains valid across sound-horizon entry. Define B₀=√(|b|²+(kηᵢ)²|uᵢ|²). The result for arbitrary complex launch data is

    |u| ≤ L⁻³ [|uᵢ| + (1−L⁻⁵)|b|/5],
    √(|u_N+3u|² + (kη)²|u|²) ≤ L⁻² B₀.

The first inequality retains the exact k=0 velocity response. The second follows from the dissipating energy, including the physical spatial gradient. A larger initial gradient increases B₀. A k-independent bound on initial displacement and velocity alone would not bound stress on arbitrarily short wavelengths. The k=0 mode is a mathematical endpoint control; changing the homogeneous rolling charge can be prohibited in a fixed compact sector.

### Stress, validity and the next physical test

At the same ordinary-radiation time, per unit initial perturbation amplitude, the leading scalar stress differences at prescribed metric are

    δρ/F = (u_N−u)/5,    δp/F = (u_N+11u)/5,
    |δT₀ᵢ|/F (spatial momentum magnitude in an orthonormal frame) = kη |u|/5.

These follow directly from δρ,δp=v δq̇ ± V'Q and the background identities above. Thus |δρ|/F≤(L⁻²B₀+4|u|)/5 and |δp|/F≤(L⁻²B₀+8|u|)/5. This bounds the normalized differences of two matched preparations; F itself grows as a⁶. A bound on the fractional dark stress is not yet a bound on a Weyl potential, an abundance or a sky spectrum.

There is a concrete way to test the neglected terms. If the equation for Q acquires a difference source S(η), with units of field per conformal-time squared, then the additional |u| is bounded by

    L⁻³ ∫ᵢ^η (s/5)[1−(s/η)⁵] |S(s)|/[Dᵢ(s/ηᵢ)²] ds.

A finite-x change in the differential operator can be placed on the right only with the true field and derivatives there. Evaluate this integral for the metric source on a compensated uniform-radiation initial slice, enforce the Einstein constraints, and bound its feedback using the same k band and thermal matching surface in both runs. Radiation changes the metric at long wavelength; simply substituting a subhorizon Poisson law there could introduce a spurious singular bound. A nondecaying driven difference or a constraint-incompatible preparation would defeat transfer of the present estimate. Modes entering a nonlinear or quantum-uncertain regime lie outside this linear calculation.

**Judgments.** Empirical thermal and CMB viability stay open. This is a conditional propagator bound with no observed or withheld target. GR with a canonical scalar reconstructed from the same rolling stress inherits the same leading mass and the same bound. The initial displacement, velocity, scale factor, radiation history and two dark scales are supplied. No explanatory saving or comparative predictive advantage follows. Relevance supporting. Earlier literature treats dark-fluid initial-data attractors and the need for a full Einstein–species system; the finite-start bound above uses the specific κ=2 reconstructed mass. [Ballesteros and Lesgourgues](https://arxiv.org/abs/1004.5509v3) · [Doran et al.](https://arxiv.org/abs/astro-ph/0304212)

[Independent proof check, constraints and finite-density counterexample](../reviews/2026-12-09-transfer/finite-start-compensated-transfer.md)
