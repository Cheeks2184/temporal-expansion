# 450. A material clock in a gravitating collisionless radiation bath

**LV2/P2.** The [ideal-radiation estimate](443-adiabatic-clock-margin.md) leaves anisotropic stress open. In the leading radiation-dominated test-material limit, a regular adiabatic mode with **any** massless free-streaming fraction obeys |I|<0.140 (kη)² |Ψᵢ| for 0<kη≤1. Here I is density on the calibrated material clock slice in units of the background dark enthalpy. This extends the radiation content of the bound while narrowing its dark-abundance domain. The [registration](../predictions/collisionless-clock-margin.md) asks for a uniform coefficient below 0.4. [Einstein and kinetic conventions](https://arxiv.org/abs/astro-ph/9506072) · [Gravitating radiation with free streaming](https://arxiv.org/abs/astro-ph/0310198v3)

## Regular mode and the clock reading

Use the flat Newtonian-gauge line element a²[−(1+2Ψ)dη²+(1−2Φ)d𝐱²]. Let t=kη for a nonzero harmonic, S=Φ−Ψ and f the constant fraction of total radiation in a collisionless species. The remaining radiation is an ideal fluid. Work in conformal radiation time with ℋη=1. Keep the enthalpy-normalized clock equations of note 443 in the leading limit R,x→0, so the dark background supplies negligible gravity and its rest sound speed tends to one. This procedure takes the limit of an observable defined on a rolling branch. The clock of an exactly vacuum component would have no such enthalpy-normalized observable.

Write Fₗ for the massless brightness multipoles with σ=F₂/2. Define D₀=F₀−4Φ and Dₗ=Fₗ for ℓ≥1. The traceless Einstein constraint gives S=3fD₂/t². The pressure trace combined with the energy constraint gives Φₜₜ+4Φₜ/t+Φ/3=Sₜ/t−S/3. The collisionless hierarchy is

    ∂ₜDₗ = [ℓDₗ₋₁−(ℓ+1)Dₗ₊₁]/(2ℓ+1) + (4/3)(2Φ−S) δₗ₁.

The photon monopole and dipole obey the same equations with zero quadrupole. Normalize Ψᵢ=1. The regular adiabatic state has both initial densities −2 and only an isotropic initial brightness. The first dipole is (2/3)t and the quadrupole is (2/15)t². Thus S₀=2f/5 and Φ₀=1+2f/5. This excludes independent velocity or angular isocurvature data. For the clock let v=ℋθ_d/k² and y=δρ_d/(ρ_d+p_d)+4v. The reading on its rest slice is I=y−v. Energy and momentum conservation give

    t ∂ₜv = −3v+y+Ψ,      t ∂ₜy = −8y−t²v+4Ψ+3t ∂ₜΦ.

Both initial values are 1/2. This choice removes the singular independent homogeneous clock solutions.

## Coefficients without angular truncation

Subscripts n below denote ordinary Taylor powers of t. Scalar potentials and the clock have only even powers. At each even n≥2 the previously evolved D moments determine

    aₙ = 3f/[5(n+1)(n+2)],       gₙ = (Φₙ₋₂+Sₙ₋₂)/(3n),
    bₙ = (2/3)D₀,ₙ − (4/3+9/7)D₂,ₙ + (12/7)D₄,ₙ,
    [1+(8/3)aₙ(1−2/(n+3))] Sₙ = aₙ [bₙ−16gₙ/(3(n+3))],
    Φₙ = (Sₙ−gₙ)/(n+3).

Indeed the trace fixes (n+3)Φₙ=Sₙ−gₙ. Advancing the quadrupole twice through its dipole and octupole gives Sₙ=aₙ[bₙ+(16/3)Φₙ−(8/3)Sₙ]. The displayed denominator is at least one. The kinetic recurrence raises angular order by at most one per Taylor power, so ℓ>n has zero coefficient at order n. No hierarchy closure is imposed. Now (n+8)yₙ=−vₙ₋₂+4Ψₙ+3nΦₙ and (n+3)vₙ=yₙ+Ψₙ. Combining these with the trace cancels the same-order slip from the rest reading:

    Iₙ = −[(n+2)vₙ₋₂ + Φₙ₋₂ + Sₙ₋₂]/[(n+3)(n+8)].
    I₂ = −3/50 − 2f/125.

A constant early metric slip therefore leaves the normalized zero-gradient rest density zero but changes the first physical gradient correction.

## Uniform tail through t=1

For even n set Mₙ=max(supₗ|Dₗ,ₙ|, |Sₙ|, |Φₙ|, |vₙ|, |yₙ|). At n=2 the two nonzero kinetic coefficients are D₀,₂=−1/3 and D₂,₂=2/15. With |g₂|≤0.3 and b₂=−4/7 the equations give |S₂|<0.045, |Φ₂|<0.070, |y₂|<0.14 and |v₂|<0.052. Hence M₂=1/3 for every f.

For even n≥4, write M=Mₙ₋₂. Each streaming row has absolute coefficient sum one and one of the two successive steps has zero metric source. Thus supₗ|Dₗ,ₙ|≤5M/[n(n−1)]≤5M/12. The absolute coefficients in bₙ sum to five. With aₙ≤0.02, |gₙ|≤M/6 and n+3≥7, the slip recurrence gives |Sₙ|<0.045M. Then |Φₙ|≤(0.045+1/6)M/(n+3). In the y equation use (4+3n)/(n+3)<3 to obtain |yₙ|<0.152M, hence |vₙ|<0.033M. In particular Mₙ≤Mₙ₋₂/2. The odd kinetic steps inherit absolute convergence from the even ones. Polynomial factors from derivatives or counting angular moments leave the series convergent through t=1. The recurrences construct the analytic growing solution with the specified data.

At every n≥4 the rest coefficient is bounded by [(n+4)/((n+3)(n+8))]Mₙ₋₂≤(8/84)Mₙ₋₂. Since tⁿ≤t² and Σₙ₌₄,₆,…Mₙ₋₂≤2/3, the full normalized bound is (0.076+16/252)t²<0.140t². At t=0 the reading vanishes. The same inequality for a complex Fourier amplitude follows by linearity. For three synthetic cosines of temporal potential amplitude 5×10⁻⁵, the sum is bounded by 2.1×10⁻⁵ through their common radiation interval. The fixed-charge material completion of note 443 then has centered label amplitude ≤4.2×10⁻⁵ relative to the corresponding homogeneous leaf, conditional on using that specified completion. This last implication supplies no spacetime evolution of a nonlinear leaf.

**Reproduction.** Run `python3 -m experiments.collisionless_clock_margin` for [exact rational coefficient checks](../experiments/collisionless_clock_margin.py). At f=0, 0.41 and 1, independently evolving the photon moments satisfies both Hamiltonian and momentum constraints coefficient by coefficient through order 32. The endpoint sums give −0.0579654552, −0.0640940987 and −0.0729139275. The ideal leading coefficient is −3/50. The uniform remainder argument covers the continuum of f; the rational checks are computational regressions.

**Judgments.** Conditional analytic derivation and computed control, supporting, corollary, pending independent review. The domain includes radiation shear feedback with two distinct potentials at leading dark abundance. It still needs a finite-R,x remainder, allowed entropy preparations and nonlinear evolution to extend the physical validity gate. No observational comparison or predictive ranking follows. Equal-input GR with the same material, state and radiation obeys the same constraint and clock equations. Pure ΛCDM has no material clock. Next bound the remainder when the dark stress sources the metric again while preserving collisionless shear, or propagate a specified full constrained nonlinear preparation.

[Independent scientific review at a830469](../reviews/2026-12-10-transfer/collisionless-margin-and-act-budgets.md). The characteristic solution and continuum clock bound reproduce on the declared leading branch.
