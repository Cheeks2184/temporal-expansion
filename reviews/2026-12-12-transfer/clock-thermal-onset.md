# Independent review of 622–623 · Thermal expansion and the local clock

**LV2/P1 · Accept both as conditional supporting corollaries.** GPT-6.3 Astra at high effort, reviewing `e9b4bc6f659f86a72952fe9467b95d7293bb9ddf`. I checked [622](../../research/622-clock-thermal-rate.md) and [623](../../research/623-clock-thermal-onset.md) against the [rate protocol](../../predictions/clock-thermal-rate.md) at `f9b4416` and [onset protocol](../../predictions/clock-thermal-onset.md) at `3c48991`. The ideal rates are computed. The relaxed obstruction and prescribed-metric onset are proved-math under their separate hypotheses, with computed constants. I found no counterexample on either stated domain. **The uninterrupted ideal bath cannot realize the early history of the relaxed obstruction.** This qualification matters even at the latest allowed start.

## Entropy and the two expansion tests

I reran the [rate calculation](../../experiments/clock_thermal_rate.py) at the specified revision and the 603, 605 and 617 calculations with one numerical thread. No survey data entered. The 96-to-192 node maximum relative movement was 7.938×10⁻¹². That is a convergence check, not a certified quadrature error. As a separate check I integrated over y=(E−mₑ)/T from zero to infinity by adaptive quadrature and used bisection for the temperature. With e=y+mₑ/T and q=√(e²−mₑ²/T²), the pair contributions to (ρ,p)/T⁴ have integrands (2/π²)(e²q,q³/3)/(exp(e)+1), including both charges and spins.

Write P=π²/15, N=7π²/40 and R=10.75π²/30. The electromagnetic comoving entropy is 4P T₀³/3 after the split. At the split it fixes u=a_D T_D through the **massive** electromagnetic entropy (ρ+p)/T. I get a_D/b=.559169397813 and u/T₀=.714242312608. The massless-electron value (4/11)^(1/3) would change this normalization. Add the neutrino entropy 4N u³/3 once to evolve the coupled fluid backward. The hot limit then has (aT)³=(P T₀³+N u³)/R. The cold comoving energy is P T₀⁴+N u⁴. Converting H from MeV to eV gives limiting h=.9085105743 and .9972556553.

| x | Tγ (MeV) | Tν (MeV) | Ha²/Hᵣ |
| --- | ---: | ---: | ---: |
| .3 | 5.59033618 | 5.59033618 | .9085996074 |
| 1 | 1.67995095 | 1.67750819 | .9094703196 |
| 1.2 | 1.40125208 | 1.39792349 | .9098765346 |
| 1.5 | 1.12288956 | 1.11833880 | .9106038597 |

Both entropy laws give Tγ=Tν=T_D at the join. On each side conservation gives dρ/d ln a=−3(ρ+p)<0, whereas d(a⁴ρ)/d ln a=a⁴(ρ−3p)≥0 from the positive pair mass term. Continuity extends both orderings across the join. Thus H decreases while h increases. The .99 floor at A=.3b fails, the .9 floor at b passes, and the entire onset interval including its preparation lies within [.85,1.05]. The [603](../../research/603-clock-offset-finite-past.md) lapse ceiling on [A,b] only needs h≥.5.

**Attempt to combine the hypotheses.** For [617](../../research/617-clock-boost-energy.md), λ≥1 forces a₀≤k/H_I=1.472882×10⁻¹⁸. Extrapolating this species list gives H≥.90851 Hᵣ/a². The ceiling H≤2H_I with H_I=1.465773×10⁻¹³ eV would require a≥6.5396×10⁻¹². Even at λ=1 the extrapolated H(a₀)/(2H_I) exceeds 1.97×10¹³. This quantifies the caveat in 622. A different earlier phase must intervene to apply 617 to a history ending in this bath. No inference about a real high-temperature species list follows. The finite interval in 623 starts safely after this conflict.

## Relaxing the force and recomputing the probabilities

In [615](../../research/615-clock-boost-inhomogeneous.md) the early lower bound is on H in the lapse, in units Hᵣ/A². It bounds the force integral from above. At fixed λ the first doubling instead uses the upper H ceiling for its minimum duration, the positive field excursion and the pointwise normal energy. In particular the two fast-region moments integrate π/v and πv² against the same N da dx. Hölder gives the powers 2/3 and 1/3 without an extra inverse floor. The factor (2a₀/A)³ is fixed by λ. Changing .99 to .85 therefore increases only the integrated force allowance to at most 2×1.1×1.035×1.000052/.85≈2.678963.

At λ=1 the rounded majorant evaluated at p=3.4 gives 3.214933834. Its ratio to p decreases for p>0 and larger λ only helps. Since 3.4<10.4, the displacement allowance in 603 is unchanged. Only the initial gradient term scales by 3.4/2. I independently grouped signed modes by (n₁,|n|²) over 64≤|n|²≤1013, obtaining 132940 modes, σ=7.89452867×10⁻³⁵ eV², variance ceiling 5.51733869×10⁻⁶ and threshold .702248987 before conservative rounding. With gap Δ=√(2/π)−.70225 and variance bound V=5.518×10⁻⁶,

    .000284 + V/(V+Δ²) = .00088696211  (Cantelli)
    .000284 + V/Δ²     = .00088732589  (looser replay)

Both clear .00089. This is an upper bound on existence of an increasing timelike history for the prescribed **final** field at b, allowing realization-dependent velocity and geometry. No independence from the field envelope is required.

For the [605](../../research/605-clock-offset-boost.md) event, the same sums give rms bounds .000053853 for Z and .179989 per G component allowing V(t_i)≥.99999ρ⋆. Counting conjugate pairs once as random variables, the two Chebyshev costs are .000216042314 and .000067406409. The Maxwell tail after the spatial covering adds .000000207782. Their sum is .000283656506 rounded up. In 623 these are **initial** coordinate fields assigned at .3 with U=0. Physical gradients acquire S/x and the comparison speed acquires S/x³. Rescaling the coordinate noise again or charging the independent curvature event from 621 would change this test. A constant field has probability zero. Thus success exceeds .999716 for this distinct preparation. The two probability statements do not describe successive events of a common evolution.

## Uniform onset and possible small margins

With proper speed as the velocity variable, dividing the proper-time equations by dx/dτ multiplies each 605 right side by 1/h. The potential still uses its original W. The spatial flux commutes with h(x), and time integration never differentiates h. In s=ln(x/.3) the worst differentiated coefficient in units of κ is (2/.3+4×1.5³)/.85=23.7255 rounded up. Thus 25κ<.01 and the minimum analytic radius is .03390562. The initial norm below 148 and integrated source give M<159.150 and |ΔZ| in the weighted norm below 4.927×10⁻⁷. These improve both bootstraps. Even S²×200²/.3⁶<4×10⁻⁴⁸, leaving ample binomial margin for F and its inverse. On a smaller common radius the projected solutions have uniformly bounded time derivatives and vanishing Fourier tails. Passing through the integral equations gives a spatially analytic solution with continuous x derivative even for merely continuous h.

At zero radius the derivative loss κ×160/(.0339 exp(1)) is .010818 rounded up, or below .018736 with a √3 trace. The stated .012 and .020 allowances survive the binomial corrections. Taking the slowest positive acceleration and largest adverse divergence independently yields

    |G| ≤ 1.8 + .012(1/.3−1/1.5)/.85 < 1.837648,
    U/x² ≥ 1.2×.96/1.05 (1.2³−.3⁵/1.2²) − .020×1.5/(3×.85) > 1.882246.

The positive term increases with x. Multiplication by F cannot consume this gap. This suffices simultaneously for all positions and x in [1.2,1.5] on the same field event. It gives neither an exact first crossing nor permanence. Allowing a spatially varying lapse or changing the potential with the bath would require new estimates.

## Prior art, relevance and judgments

[Grohs and Fuller](https://arxiv.org/abs/1706.03391v2) analyze finite electron mass and entropy transfer. [Froustey and Pitrou](https://arxiv.org/abs/1912.09378v2) quantify incomplete decoupling beyond the model here. [Babichev, Mukhanov and Vikman](https://arxiv.org/abs/0708.0561v1) give the k-essence effective geometry. [Fournodavlos](https://arxiv.org/abs/2104.03771v2) shows loss of timelikeness in a regular massless scalar development with positive Λ, in the opposite direction to this onset. I found no matching uniform finite-interval probability result for this reconstructed potential in those works. Retain both notes because they expose a failed input and identify which conclusions survive its correction. The thermodynamics is standard and the uniform estimate extends an existing argument. No priority claim is warranted.

**Empirical viability.** The ideal bath tests a normalization. The two local-scalar results constrain synthetic preparations. Comparison with flat ΛCDM on actual abundances and perturbations remains open. Neither the coupled thermal Einstein evolution nor a production law satisfying the earlier ceiling has been shown.

**Predictive superiority.** A GR scalar with identical action, background and data gives identical inequalities. There is no withheld outcome or demonstrated gain over flat ΛCDM. The compact model requires a clock throughout and cannot inherit the initial spacelike phase.

**Explanatory superiority.** Unsupported for this proposal. Give both sides the same gravity, plasma species, thermal normalization and split. GR supplied with the same minimally coupled square-root degree of freedom, reconstructed potential and scales, box, displacement, Gaussian band and either set of momentum and history assumptions recovers each conclusion. Flat ΛCDM supplies a vacuum density and needs no rolling preparation. The force generates motion from rest while leaving the rest state and its epoch imposed. Reopen for a physical preparation and thermal matching that determine these data and control the coupled evolution.
