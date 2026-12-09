# A longitudinal instability of the repaired gauged clock

**LV2/D42.** For the positive relative-flow inertia of [note 286](286-gauged-clock-inertia.md), do any inertias supporting transverse waves also yield stable longitudinal characteristics on a regular rolling background? Use the same unentrained cold compensator, η=0, positive rolling energy, γ>0 and a gravity-decoupled local patch. A growing physical root at finite k with positive transverse energy would obstruct this repair on a resolved band. This is a classical analytic test; no distance or growth data enter. The constrained material uses one multiplier. Its elimination requires keeping the clock, temporal gauge potential and material motions until their independent variations are accounted for. [Underlying constrained action](https://arxiv.org/abs/2011.06521v1) · [Gauged material currents](https://arxiv.org/abs/1107.0731)

## The scalar Fourier block

Freeze the proper background and use k>0 in the local matter frame. Write a=−w∈(0,1) in this note only, R=ρ/z², K=−2λP_X=R(1−a)>0 and Hₘ=hₘ/z²>0. These three coefficients and γ have dimension mass². In spatial Coulomb gauge use a clock perturbation P cos(kx) and temporal gauge perturbation A₀ cos(kx). Write the label and compensator physical displacements as (X/z)sin(kx) and (M/z)sin(kx). P, X and M are dimensionless perturbations here; the constitutive function P(X) of note 285 is always written with its argument. Let prime denote d/d(kτ). The perturbed multiplier equation is

    (P_h′(z)−s)(δθ̇−q A₀)+zs div ξ=0,
    q A₀/k = P′−aX,          J=k²/(e²q²).

The derivative P_h′ in the first line is with respect to its argument z. The coefficient is −1/(b²sz²), so solving for A₀ is nonsingular on the finite rolling branch. Its own Gauss equation then determines the multiplier perturbation because q(P_h′−s)≠0. Substitution in the action implements the two algebraic equations. It leaves the cold matter displacement as an independent variable.

After dividing by k² and omitting a common spatial averaging factor, the reduced real Lagrangian is

    L=(Ka X²−K P²)/2 + γ(X′−P)²/2 + Hₘ M′²/2
       + J(P′−aX)²/2 + (aR X−R M)(P′−aX).

To check its signs, the temporal quadratic coefficient before imposing the constraint is λP_h″=K/a. The spatial coefficient is −K. With λ frozen the ungauged part of the winding term is locally a boundary term. The remaining scalar coupling is −qλs k ξ A₀; the compensator adds +σₘ k ξₘ A₀. Minimal neutrality gives σₘ=−qj₀ and λs=−a j₀. Maxwell's electric energy in the Lagrangian contributes +k² A₀²/(2e²). At finite nonzero k the reduced velocity Hessian is diag(J,γ,Hₘ) in the order P,X,M. Thus the mode found below does not require a negative eigenvalue of that kinetic matrix.

## The limiting polynomial and a finite-band test

Replace the final two terms by Π(P′−aX)−D²/(2J), D=Π−aR X+R M. Varying Π gives back the preceding action. For an exponential exp(rkτ) the exact frozen equations are

    (γ−K)P−γrX−rΠ=0,
    γrP+(Ka−γr²)X−aΠ+aR D/J=0,
    −Hₘr²M−R D/J=0,
    rP−aX−D/J=0.

Their determinant is polynomial in r and continuous in 1/J, including at zero. At 1/J=0 the last equation imposes X=P′/a and the free compensator satisfies M″=0. Substitution gives L_eff=K(P′)²/(2a)−KP²/2+γ(P″/a−P)²/2. This is an efficient calculation of the leading characteristic polynomial; the finite-k field content is determined by the regular constrained system above. With y=ω²/k²=−r² the two material branches obey

    γ(1+y/a)²+K(y/a−1)=0,
    y₋=a [−(2γ+K)−√(K²+8γK)]/(2γ)<0.

For every finite γ>0 and 0<a<1 this is a strictly negative simple root. It is separated from the zero-speed cold sector, including when the other material root vanishes. At r=√(−y₋)>0 the limiting determinant has a simple zero: one eliminates X and Π by their nonzero couplings a and r and M by Hₘr². A real root of the exact determinant persists for all sufficiently large finite k at fixed couplings. Arbitrary UV extrapolation is unnecessary for a specified example.

Use units in which z=ρ=hₘ=e=q=1, w=−1/2 and γ=1/4. Then K=a=1/2, R=Hₘ=1, and B−ht²=1/4>0 in the transverse quadratic energy. At physical k=10 one has J=100. Evaluate the four linear equations in the displayed order with columns (P,X,M,Π). Opposite signs of their determinant at r=1 and r=2 put a real growing root strictly inside that interval. Its proper growth rate is between 10 and 20 in the chosen units. A material description valid to proper momenta and temporal growth rates at least 20 resolves this witness on a frozen background. A cosmological use also requires H small compared with the mode and transport through the physical interval. The perturbation has k≠0 and respects the Gauss and multiplier equations; its independent label or current perturbation prevents interpreting it as a residual Coulomb-gauge transformation.

**Decision.** The repaired minimal action with the specified freely moving cold compensator has a growing short-wave longitudinal branch for every positive finite relative-flow inertia. Transverse recovery and positive kinetic coefficients do not establish stable matter. This is a local principal-part obstruction, with one finite-resolution example; it gives no measured power or integrated amplification in a cosmological plasma. Additional operators, entrainment, a different winding charge, dissipation or a physically justified cutoff change the test and require their own equations. GR supplied with the same material gives the same obstruction. The original ungauged calibrated scalar has a different constraint system. No observational exclusion of that theory, empirical superiority over ΛCDM or reduction of the vacuum inputs follows.

The [exact rational replay](../experiments/gauged_clock_response.py) independently uses the three-coordinate velocity Hessian, antisymmetric velocity–coordinate couplings and static potential of the reduced Lagrangian. Its determinant is J times the four-equation determinant in the column convention above. At the specified witness it is −247/8 and 12595/16 at r=1 and 2 respectively.

In the strict interior γ<K of the all-wavelength transverse energy domain there is a simpler finite-k check. In the three-coordinate quadratic system let T=diag(J,γ,Hₘ), S be the coefficients of velocity times coordinate, and V the coordinate Hessian of L. The static determinant of the equations Tr²+(S−Sᵀ)r−V equals −(K−γ)(aR)²: at r=0 the P entry is K−γ and the X,M block has zero M diagonal and off-diagonal −aR. The leading r⁶ coefficient JγHₘ is positive. Hence some real growing r exists at **every finite k>0 of the frozen system** in this interior. This sign argument depends on a freely displacing, pressureless compensator. Extending it to wavelengths comparable with the Hubble radius would require the time-dependent metric and gravity constraints.

The [independent referee at 05d9619](../reviews/2026-12-09-transfer/longitudinal-gauged-clock.md) gives the complete cubic F(y), with leading coefficient HₘJγ. At γ=K its constant vanishes and F′(0)=−3aKR², so F(y)/y has a negative root as well. The all-finite-k frozen obstruction therefore includes the endpoint γ=K. At γ>K there are admissible parameters for which all three squared frequencies at a single finite k are positive; only the sufficiently large-k result is general there. For the finite witness the growing rate is 14.46843, with two oscillatory proper frequencies 1.00493 and 3.43885. The growing eigenvector has nonzero longitudinal electric field. The cold component's zero limiting speed does not imply a static mode at finite k.
