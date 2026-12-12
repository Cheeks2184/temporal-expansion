# 693 · Spherical outflow and transfer of a vacuum calibration

**LV2/P2, LV3/O1.** [Protocol 88ba388](../predictions/clock-void-shell.md). The velocity mapping in [Woodfinden et al.](https://arxiv.org/pdf/2205.06258v2) motivates the question. [Massara and Sheth](https://arxiv.org/abs/1811.03132) explain why evolving one sphere cannot recover a stacked void profile. Here we compare matter shells at fixed enclosed deficit, without tracer motion relative to matter, profile evolution between samples, or a void finder. Use [543](543-smooth-second-order.md)'s rounded smooth backgrounds for both sides, distinct from the primary-fit CLASS transfers in 690–692. This isolates nonlinear dust in the Newtonian subhorizon approximation before crossing.

## Velocity as a function of enclosed mass

Let q be the background comoving radius enclosing a shell's conserved mass, r=q y its comoving position, v=a dr/dt its peculiar velocity in proper time. For enclosed contrast Δ=−u=y⁻³−1 and growth time τ=ln D, the shell theorem gives

    y″+(λ−1)y′=λuy/3,    λ=3Ω_m/(2f²),    f=d ln D/d ln a.
    w=3v/(aHrfu)=3y′/(yu),   u′=uw(1−u),
    w′=λ−(λ−1)w−(1−2u/3)w².

Primes denote growth time. At growing launch u∝D and w=1+4u/21+O(u²) by substitution with λ→3/2. The regular branch follows also by writing u=D U and w=1+W. The U equation is regular in D after using W=O(D), and the W equation has linear eigenvalue −5/2 in growth time. The analytic recurrence for positive orders in D has diagonal divisors n and n+5/2 (bounded inverse, analytic coefficients as in [541](541-acoustic-growing-bound.md)). A larger seed increases both y and y′ by cooperative comparison since the force derivative is λ(1+2y⁻³)/3. At w=1 the derivative is positive, hence u increases. The growing family reaches each target by continuity since u′≥u(1−u) gives u/(1−u)≥U(0)D. For finite future growth time the shell force is at most linear for y≥1. Other shells must still avoid overtaking it.

## Replay

Run python -m experiments.clock_void_shell with SciPy. The [driver](../experiments/clock_void_shell.py) shoots the seed at a=.0001 and .00005 with relative tolerances 1e−10 and 2e−12. In matter domination the exact expanding hyperbolic branch has 1−u=(9/2)(sinh η−η)²/(cosh η−1)³ and w=3[(3/2)sinh η(sinh η−η)/(cosh η−1)²−1]/u, checked by differentiation with D proportional to (sinh η−η)^(2/3).

| z | u | Rolling w | Vacuum w | Rolling/vacuum minus one |
| ---: | ---: | ---: | ---: | ---: |
| .54 | .2 | 1.041347 | 1.041378 | −.00002990 |
| .54 | .5 | 1.123178 | 1.123276 | −.00008770 |
| .54 | .8 | 1.256885 | 1.257111 | −.00017941 |
| .69 | .2 | 1.041448 | 1.041474 | −.00002466 |
| .69 | .5 | 1.123497 | 1.123579 | −.00007236 |
| .69 | .8 | 1.257617 | 1.257803 | −.00014810 |

Movement stays below 3.3×10⁻¹¹ and fine matter-only discrepancies below 1.2×10⁻¹². All linear predictions miss 1% relative to the linear scale. All relative transfers pass. The nonlinear correction is positive in both histories.

**Judgments.** Conditional computed supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-void-shell.md). Smooth spherical dynamics alone gives no reason to reject transfer at these points. It supplies no survey error bar or correction to the fitted growth, which also depends on velocity dispersion, reconstruction and selection. Both histories use the same seed freedom and Newtonian gravitation, with a separate prescribed smooth expansion. Neither predicts the observed profiles or earns explanatory or predictive superiority.
