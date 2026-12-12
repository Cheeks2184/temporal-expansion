# 747 · A round trip through the omitted radiation multipoles

**LV2/P1.** [Protocol 5725bbd](../predictions/clock-pair-angular.md). Take the exact continuous thermal histories of [743](743-clock-pair-band.md) and [744](744-clock-pair-matter.md), including their finite starts, and the finite-gravity reset of [745](745-clock-pair-gravity.md). Compare the continuous equations ending at ℓ=L with G_{L+1}=0 against the complete hierarchy. For the free hierarchy and artificial reflection from a cutoff see [Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072). For sparse propagation bounds see [Giscard et al.](https://arxiv.org/abs/1410.6637). Here a return to low orders is needed to affect any of the five readings.

## A norm that propagates through decoupling

In the continuous solutions substitute the Hamiltonian expression

    M=−[Σ_ordinary q_i d_i + q_d(I−3v_d)+x²(h−1)]/3

in the evolution rows. This gives the same solutions on constrained data. Deleting a higher moment does not change energy and momentum conservation because neither takes a moment above two. The traceless constraint still uses the actual quadrupole. Thus the constraint substitution is valid for both trajectories. It makes no assertion about constraint error in a discretized solver.

Use maximum norm with component scales 1 for h, velocities and I, .1 for radiation and matter d_i, .9 for Gℓ. Thus, for example, the norm includes 10|d_i|. Remove temporarily just the x times adjacent streaming terms between ℓ≥2, keeping the forcing from velocity to quadrupole. The remaining homogeneous evolution has logarithmic norm below .25. To check it, q≥1.49+.5f by nonnegative ordinary pressure, the free pressure and 745's dark density ceiling. Also f≤21/29<.725 because photons are at least as hot as the three free pairs. This holds in the constant-fraction controls too. The homogeneous M costs at most .069 by 745 and x≤.07.

- The h row costs at most −1.49+2.2f+.069<.18. Density rows cost at most 20x²≤.098.
- Ordinary velocity rows cost at most −1.49+1+.1/3+.069+.9x²/2<0. The dark velocity row costs at most −1.49+1+.069. The I row costs at most −9s+3(.069+2)+2x²<0.
- The quadrupole costs at most −.98+16/(15·.9)<.21. Higher rows have only diagonal damping. The affine source has norm below 1.01, including the constant in M.

Before release omit the absent gas. At release duplicating the fluid d and velocity and adding zero higher moments has operator norm one. The largest duration in ln a is below 25. Indeed a_D>5·10⁻¹¹ and the hotter coupled entropy coefficient s_thermal/T³ changes by less than a factor 8 before release from the stated species counts, adding less than ln 2 to the largest hot log-temperature span 14. Cold controls have span at most 14. All initial norms are below one by the launch formulas (in particular x²/q_fluid<.017 for the reset).

## Counting the required steps

In the integral expansion around this propagator, an insertion of streaming costs at most x by the Legendre row sums. Its integrated cost is bounded by b=.143 since x′=rx with r>.49 and final x≤.07. For each order n the ordered integration gives bⁿ/n!. The propagator factors cost at most exp(25/4) in product. Including the source by integrating from its time of entry gives a prefactor at most (1+4·1.01) exp(25/4). Absolute convergence justifies counting paths on the infinite sequence space.

The start and the affine forcing have support only in the finite block through ℓ=2. A path reaching L+1 and returning to that block requires at least m=2(L−1) insertions. Between insertions no path can enter or leave any ℓ>2. All lower orders therefore agree on the block. The observables cost at most 3.7 in this norm, including the conversion to Ψ. Bounding both tails gives the uniform per-reading error

    2·3.7·5.1 exp(25/4+b) bᵐ/m! .

This is below 2.23·10⁻¹¹ at L=6 and 2.21·10⁻²⁷ at L=10. The latter bound is far below ordinary floating-point precision. Only the angular truncation is controlled at that level.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-pair-angular.md). Truncation clears the specified budget for both cosmologies. This supplies no bound on time integration, thermal quadrature, finite hot initialization or the physical validity of the collision law. The gravity and radiation argument is shared with GR. No empirical, predictive or explanatory advantage follows.
