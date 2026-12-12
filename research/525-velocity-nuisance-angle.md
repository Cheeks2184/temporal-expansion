# 525 · How well must the velocity signal separate from dispersion?

**LV3/O1.** [Protocol 7c7db86](../predictions/velocity-nuisance-angle.md). Retain the discrete design of [524](524-sixdf-shape.md). Let the true covariance be N₀+T. Fit C=N+tS with squared amplitude t≥0 and N in a convex family containing N₀. Require positive definite covariances. Assume l²S≤T≤u²S and S≠0. Put a=(u²+l²)/2, d=(u²−l²)/2 and define ⟨A,B⟩=tr(C⁻¹A C⁻¹B) at the fitted covariance. This is the Gaussian covariance information metric up to a constant. The angle criterion uses the sine e of the angle from S to the span of nuisance differences, i.e. the residual norm after orthogonal projection divided by ‖S‖.

## A finite contrast including boundary optima

At any local minimum of the expected Gaussian objective the directional derivative toward the feasible comparison N₀+aS is nonnegative. With D=C−(N₀+aS) and E=T−aS, this reads

    ‖D‖² ≤ ⟨E,D⟩ ≤ ‖E‖ ‖D‖.

Whiten by C⁻¹/². Then dS±E in whitened coordinates are positive semidefinite. The trace of their product is nonnegative even without commutation, giving ‖E‖≤d‖S‖. Projecting D orthogonally to the nuisance span therefore gives

    |t−a| e ≤ d.

This uses neither parameter interiority nor convexity of the objective. If e=0 the inequality cannot constrain t. It applies to the expected objective without priors. An observed posterior median, parameter-dependent mapping of S or unknown true nuisance outside the family does not inherit the bound.

## Required angles

To put 0.443√t inside [p,q] with p>0, it suffices to have e≥d/min(a−(p/0.443)²,(q/0.443)²−a) when both margins are positive. The [arithmetic replay](../experiments/velocity_nuisance_angle.py) uses outward-rounded fine-grid ratio bounds and 523 proxy values. The following thresholds are rounded upwards for those inputs.

| Spectrum | Lower k/h | Two-width screen | Within 0.017 of proxy |
| --- | ---: | ---: | ---: |
| Rolling | Both | 0.03164 | 0.24319 |
| ΛCDM | 0.0005 | 0.07182 | 0.67996 |
| ΛCDM | 0.005 | 0.07172 | 0.67826 |

The exact dispersion example has e≈0.33109 and d/e≈0.15102 against |t−a|=0.15. Thus the change from fixed to fitted noise can nearly exhaust the inequality. These are sufficient conditions for a chosen grid, not measured survey angles or continuum interpolation bounds.

**Judgments.** Conditional proof and arithmetic, supporting corollary. The same conditioning test applies to both linear velocity templates with a common covariance design. Neither proxy earns another observational score. The actual design, fit metric and nuisance treatment are necessary to test the conditions. No explanatory advantage follows.
