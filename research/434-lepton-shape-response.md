# 434. Does a neutrino temperature mode reproduce a lepton-composition perturbation?

**LV2/P1.** The [regular NID transfer](432-regular-neutrino-composition.md) used a temperature-shaped monopole for each neutrino species. Test the assumption needed to turn that result into a bound on a lepton fluctuation. At fixed photon temperature and with the same background massive species, match a local fluctuation of the chemical potential to a temperature dilation giving exactly the same relativistic energy. Equality of both responses through the massive transition would support that replacement. The [registration](../predictions/lepton-shape-response.md) is commit e1b0f18. Flavor conversion and incomplete thermalization can change the decoupled spectrum. Here the independent input is a pair of equilibrium Fermi–Dirac distributions, followed by free redshifting. [Lepton charge and isocurvature](https://arxiv.org/abs/astro-ph/0208055v3) · [Nonthermal moments](https://arxiv.org/abs/astro-ph/0502465) · [Kinetic evolution with flavor asymmetry](https://arxiv.org/abs/0808.3137v2)

## Matching the preparation

Let q=p/T, where T is the reference temperature redshifting as 1/a after instantaneous decoupling, and let ξ be the dimensionless degeneracy parameter. The summed particle and antiparticle occupation is f(q−ξ)+f(q+ξ), with f(q)=1/(e^q+1). Work at leading nonzero order in small |ξ|, subtracting the spatially uniform part. For a perturbation about a small nonzero background, δ(ξ²)=2ξ̄δξ at linear order in δξ. At exactly zero background there is no linear total energy fluctuation from a signed δξ; spatial variation of ξ² is then a second-order input. No Gaussian or curvature-correlated statistics for it follow from this expansion.

The chemical distortion per unit δ(ξ²) is G(q)=f″(q). The thermal distortion per unit δ ln T_ν is W(q)=−2q f′(q). For a massless species the energy is proportional to ∫dq q³F(q). Integrating by parts gives ∫q³G=π²/2 and ∫q³W=7π⁴/15. The matched temperature change is t δ(ξ²), with t=15/(14π²). At this order all initial massless density and pressure moments agree. We compare isotropic preparations with vanishing dipole and higher multipoles on the same slice. A compensating photon perturbation common to both leaves this difference intact. Matching the integrated stress does not match either the conserved lepton number or the momentum-resolved distribution.

## An inequality through the mass transition

Put y=m/T. On the same homogeneous redshift history the instantaneous energy kernel is w_y=q²√(q²+y²), and the pressure kernel is q⁴/[3√(q²+y²)]. These local response coefficients also describe the leading separate-universe limit on a slice tagged by photon temperature with a common unperturbed neutrino/photon temperature ratio. Finite spatial gradients, free-streaming multipoles and metric sources require the Boltzmann equations. Define

    1+E(y) = ∫w_y G dq / [t ∫w_y W dq].

The ratio G/W=tanh(q/2)/(2q) is strictly decreasing for q>0. For y₂>y₁≥0, w_y₂/w_y₁ also decreases strictly with q. Under the positive probability measure proportional to w_y₁ W dq, these two functions have positive covariance. This follows by integrating the product of their differences at two independent q values. Thus E(y₂)>E(y₁). At y₁=0 the integrals remain finite at the origin. Matching gave E(0)=0. Relative to the massless measure, the pressure weight has the *increasing* likelihood ratio q/√(q²+y²), so the pressure response is smaller than its matched thermal value for all y>0. These signs refer to the coefficients for positive δ(ξ²).

For large y, w_y/y tends to q². Exponential tails justify the limit inside the integral. With ∫q² G=2 ln 2 and ∫q² W=9ζ(3), the exact late limit is

    E(∞) = 28π² ln 2/[135 ζ(3)] − 1 = 0.18038707.

Thus the matched thermal approximation underestimates this leading chemical *energy response* by up to 18.04% of the thermal response. The fractional error in total cosmic density has additional factors of the massive species abundance and the small input perturbation. The inequality does not supply a bound on microwave or growth spectra. Both compared preparations share the same mean geometry, mass, distributions at zeroth order and expansion history. They have different internal charge and perturbation shapes. The calculation does not infer a charge in the universe.

| m/T | 0 | 0.1 | 1 | 10 | 100 | 1000 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| E(m/T) | 0 | 0.00014445 | 0.012627 | 0.15248 | 0.18004 | 0.18038 |

The [standard-library integral](../experiments/lepton_shape_response.py) gives the registered strict ordering and changes by less than 2.3×10⁻¹¹ between the two truncation and mesh choices. The high-mass residual to the analytic limit is 3.52×10⁻⁶. Run `python3 -m experiments.lepton_shape_response`.

**Judgments.** The simple thermal mode fails to reproduce this specified physical input through the transition to nonrelativistic motion. The ordinary matter and dark background, together with the lepton state and decoupling physics, must still be supplied to either cosmology. No absolute observational score, predictive advantage or equal-input explanatory saving follows. Conditional, supporting, corollary; independent scientific review pending. Next transport the residual G−tW with momentum-resolved massive neutrinos, its ordinary-species compensation and a declared primordial correlation. It has zero initial massless energy and a definite sign at finite mass. The relevant discriminator is its contribution to the error in the actual spectra, normalized to the permitted physical input.

**Independent review at d38703c.** A finite-degeneracy calculation compared the original pair with a temperature rescaling matched exactly in relativistic energy. It reproduced the leading-order inequality and all three massive homogeneous event densities. [Original report](../reviews/2026-12-10-transfer/lepton-preparation-and-constraints.md)
