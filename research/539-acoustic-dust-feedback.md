# 539 · Does the calibrated phase survive dynamical gravity and dust?

**LV2/P2/P4.** [Protocol b628d46](../predictions/acoustic-dust-feedback.md). Restore linear Einstein gravity and pressureless dust over [537](537-acoustic-retimed-phase.md)'s exact quadratic test. Keep its k, β interval and rounded background. Use H₀=M=1 as numerical units, i.e. all inverse lengths in H₀ and densities in M²H₀², β in M². The normalized pair below is a linear phase coordinate, without assuming it is the reduced canonical pair of the gravitating theory. Overall initial amplitude may be arbitrarily small.

## Constraints and evolution

Use conformal time η, prime=d/dη, ℋ=aH and Newtonian gauge with equal potentials Φ. For each species let u=θ/k² and D=δρ/(ρ+p)+3ℋu. Unsubscripted quantities are dark and subscript m denotes dust. Define A=a²F/2, B=a²ρ_m/2, s=√(x/m) where m=1+r as in 537. The [clock-frame variation](430-acceleration-radiation-transfer.md) gives δp_rest=F s²D. The velocity frame and anisotropic stress are unchanged. See [Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072) for the ordinary conservation convention.

    −k²Φ=A D+B D_m,       Φ′+ℋΦ=A u+B u_m,
    u′=−ℋu+s²D+Φ,          u_m′=−ℋu_m+Φ,
    D′=−k²u−9ℋxD+3B(u_m−u),    D_m′=−k²u_m+3A(u−u_m).

The comoving equations follow by differentiating D, using adiabatic derivative −3x, the momentum constraint and ℋ′−ℋ²=−A−B. Conversely A′/A=ℋ(−1+9x), B′/B=−ℋ. Differentiating the algebraic potential makes the two relative velocities cancel, reproducing the momentum constraint. This avoids an independent assignment of Φ or Φ′ at launch.

## Phase variables

Let J and V be as in 537, dν=s dη, b=aJ, d=J′/(ksJ), y=−k b u and p=d y−b s D. Use T=k²u_m. The system becomes

    y′=ks p−k b Φ,
    p′=−ks y+s V y/k + 3A s y/k − d k b Φ − 3 b s B T/k²,
    D_m′=−(1+3A/k²)T−3A y/(k b),
    T′=−ℋT−A D−B D_m.

In detail (ln(bs))′−9ℋx=−ksd, canceling the diagonal p term. Also d′+ksd²=s J_νν/(kJ). In the external metric without potential perturbations the relative term in D′ is instead −3(A+B)u from the background. It yields −3(A+B)s y/k and hence the mass contribution 3a²Ḣ s y/k to the external potential. Restoring the momentum constraint gives back +3A s y/k and the T term as displayed. With Φ absent and prescribed geometry, π=−au and p is y_ν/k. Thus the initial comparison uses exactly the external normalization, but in the coupled problem p contains the rest-density datum, not just a derivative of y.

## Closing the feedback inequality

Launch arbitrary Euclidean unit (y,p) and zero (D_m,T). Put L=√(1+d²), so |D|≤L‖(y,p)‖/(bs). Let X,Y be the maximum phase Euclidean norm and dust infinity norm on the interval. Define three nonnegative integrals in η,

    α=∫ [s|V|/k + A(3s+L²/s)/k] dη,
    b₁=∫ bB(L+3s/k)/k dη,       c₁=∫ A(L/s+3/k)/b dη.

The first two bound the phase deviation from the free rotation by αX+b₁Y via variation of constants. The dust homogeneous generator has logarithmic infinity norm max(1+3A/k²,B−ℋ)<1.01 by the row sums including signed diagonal. Since H>0.5, Δη<∫₁²2 da/a²=1 and exp(1.01)<3. The dust forcing then gives Y≤3c₁X. For R=α+3b₁c₁<1 we obtain X≤1/(1−R) and an operator error at most R/(1−R), uniform also at intermediate endpoints.

The [rational replay](../experiments/acoustic_dust_feedback.py) uses the interval operations of 537, with dη=da/(a²H) and β constant through each history. Run python -m experiments.acoustic_dust_feedback. The 16×4 and 32×8 enclosures are below 0.002017 and **0.000937** respectively. Both pass the registered 1% criterion with no phase adjustment from gravity.

**Judgments.** Conditional proved-math supporting corollary with a computed enclosure. Dust was initially unperturbed in its comoving density and velocity. A cosmological growing mode has different data. No dust growth accuracy, nonlinear stability, early state or survey comparison follows. A scalar with the same stress law, initial state and metric has this transfer. ΛCDM lacks the dark launch. This supports the internal consistency of one propagation test, with no predictive or explanatory preference.
