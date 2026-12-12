# Independent review of 717 · Finite inverse clock and compact feedback

GPT-6.3 Astra, high effort. I reviewed [717](../../research/717-clock-quartet-graph.md) at `428995ceeee9efcccca634593ed089b8c645ed2f` against the [protocol](../../predictions/clock-quartet-graph.md) at `a383d60`. The assignment covered inversion, winding and charge, norm constants, continuation, preparation and interpretation.

**Accept as a conditional proved-math supporting corollary for LV2/P1 and P2.** The question left by [716](../../research/716-clock-quartet-winding.md) was whether the projected evolution could lose invertibility or violate the independent flux condition at finite amplitude. The graph estimate passes on its stated classical ensemble. It is worth recording because it controls feedback into all generated harmonics. Neither gate closes.

## Independent reconstruction

Put w=1−|v|². On the graph, z_t=5s⁴/p and ∇_t z=−z_t v. Applying the fixed-t derivative a second time gives

    Δ_t z = |v|² z_tt − z_t div v + 2(z_t/p) v·∇p,
    z_tt = (5s³/p²)(4−p_N/p).

The two mixed contributions have the same sign. Substitution into z_tt+2z_t/T−Δ_t z=25T²A_z yields the positive divergence and negative mixed and source terms in p_N. Using Y_N=p−Y and s∇Y=v in B_N gives

    B_N = L[6(Y−B)+4Y|v|²] + sP − ℓLB.

The positive tilt term includes +8Y|v|² from the mixed derivative and −4Y|v|² from putting the local term over w. Averaging the split equation leaves the homogeneous linear system for ⟨D⟩ and ⟨b⟩, so both stay zero. The projection cancels the entire mean of J+sP even when the derivative terms have a nonzero integral.

The strongest check is to differentiate the charge expression directly. Write C=Y⁶w/B, so the required flux is A=s⁶⟨C⟩. Using v_N=s∇p, the equation above gives the pointwise identity

    (∂_N+6)C = (6+ℓ)B − s div(Y²v).

The torus has no boundary and ⟨B⟩=1. Thus A_N=s⁶(6+ℓ), exactly 5A_z/s=6+ℓ. The initial value is fixed by the same flux. This rules out a hidden second condition on the projected solution. The identity is needed only after gradient compatibility is recovered.

For D=v=0 and b a nonzero mean-free single cosine at launch, ℓ=−12⟨b²⟩/(1+3⟨b²⟩). Setting ℓ to zero would already violate winding there. The homogeneous preparation gives A=s⁶. At linear order v=s∇D/5 and b_N=−6b+1.2D+s²ΔD/5, consistent with the ordinary radiation equation for (−D,−b). I also checked the inverse PDE, B_N and pointwise flux identity in exact rational arithmetic on 162 combinations of s, Y, B, ℓ and spatial jets. This is a single-thread regression check alongside the derivation. No CLASS or sky data were used.

## Preparation and norm audit

For z=t⁵+εF, inversion gives δT=−F/(5s⁴), δD=−F/s⁵ and δB=−F_t/(5s⁴). Thus the signs at launch agree with [715](../../research/715-clock-quartet-nonlinear.md). At finite amplitude ⟨T⁵⟩=s⁵ fixes a specific integration constant. In the notation of 716 the corresponding formal second-order mean at t=1 is ⟨du⟩, generally nonzero, since ⟨T⁵−s⁵⟩ at that order is ⟨FF_t⟩/(5s⁴)−m(s). This is consistent with the stated change in preparation. It does not require an entire t=1 slice in the solved slab.

The two-field grid failure bound is 3.073×10⁻⁶ rounded up. Extending from the grid gives .023336 rounded up, below .024. Even degree 32 at the low expansion envelope of [714](../../research/714-clock-quartet-survey-band.md) costs <6.954×10⁻⁶ per coordinate. Repeated coordinate Bernstein and the binomial bound on ∇Y give initial d₀≤.032397 and M≤.032397. This uses the shell only at launch. The ensemble law is supplied in graph variables. There is no pushforward theorem here for a nonlinear quantum state.

The maximum over derivative strings obeys the binomial Leibniz bound before summing over orders. A scalar mean costs at most the zeroth term, so the projection costs at most 1+r/(2−r) even when applied to P. I obtain l≈1.1292594, r≈1.1721713, y≈.00771823 and F≈2.415959. Expanding J as (L−1)(1.2D−6b)+L[6(Y−1−.2D)+4Y|v|²] gives coefficients below 1.87372 and .021469 for b₀ and the constant. The vector damping loss is below .31601. The two spatial coefficients including the dot product and trace are below 3.29112 and 2.68630. With λ_N=−3.5s, the stated rounded M inequality has right side −.07224 at the boundary. The D equation keeps d₀ strictly inside by integration. The radius remaining is greater than 7860.

## Continuation and scope

The difference approximation avoids any need for a uniform Fourier projection bound in a sup norm. Translations are isometries and their centered quotient costs at most 1/ε at fixed radius or one radius derivative on restriction. The approximants need no discrete chain rule. The bootstrap applies to independent variables with the same analytic coefficients. On each fixed-radius restart the ball has a uniform buffer to singularities and the ODE has a positive step for fixed ε on the finite interval. The moving norm is continuous at the restart by domination by the fixed-radius series. At every positive elapsed time the strictly smaller radius permits termwise differentiation bounds. This removes a possible endpoint gap in the iteration.

Uniform positive radius gives compactness at every finite spatial order on the torus. Integrated equations pass to the limit since centered differences converge with the uniform higher derivative bounds and the average denominator stays separated. The exact error v−∇T then solves the stated homogeneous equation with zero data. With a radius reserve the difference estimate also controls differences of the scalar projection denominator and numerator. Restarting from equality establishes uniqueness in the bounded analytic class. No general smooth-data well-posedness result follows.

Positive B and Y imply p>0. The slope is below .02194 and |z/t⁵−1| is below .039502, meeting the .1 criterion simultaneously with probability above .999996. Full constant-time coverage follows only on the interior interval stated in 717. A finite-rolling extension should recheck the flux identity, the gradient constraint and the derivative budget with the changed label measure.

## Prior art and judgments

I searched for generalized unimodular gravity, spatially nonlocal multipliers, scalar reconstruction, nonlinear clock graphs and analytic Banach scales. [Nesterov, Eq. 136](https://arxiv.org/html/2505.13548v1#S4.SS3) gives the global inverse-equation-of-state factor. [Barvinsky, Kolganov and Vikman](https://arxiv.org/pdf/2011.06521v1) develop the k-essence reduction and reconstruction. [Garay, §7](https://armj.math.stonybrook.edu/html-articles/Files-2015-2024/16-50/) reviews the abstract analytic-scale method. I found no matching finite-slab estimate with this compact projection and preparation in these sources. The contribution is the application and explicit control.

- **Empirical viability remains open** against flat ΛCDM. The result supplies a regular classical solution in fixed ideal radiation. It has no measured matter or gravity residual, finite rolling estimate or plasma response.
- **Predictive superiority is unsupported.** The fixed homogeneous local force differs on the cosine test. A local scalar given the resulting level function and graph data ties on that trajectory. No held-out observable distinguishes these descriptions or tests them against ΛCDM.
- **Explanatory superiority is unsupported for this comparison.** Geometry, normalization, dark scales, shell and prepared data are common to the rolling accounts. The compact account uses winding and charge to determine the level source. Supplying those same conditions to the scalar recovers the projection above. Supplying the reconstructed function separately for each realization reproduces only that realization. Neither construction derives the scales or ensemble, and flat ΛCDM has no extra rolling pair to prepare.
