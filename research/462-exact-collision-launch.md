# 462. The exact incoming spectrum leaves the signed 3 MeV number rate unresolved

**LV2/P1.** On the charge-symmetric hidden-mass preparation of [note 461](461-native-collision-launch.md), inserting the exact occupation at the fourth neutrino momentum restores the monitored equilibrium projections to roundoff. The signed third-mass number rate still changes sign. The [prospective refinement requirement](../predictions/exact-spectrum-collision-launch.md) at 940abfc fails. Assigning either damping or growth to this initial state would exceed the numerical evidence.

## Controlled change to the collision integral

Prepare the same two charge populations, three mass labels, real mixing, temperature ratios, incoming spectral shape, amplitude and radiation clock as in note 461. All four native diagonal and off-diagonal weak channels remain active for the main calculation. At each triplet of nodes the fourth neutrino momentum is fixed by energy conservation, y₄=y₁+y₂−y₃. The driver knows the physical launch occupation at any positive y₄. It inserts f₀(y₄)I+bH(y₄)U diag(v)Uᵀ in the fourth slot of both neutral-current matrix products. The other three slots retain their native values. The electron scattering and pair kernels, the native phase-space factors, integration weights and expansion normalization are common to all variants. This substitution is defined only on the specified initial surface.

The middle column evaluates the exact occupation on precisely the native kinematic support, including both endpoint equalities and all four triangle tests. This also corrects the lower-node defect isolated in the [independent endpoint test](../reviews/2026-12-10-transfer/native-weak-collision-launch.md). The final column admits every positive y₄ passing the triangle tests, even outside the sampled node interval. The first three momenta still have finite quadratures. At fixed node count a different requested cutoff also changes the native Laguerre nodes and weights. It is therefore a whole-grid sensitivity check.

| Nodes | Requested cutoff | Native interpolation | Exact on native support | Exact on positive support |
| ---: | ---: | ---: | ---: | ---: |
| 30 | 25 | +0.017161 | −0.057570 | −0.057611 |
| 30 | 30 | −0.008658 | −0.090981 | −0.091077 |
| 40 | 25 | +0.066280 | +0.013831 | +0.013828 |
| 40 | 30 | +0.054372 | −0.004810 | −0.004833 |

Entries are the signed central difference of dN₃/d ln a divided by the central difference of the initial N₃ at b=0.05. At fixed grid the outer fourth-momentum support changes the exact rate by less than 0.000097 per e-fold. By contrast the full-support rate spans 0.10490 per e-fold over the registered grids. Its smallest magnitude falls below 0.01. Both sign agreement and 10% refinement fail. Across all runs the continuum initial number error is below 1.34×10⁻⁷ in relative units, the electron slope below 3.08×10⁻¹⁴ per b per e-fold, and doubling the central step changes the normalized mass rate by less than 4.4×10⁻¹⁰. Both collisionless readings vanish. The finest full-support unperturbed residual is 2.18×10⁻¹⁶ or smaller.

On the finest grid, retaining only neutrino–neutrino processes gives −0.01967176 per e-fold, while retaining only the electron processes gives +0.01483921. They sum to the full rate to better than 10⁻¹¹. This cancellation concerns a single grid. Neither sector has a separate continuum error estimate. Equilibrium and flavor symmetry test different directions of the operator from this signed mass projection.

## Reproduction, judgments and next decision

Run `python3 -m experiments.exact_collision_launch /path/to/fortepiano_public` with GNU Fortran and Make. The driver builds a temporary archive of the same upstream SHA and emits all 36 rows, including both amplitude steps and sampled momentum endpoints. [Caller](../experiments/exact_collision_launch.py) · [Launch-only source change](../experiments/exact_collision_launch.patch) · [Derived rates](../data/exact-collision-launch.csv) · [Upstream calculation and discretization analysis](https://arxiv.org/abs/2012.02726v3)

Conditional, computed, supporting corollary, independently reviewed. Empirical viability through the cooling epoch remains open. These common kinetic inputs give no held-out abundance or late-stress prediction. Equal-input GR gives the same conditional rates, so the comparison removes no independent input of the baseline. A decisive follow-up would integrate the signed, momentum-integrated weak kernel on energy-conserving subdomains with the analytic input, test each sector separately, then combine their error allowances. The late-time question still requires evolution of the same distribution.

[Independent review](../reviews/2026-12-10-transfer/incoming-neutrino-and-exact-collision.md) confirms both support definitions, relative sector switches and all 36 cases. The full-support spread is 217.08 times its allowance. The equilibrium tests monitor two real projections of the rate.
