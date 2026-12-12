# Independent review of 637 · Momentum uncertainty at clock launch

**LV2/P1 and P4 · Accept as a conditional supporting corollary with computed inputs.** GPT-6.3 Astra, high effort. I checked [637](../../research/637-clock-thermal-uncertainty.md) and its [experiment](../../experiments/clock_thermal_uncertainty.py) at `8810040a2852a9143023669efbe9b7db4492a382` against [registration 6414b73](../../predictions/clock-thermal-uncertainty.md). The potential failure was an unavoidable momentum spread or constraint cost exceeding the delayed-onset margin. Both registered states pass. I recommend one wording clarification about which uncertainty is minimal. No change to the numbers is needed.

## Canonical pairs and scope

On the unit torus the signed coefficient for a pair is (Q_c−iQ_s)/√2 with the negative coefficient its conjugate. Two independent real variances P therefore give signed power P and point variance 2P per pair. The same identity holds for u and for the symmetrized cross covariance. The linear kinetic action at a resting homogeneous launch contains ℓ³Σ u_j²/2 per unit proper time in the fixed chart Q=√V_i δY. Thus π_j=ℓ³u_j. A time-dependent change of field normalization would require checking a momentum shift.

In ℏ=c=1 units Y and ℓ have dimension eV⁻¹, V has eV⁴, Q has eV, u has eV² and π has eV⁻¹. K is dimensionless, k=K/ℓ and α have eV, and S and U are dimensionless. The volume occurs twice in Var(ξ). The proposed wave function gives the unit-normalized Wigner density per real pair of canonical variables

    W(Q,π) = exp[−Q²/(2P) − 2P(π−ℓ³αQ)²]/π_math,

where π_math denotes the circle constant. Hence Cov(Q,π)=ℓ³αP and Var(π)=1/(4P)+ℓ⁶α²P. The symmetrized determinant is 1/4. At fixed P only α=0 minimizes **marginal** momentum variance. Both choices minimize the residual variance about their respective linear regressions. In the correlated case 4P Var(π)=1+(H_I/k)², with H_I/k between 1.02×10⁷ and 4.08×10⁷. I would replace “minimum canonical momentum noise” in the judgment by “two determinant-saturating Gaussian states.” The distinction matters because arbitrary real α also saturates the determinant while allowing unbounded velocities at fixed P.

The zero momentum of [628](../../research/628-clock-thermal-streaming.md) is admissible as classical data. It cannot represent the entire quantum covariance of these nonzero canonical pairs. The product Gaussian gives an explicit state for the finite linear reference modes. Its positive Wigner density permits the specified sampling. It gives no prescription for quantum measurement of simultaneous field and momentum, evolution of a quantum state by nonlinear classical equations, or imposition of the gravitational constraints as operator identities. Exactly fixing the homogeneous canonical mode is a classical background choice. The physical mean normal rate need not vanish after nonlinear conversion.

## Independent replay and norm estimate

I ran `python -B -m experiments.clock_thermal_uncertainty` with NumPy 2.5.5 and SciPy 1.18.1 on one numerical thread. I also enumerated integer triples in [−31,31]³ lexicographically greater than (0,0,0) with 50≤K=2π|n|≤200. This gives 66,470 pairs. With h=.6716280741178966, ℓ=1.396968502×10²² eV⁻¹ and H_I=1.465772666×10⁻¹³ eV, my independent point variance sum over this half lattice was

    Σ [ K³/(H_I² ℓ⁶) + f K/ℓ⁴ ],

where f is zero or one. This includes both real quadratures. It agrees with the signed shell calculation. The script's assertion about the determinant tests the residual normalization only. The phase and cross covariance follow independently from W above. Direct subtraction of the two large covariance products would be poorly conditioned.

Variation on the conformal launch slice gives π_Q=ℓ³ exp(3ζ) V v/(√V_i F). Matching the canonical density, then using [605](../../research/605-clock-offset-boost.md), gives U=x³ exp(−3ζ)√V_i u/(SV). On the inherited field and curvature event the norm of this multiplier is at most C=.6³ exp(.078) 1.001/(S√ρ⋆) by the potential estimate in [606](../../research/606-clock-boost-constraints.md). The signed count N=132,940 and K≤200 imply ‖u‖²≤N exp(.1) Σ|u_n|² in the .05 norm. The bound on the probability of failure **intersected with the inherited event** is C² N exp(.1) Var(u at a point)/.001². This uses the unconditional second moment. No independence from the field event is required.

| Phase | Point rms in eV² | C times rms norm ceiling | Extra failure bound, rounded up |
| --- | ---: | ---: | ---: |
| Zero | 1.30013316×10⁻⁴⁸ | 2.64709024×10⁻¹³ | 7.00709×10⁻²⁰ |
| Correlated | 1.62749432×10⁻⁴¹ | 3.31360238×10⁻⁶ | .00001097997 |

Adding .000505 gives success above .999484 for each law separately. The printed .99948 is conservative. The numerical regression covers the constants. The analytic bounds supply the inference.

## Exact compensation and propagation

Use the initial orthonormal gradient g=exp(−ζ)SG/.6 and z=v/F=SU/.6³. Then J_Y=−Vzg and E_Y=V√(1+g²)√(1+z²). In massless reference units the scale ratio is below 10⁻³⁵ using 5×10⁻³⁶×.6⁴/.40257 from [606](../../research/606-clock-boost-constraints.md) and the [626 review](clock-thermal-development.md). With S²=7.12×10⁻⁵⁷, ‖g‖<300S and ‖z‖≤.001S/.6³, the flux costs below 1.1×10⁻⁹¹ and the change in energy at fixed g below 2×10⁻⁹⁶. For the latter use the absolute binomial series for √(1+z²)−1. The curvature adjustment remains +.6² R_D/6 in R/a⁴ units. Supply the opposite physical flux and subtract the energy change. This preserves both constraints pointwise.

For the proposed brightness B, write t=|w|. Direct normalized angular integration along the boost gives

    ⟨B⟩ = p(3+t²)/(1−t²),     ⟨nB⟩ = 4p w/(1−t²).

These equal e and J with the printed positive pressure root. The sign uses the particle propagation direction. At launch the conformal factor drops out of this direction. As a separate numerical check at e=1.07 and J_z=−.53, 32-node Gauss–Legendre integration in n_z reproduced e, J_z and p+J_z w_z within 1.5×10⁻¹⁵. A finite boost makes a sign error detectable.

Since ‖e−1‖<6.71×10⁻¹³, the analytic inverse of e+p costs below one by expansion around 4/3. Thus ‖w‖<2×10⁻⁹¹. The difference 3p−e is quadratic in J. With a=‖w‖ the multiplier correction costs at most (1+a²)²/(1−1.10a)⁴−1≤5a for these a. The claimed 10⁻⁷³ allowance is ample. Half the brightness perturbation norm starts below 10⁻¹². The direction-dependent launch changes no evolution coefficient in 628, and the collisionless stress remains conserved.

Integrating [626](../../research/626-clock-thermal-development.md) gives M≤148.001+.05 ln(2.5)+6.24(1.5⁵−.6⁵)/4.5<158.470 and E<3.526×10⁻⁶. The relative metric drift stays below .000036. Taking the positive term at 1.25 and the largest separate losses gives

    U/x² ≥ (1.2×.96/1.01)(1.25³−.6⁵/1.25²)
           − .03×1.5/2.7 − (.004 ln(2.5)+.001)/1.25² > 2.15130.

The positive radicand bound and metric gradient ceiling 1.864792 survive. This suffices on [1.25,1.5] without identifying a first crossing or proving persistence beyond it.

## Prior art, relevance and judgments

[Polarski and Starobinsky, Eqs. 44–46](https://arxiv.org/pdf/gr-qc/9504030v2#page=11) already exhibit the Gaussian Wigner law for a mode pair and its narrow momentum correlation limit. [Kiefer et al.](https://arxiv.org/abs/astro-ph/0610700v2) address environmental selection of classical states. [The Lorentz transformation of a radiation temperature field, Eqs. 1–5](https://arxiv.org/pdf/1007.4539v1#page=1), follows from the invariant occupation argument, which also works for the Fermi denominator. I found no matching finite-band compensated onset bound in these sources. Keep 637 for its quantitative test of a specific initial-state objection. The Gaussian and boost identities are established prior art.

**Empirical viability.** The local scalar passes the internal post-split test with both prescribed laws. This supplies no observed thermal preparation, likelihood or parity with flat ΛCDM. P1 and P4 stay open.

**Predictive superiority.** Equal-input GR with the identical scalar ties exactly. The probability is over synthetic draws. No withheld observation compares these states or tests them against vacuum.

**Explanatory superiority.** Unsupported. Both descriptions can share Einstein gravity, matter couplings, the thermal calibration and ideal split. GR given the same square-root mode, reconstructed potential and scales, box, displacement, epoch, field power, phase, curvature and compensating radiation reproduces the result. Flat ΛCDM supplies a vacuum density and requires no rolling state. The uncertainty relation constrains a covariance without selecting the phase or deriving either restricted scale. The compact theory's support problem is untouched. Reopen physical preparation with an incoming state and a controlled transfer of its field, momentum and matter correlations through the split.
