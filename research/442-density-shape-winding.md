# 442. Which nonlinear dark-density profiles can carry the prescribed winding?

**LV2/P2.** A dark-fluid initial condition can be specified by its rest-density shape on a calibrated clock leaf. Can every smooth positive shape represent a regular state of the fixed κ=2 theory at given volume, winding and charge? An obstruction for a single low-frequency shape would rule out treating an arbitrary smooth density perturbation as admissible input. A sufficient margin would specify data for which the clock stays usable. This test addresses material initial data before a gravitational evolution or survey comparison. The fluid reduction and the need to track a spatially global constraint have published precedents. The calculation specializes the project's [compact charge relation](187-plane-dark-compression.md) and complements the [bounded-curvature concentration example](439-three-dimensional-clock-concentration.md). [Barvinsky, Kolganov and Vikman](https://arxiv.org/abs/2011.06521v1) · [Nesterov](https://arxiv.org/abs/2505.13548v1)

## Inverting a physical density profile

Use a connected smooth compact oriented clock leaf with proper volume form dV, volume V, fixed positive A,b, integrated label volume W and positive charge Q. For existence of actual label maps take the leaf and reference space to be diffeomorphic to the three-torus with compatible orientation, in the degree-one sector. Fix a smooth shape F=ρ/min ρ of the dark rest density on this leaf, so min F=1. An absolute density normalization, if provided, is an additional consistency test. A coordinate change within the leaf preserves these definitions. The calibrated proper clock rate is μ=1/N, where N²=A+b²s² and s is label volume per unit proper volume. Write

    y=bs/N,        D=bW/(√A V),        z=|λ|/(b min ρ).

The spatially uniform multiplier and ρ=|λ|N/(b²s) imply y=z/F. A smooth regular state needs 0<z<1. The expressions for s and μ then give the scalar winding equation

    D = ⟨z/√(F²−z²)⟩,        √A μ = √(1−z²/F²),

where brackets use normalized proper volume. The right-hand side is continuous and strictly increasing for 0≤z<1, and starts at zero. Its limit as z increases to one is the possibly infinite integral C(F)=⟨1/√(F²−1)⟩ by monotone convergence. **The necessary and sufficient condition for a regular material state is 0<D<C(F).** Equality for a finite C would give zero clock rate at a minimum and fails the strict timelike condition. The inverse constructs a smooth positive s whose integral is W. A volume-preserving identification of the resulting volume forms supplies a label map as in note 439. At fixed Q the unique multiplier magnitude is b²Q/(A∫dV/s+b²W); this fixes min ρ and the entire absolute density. The shape and charge do not fix the individual labels. Full Einstein constraints, an externally specified radiation load and a subsequent smooth development are additional conditions. For any regular member on a flat torus one possible initial completion uses isotropic constant extrinsic curvature and positive compensating radiation as in note 439.

A quadratic minimum on a smooth submanifold of codimension c contributes a local integral proportional to ∫r^(c−2)dr for a nondegenerate transverse Hessian. It gives finite capacity for c≥2 and a divergence for c=1. A plateau of minimum density of positive volume also gives infinite capacity. These local statements determine the full integral only after checking every minimum. The upper endpoint depends on the geometry of the low-density regions, even with precisely the same density range.

## A low-frequency failure and a usable margin

On the flat cubic torus of proper side L set g=Σ[1−cos(2πxᵢ/L)] and F=1+d g, d>0. This density shape contains just the zero mode and the first harmonics, with one quadratic minimum per torus. Its capacity C(d)=⟨[dg(2+dg)]^(−1/2)⟩ decreases strictly from infinity to zero. Thus a unique critical d exists at every D>0. Smooth material initial data exist exactly below it. Increasing L at fixed W/V changes the physical wavelengths but leaves this obstruction unchanged. The restriction is on the rest density on clock leaves. Band-limiting that density does not band-limit s or the metric.

| Dimensionless winding D | Critical d | Critical (max ρ/min ρ − 1) |
|---:|---:|---:|
| 1 | 0.17052749 | 1.0231650 |
| 10 | 0.0020677800 | 0.01240668 |
| 100 | 0.00002073326 | 0.0001243995 |

In the high-D limit, D² d_crit tends to ⟨(2g)^(−1/2)⟩² = 0.20733821 by dominated convergence. In a homogeneous expanding solution D scales as a^(−3), so the critical contrast for this particular shape scales as a⁶ toward the early branch. The homogeneous quantity 1+w=1/(1+D²) has the same scaling. An imposed density perturbation with fixed contrast and an adiabatic perturbation whose contrast vanishes with 1+w are distinct preparations. No measured initial spectrum is used here. The [torus quadrature](../experiments/clock_density_shape.py) resolves the integrable endpoint by taking the largest coordinate as radial variable. Gauss orders 16, 32 and 64 reproduce the table and the early coefficient. Run with one numerical-library thread.

For an arbitrary shape let R=max F. Monotonicity in F gives D≥z/√(R²−z²), hence z≤R D/√(1+D²). For R D/√(1+D²)<1 the winding equation has a solution, since C(F)≥1/√(R²−1)>D for R>1 and C(1)=∞. That solution satisfies

    √A min μ ≥ √[1−R²D²/(1+D²)].

For uniform density this is exact. It is sufficient for other shapes. Failure of the range test calls for the full integral. In clock time t with vanishing shift, energy conservation along a normal gives ∂t ln ρ=−Aμθ because 1+p/ρ=Aμ². For a smooth flow the initial log density range plus A∫osc_leaf(μθ)dt bounds ln R(t) by integrating pairwise differences. With a lower bound on V(t), this gives a sufficient finite-interval margin without imposing a sign on the mean expansion. The time integral uses the same calibrated clock on all normal lines. It still requires dynamical control of the differential expansion. It does not assert that regular states evolve to the critical shape.

**Judgments.** This is a conditional domain restriction on the fixed material and a numerical illustration, pending independent review. The baseline GR model with the identical constrained material, metric, charge, winding, scales and shape obeys the same restriction. Flat ΛCDM has no such material clock or corresponding admissibility requirement. No observational likelihood, predictive advantage or explanatory economy follows. To use the restriction for growth, transform a specified regular perturbation to the dark-clock slicing including its metric time shift, compare its density contrast with the early margin, and bound departures from the perturbative regime. An inferred total-matter contrast would be a different input.

**Independent numerical disposition.** A [clean release check](../reviews/2026-12-10-transfer/release-18a93dd.md) rederived the scalar inversion, recovered the charge of a nonuniform test state and reproduced the D=1 critical amplitude to 8.5×10⁻¹⁰ with a different quadrature. This is numerical convergence evidence. The topology requirement above incorporates the reviewer’s qualification. A full nonlinear spacetime development remains open.
