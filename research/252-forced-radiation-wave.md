# What radiation travels with a short dark sound wave?

**LV2/D42.** The finite-angle calculation in [note 171](171-restricted-finite-angle.md) freezes radiation and the metric. Before interpreting its scalar contact in the coupled theory, test whether a short incoming dark wave can consistently have zero radiation response. Require its *accompanying* perturbation to solve both radiation conservation and the gravitational constraints. Compare with four-dimensional Einstein gravity with the same waves and with radiation allowed an independent incoming acoustic mode. A leading radiation density comparable to the dark density on this branch would invalidate the approximation already at linear order. This check addresses one condition for using the external states of the four-point calculation.

## Forced acoustic mode

Choose conformal Newtonian gauge on flat FLRW, with line element a²[−(1+2Ψ)dη²+(1−2Φ)d𝐱²]. Matter time obeys dτ=a dη on the background. Work to first order at positive comoving wavenumber k; a homogeneous change of the global multiplier carries no such Fourier component. Take a minimally coupled barotropic perfect radiation fluid and a shear-free rolling dark perturbation, without a collisionless component. This sets Ψ=Φ. In units c=1 let θᵣ be the velocity divergence with the convention δᵣ′=−4θᵣ/3+4Φ′, θᵣ′=k²(δᵣ/4+Ψ), primes denoting conformal-time derivatives. Combining these equations for the uniform-radiation-density curvature ζᵣ=δᵣ/4−Φ gives

    ζᵣ″+(k²/3)ζᵣ=−k²(Φ+Ψ)/3.

This exact linear perfect-fluid identity also holds when an external source produces different Bardeen potentials. The rest of the calculation sets them equal. [Ma and Bertschinger, equations 23 and 30](https://arxiv.org/abs/astro-ph/9506072)

On the high-frequency dark branch let the phase have conformal frequency ω=c_d k to leading order, with c_d²=1/(1+x), x=ra⁶. Work at x≪1 far from c_d²=1/3, and k≫ℋ=aH. Take slowly varying background and wave amplitude, with derivatives on the expansion scale. One can equivalently use a local Fourier component of a broad packet with wavelength ≪ envelope size ≪ Hubble length in physical units; envelope errors then also scale with wavelength divided by envelope size. Specify the forced component with no freely incoming radiation acoustic wave. Inverting its nonresonant principal symbol gives

    ζᵣ/Φ = (2/3)/(c_d²−1/3),
    δᵣ/Φ = 4(c_d²+1/3)/(c_d²−1/3).

These are leading complex amplitude ratios. For a slowly varying plane mode and a fixed speed gap, the relative error is O(ℋ/k). At x→0 they approach 1 and 8 respectively. Zero Newtonian-gauge radiation density is inconsistent with this pure branch at leading nonzero order. Specifying zero radiation displacement and velocity at a finite starting time instead adds a free acoustic transient. Arbitrarily prepared radiation need not obey either ratio.

## Radiation in the gravitational constraint

Use the gauge-invariant comoving source for each species, Δρⱼ=ρⱼδⱼ+3ℋ(ρⱼ+pⱼ)θⱼ/k². The Hamiltonian and momentum constraints combine to give k²Φ=−a²(Δρ_d+Δρᵣ)/(2M²) for reduced Planck mass M. Radiation conservation gives θᵣ=−3ζᵣ′, so the velocity correction to ρᵣδᵣ is relatively O(ℋ/k) on this branch. Let C=4(c_d²+1/3)/(c_d²−1/3) and Ωᵣ=a²ρᵣ/(3M²ℋ²). The radiation fraction of the gravitational source is therefore

    Δρᵣ/(Δρ_d+Δρᵣ) = −(3/2) C Ωᵣ (ℋ/k)² [1+O(ℋ/k)].

The sign represents opposition to the dark comoving density at the dark wave frequency. At x≪1 in radiation domination, the ratio to the dark density itself has leading term −12Ωᵣ(ℋ/k)² with relative corrections O(x)+O(ℋ/k). For the ideal Fourier component at E/H=10⁴ from note 171, ℋ/k=c_d H/E gives about −1.2×10⁻⁷ for Ωᵣ≈1. This is a calculated fraction of the comoving density source in a normalized mode. It is independent of its linear amplitude and does not bound the radiation contribution to a nonlinear action.

There is also a kinematic reason to keep the acoustic Green function in a nonlinear calculation. In a frozen patch take two dark components of wavenumber magnitudes k₁,k₂ and mutual angle θ. Their difference phase has frequency c_d(k₁−k₂) and squared wavenumber k₁²+k₂²−2k₁k₂ cos θ. At c_d=1, k₁=2k₂ and cos θ=1/2 this lies exactly on the radiation sound cone. The solution angle varies continuously for c_d near one. An equal-energy nonforward difference has zero frequency and lies off that cone. This example concerns kinematics of possible sources. A matrix element, its tensor structure, coherence duration, and any secular response require the second-order constraints and actual source numerator.

**Assessment.** The fixed-metric scalar approximation misses a forced radiation component whose contribution to the linear comoving gravitational source is parametrically small under the stated assumptions. The conditional derivation uses established radiation dynamics and applies equally to GR with the same stress and sound branch. Empirical viability and predictive superiority over ΛCDM receive no new evidence. No scale or clock law is derived. The early scattering cutoff remains open. The next test is the on-shell acoustic forcing by a pair of unequal dark waves, including both second-order potentials, radiation quadratic terms and boundary data at fixed winding. The [independent Einstein-constraint check](../reviews/2026-12-09-transfer/r-symmetry-and-radiation.md) confirms the coefficient and sign. The equal-energy finite-angle scattering decision remains open even if an unequal-energy radiative channel exists.
