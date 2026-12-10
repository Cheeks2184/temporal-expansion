# 425. The first tidal response of a rolling component to conserved dust

**LV2/P3.** Can the dark pressure prevent *all* tidal response to initially stationary matter when the geometry also evolves? The [test](../predictions/conserved-local-tide.md) fixes the preparation, the proper time standard and an ordinary-source calibration. It replaces the externally imposed well in [note 422](422-retarded-local-clock.md) with separately conserved, freely falling dust. Work to first order in source amplitude on a spatially flat expanding dust-plus-dark torus. Use the base action, minimal matter coupling, zero anisotropic stress, fixed positive dark charge and winding and a finite regular slice with ρ_d+p_d>0. Radiation, matching operators, decaying external tides and primordial growing-mode conditions are omitted. There is no prescribed source turn-on.

## Constraint-compatible initial data

Use conformal time η, ℋ=a′/a, Bardeen potentials Ψ=Φ in longitudinal gauge, and comoving Fourier wavenumber k>0. The metric is a²[−(1+2Φ)dη²+(1−2Φ)d𝐱²]. Set both velocity divergences to zero and the initial dark density contrast to zero on that slice. The dust density sets the potential through the Einstein energy constraint and the momentum constraint gives Φ′=−ℋΦ. For example choose a smooth spherically symmetric bump function F supported inside a ball smaller than half the period, and initial dust density perturbation proportional to ∇²F. Its integral vanishes and the potential is proportional to F up to its spatial mean. The compensating shell and any constant background subtraction are part of the preparation. The source amplitude is small relative to the mean dust density. These are Cauchy data for free dust, so a growing astrophysical mass or an agent creating such data in real time requires a different history.

The initial dark-clock phase and its peculiar velocity may be spatially uniform. To keep its rest density uniform set the proper clock-rate perturbation to zero by adjusting the longitudinal-coordinate rate by the lapse perturbation. The initial reference label density can then be uniform per proper volume. Its coordinate Jacobian varies by −3Φ, a zero-mean divergence with a periodic longitudinal lift on the torus. The linearized shift-charge perturbation integrates to zero. In subsequent linear evolution the nonzero modes stay nonzero in wavenumber and the regular label lift on each clock slice only needs this zero mode removed. This fixes the finite-mode content as well as the global sector. The initial pressure force vanishes for the aligned dark rest frame.

## Density and metric at early proper times

Let u_i=θ_i/k², d=δρ_d/(ρ_d+p_d), D=d+3ℋu_d. The dust-comoving source is S_m=ρ_m(δ_m+3ℋu_m); it measures the density perturbation on the hypersurfaces orthogonal to the freely falling irrotational dust. With c²=−w and c_a²=p′/ρ′=3w, dark energy conservation and Euler evolution give

    d′ = −k²u_d + 3Φ′ − 3ℋ(c²−c_a²)D,
    u_d′ = −ℋu_d + c² D + Φ,       u_m′=−ℋu_m+Φ.
    Φ′+ℋΦ = 4πGa²[ρ_m u_m + (ρ_d+p_d)u_d],
    −k²Φ = 4πGa²[S_m+(ρ_d+p_d)D].

These follow from the longitudinal-gauge Einstein and fluid equations with the rest-frame pressure law. The distinction between background and rest pressure derivatives matters on this rolling branch. [Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072) · [Sapone and Kunz](https://arxiv.org/abs/0909.0007) · [Restricted pressure law](108-mixed-modes.md)

Form D′ and use ℋ′−ℋ²=−4πGa²(ρ_m+ρ_d+p_d). The result is

    D′ = 3ℋ c_a² D − k²u_d + 12πGa²ρ_m(u_m−u_d).

Initially D and D′ vanish. The two velocities have the same initial derivative Φ₀; their difference therefore drops out of D″. This gives D″₀=−k²Φ₀=4πGa₀² S_m₀. The lapse and momentum terms are essential for this cancellation. With Δt=a₀Δη+O(Δη²) the background proper duration, the dark contribution to the Poisson source at each fixed nonzero harmonic is

    (ρ_d+p_d)D = 2πG(ρ_d+p_d)₀ Δt² S_m(t) + O(Δt³).

Using S_m at readout replaces its initial value only in the remainder. Comoving densities here are separately gauge invariant at linear order; using the dark density on the dust slice would require the relative momentum term in its gravitational source. Time conversions perturbed by the weak source change the linear tidal observable only at higher amplitude. Strong acoustic pressure can change the later evolution even though the initial coefficient is independent of k. The expansion at a fixed wavelength requires Δt short compared with the relevant background and acoustic times; it supplies no uniform finite-time bound as k grows.

## What local instruments could read

Define Φ_m from −k²Φ_m=4πGa² S_m with the same periodic boundary and proper length standard. In the dust tetrad the linear electric Weyl tensor is the trace-free physical Hessian of (Φ+Ψ)/2, using a curvature sign convention for which E_ij=a⁻²∂⟨i∂j⟩Φ. Changing the observer velocity contributes at higher order since background Weyl vanishes. The trace-free timelike tidal tensor has the same anisotropic part here because the stress has no linear anisotropic component. The instantaneous trace-free optical tidal matrix is its screen projection with the usual tensor factor for a scalar perturbation and a fixed photon energy. The comparison uses the identical projection on Φ_m. In both readings the component sourced by the evolving dark material starts at 2πG(ρ_d+p_d)₀Δt² times the dust-only tidal reading. The tensor identity at this order also follows in position space for smooth compensated profiles by applying the linear Hessian/inverse-Laplacian projector to the second derivative at launch. At zeros of the dust tide only the additive identity applies.

The dust calibration requires independent knowledge of its rest-density profile, including any unseen dust, and the distance and time standards. In dust plus Λ the Poisson reconstruction from that density gives the entire linear tidal field. Matched constrained material in GR gives precisely the rolling response. The early coefficient therefore distinguishes these two synthetic preparations against the vacuum baseline. A local tidal derivative does not give the integrated deflection angle, a laboratory force measurement, or the time variation of Newton's constant. A cosmological density preparation and the age of a source also cannot be inferred from its present mass alone.

**Judgments.** Empirical adequacy and predictive superiority over ΛCDM on measured sources remain open. There is a conditional source-calibrated difference at short duration, with the background expansion, dark action and initial state supplied. GR with the same matter, charge, winding, physical scale, initial profiles and boundary conditions gives the same derivation. Explanatory superiority is unsupported. Conditional, supporting, corollary; independently derived on the stated domain. Next follow a localized, growing configuration for a specified fraction of a sound crossing, including the optical path and an independent mass calibration.

**Registered numerical check.** The [proper-time integration](../experiments/conserved_local_tide.py) evolves the longitudinal densities and velocities together with the independent momentum equation for Φ. At the shared rolling distance-fit coordinates the predicted coefficient in H₀ units is 0.0997137999. The observed metric coefficients at H₀Δt=0.00005 range from 0.0997297 to 0.0997299 across k/H₀=10, 50, 100, within 0.017% of the limit. Their changes from 8 to 16 Runge–Kutta steps and their differences from reconstruction using the dark-comoving density pass the 0.0001 relative check. All nine vacuum excesses have magnitude below 4×10⁻¹⁶. The ordinary density amplitude, 10⁻⁴, fixes the linear normalization. These wavelengths and time intervals are synthetic. Run `python3 -m experiments.conserved_local_tide`.

**Independent review.** An independent comoving-variable derivation recovers the coefficient, including the cancellation of the relative Euler accelerations. [Review and counterexamples](../reviews/2026-12-10-transfer/conserved-source-and-optical-path.md)
