# Independent review of the finite-abundance growing mode

**LV2/P1 · Accept the fifth-power result as a conditional proved-math supporting corollary. Correct the angular-tail sentence in [495](../../research/495-gravitating-growing-mode.md) before publication.** The hatted hierarchy has a source missing from the claimed 1/12 tail estimate. A direct 1/4 estimate below proves physical angular convergence without changing the fixed point, launch bound or endpoint constants. The clock has a signed two-sided estimate. The Weyl estimate is one-sided in magnitude and permits zero.

I reviewed the working notes over `673ed2fee55dd010b4ba0edcf60ea79c1945ad37` as GPT-6.3 Astra at high effort. My assignment was to challenge the branch construction, radiation bounds, constraints and endpoint inference. Working SHA-256 digests were

* [495](../../research/495-gravitating-growing-mode.md) `057597917f5cdec21793b4e6d5b779cf36102c6c16366c1c1f350199d21fc460`
* [494](../../research/494-collisionless-reset.md) `88009afc5fa3748c823718fec8bbfe50421840fdd2e0f4cab2937acfadc672fc`
* [493](../../research/493-gravitating-gradient-reset.md) `cdbd2642ce61c7fee2c87374d525135666f795c78c5d9194a6fa721f23f13a00`

I used [450](../../research/450-collisionless-clock-margin.md), [454](../../research/454-finite-collisionless-clock.md), [491](../../research/491-growing-entropy.md) and [492](../../research/492-gradient-reset.md) at the base revision. The numerical challenge below is a single-thread retrospective diagnostic of the tail sentence.

## Reference and fixed point

Take a nonzero scalar harmonic in flat expanding Einstein gravity, the separately conserved rolling material of [409](../../research/409-finite-abundance-matching.md), ideal and collisionless massless radiation in constant fractions 1−f and f, and Ψᵢ=+1. Drop an absent species. Here t=k/(aHᵣ)∝a, K=t√(1−β), R=R(1)t⁴ and x=x(1)t⁶ with both endpoint inputs positive and ≤10⁻⁴. Only the reference has t=kη. Match at equal scale factor. Write λ=10⁻⁴t⁴ for the divisor in 495.

From 450, summing even powers on t≤1/2 costs at most 1/4 for the order-two coefficient and (2/3)/16 for each quoted higher-order multiplier. The potential and slip excursions are below 0.01880 and 0.01313. The dark velocity and y have magnitudes below 0.515 and 0.542. At the proposed radiation bootstrap bounds, damping two gives a multipole supremum ≤(8/15+0.3)/2. Integrating B′ gives 2t²/3 for its excursion. Hence each velocity differs from 1/2 by at most 1/24+0.042+0.014+0.075<0.173. This closes including the individual velocities, which a constraint on their mean alone would not control.

In the difference problem |K²−t²|≤t²λ, |K−t|≤tλ, α≤0.0003λ and e≤2λ. In particular the velocity shear costs (1/8)1.5, the radiation density source costs at most (10+1)/3, and the inhomogeneous streaming costs at most 0.5·0.6. The physical derivative in the y equation is ΔΦ′/λ=Φ̂′+4Φ̂. Substitution of the momentum equation bounds this by 33.501. The direct dark source on the reference costs at most (8+8+1+8)0.6. Dividing all six forcing bounds in the table by radius times minimum damping gives upper bounds 0.758, 0.230, 0.474, 0.769, 0.822 and 0.680 respectively, including the affine terms.

Thus on bounded continuous functions of ln t with the weighted component supremum and bounded angular sequences, the diagonal retarded integrals preserve the ball and the linear operator has norm <0.823. The past boundary term vanishes for every bounded hatted solution, so uniqueness extends to the entire stated uniform O(t⁴) class. Ordinary continuity of the streaming operator in operator norm gives a classical solution. Componentwise asymptotics without uniform control of the multipoles would require a separate argument. The construction does not select this branch from all possible primordial states.

## Angular objection and repair

Let A be the nearest-neighbor streaming stencil of absolute row sum one for ℓ≥3. At those orders the hatted row is

    T̂′ + 6 T̂ = K A T̂ + [(K−t)/λ] A T₀.

The final term prevents the proposed homogeneous 1/12 recursion. If Hₘ and Jₘ are the joint suprema over ℓ≥m and 0<t≤1/2 of the hatted and reference moments respectively, the available estimate is Hₘ≤(Hₘ₋₁+Jₘ₋₁)/12. The table already pays for this source. Only the subsequent tail argument drops it.

For a direct replacement, take Uₘ to be the analogous supremum for the **full** T. Then T′+2T=KAT above the quadrupole. Boundedness at the past endpoint and K≤1/2 give Uₘ≤Uₘ₋₁/4 for m≥3. The reference obeys the same estimate. This proves absolute angular convergence with any fixed polynomial weight, including the 2ℓ+1 brightness multiplicity. Even the joint maximum of Hₘ and Jₘ contracts by at least this much. On the finite subsequent interval streaming is bounded in each polynomially weighted sequence norm, and the reset changes only monopoles. This controls an angular brightness perturbation. A microscopic momentum spectrum or a nonlinear positive distribution requires additional input.

As a check on the objection I evolved the reference and the divided differences jointly with ordinary RK4 in ln t, f=1 and R(1)=x(1)=10⁻⁴. I used the physical densities d, δⱼ, evaluated (K−t)/λ as −t(β/λ)/(1+√(1−β)), and set the next moment above the cutoff to zero. Initialize the reference at its limiting constants. The hatted limiting values follow by setting the divided derivatives to zero at t=0. With z=−10/(315+12f), g=(1−3fz)/7 and b=(16−28g)/84, they are T̂₂=z, ŵ=g, Φ̂=−g, δ̂ⱼ=−4g, v̂=b, d̂=3b+g−1 and zero higher moments. For (start, cutoff, steps)=(−12,9,1600) and (−20,16,6400), sampled H₃/H₂ was 0.09443936 and 0.09443932, both above 1/12. This diagnostic supports removing the stronger claim. The analytic repair is independent of the truncation.

## Einstein closure and independent cross-check

Write r=1−β and use bars for the energy-weighted radiation means. The massless dipole is 4Kwν/3, shear F₂/2 and K²(Φ−Ψ)=3rfF₂. Thus the 3fT₂ slip and 8rwν/15 quadrupole forcing are consistent. With d=y−4v define

    Q=2r w̄+αv/2=Φ′+Ψ,
    C=2K²Φ+6Q+3rδ̄+αd.

Differentiation using r′=−2er, α′=(1+9s−2e)α, (K²)′=2(1−e)K², the Euler and continuity rows and the slip gives C′=(1−2e)C. In particular the shear in 6Q′ cancels the gradient slip. Equivalently (C/r)′=C/r, consistent with an unnormalized density residual proportional to a⁻³. The reference has C=0 and the finite residual is O(t⁴), excluding a nonzero multiple of t in C/r. Simply requiring C→0 would have allowed this spurious mode.

An independent shortcut is already available in 454. Its matched-launch limit is O(R+x) from the same reference in all these variables, hence belongs to this unique class. Its Dⱼ=Bⱼ/4, so its radii yield

    |E−E₀| ≤ [3(0.6+4)+6+4·4](R+x) ≤ 0.004475 t⁴.

This improves the sufficient 0.0068 t⁴ of 495. The new value of 495 is applying that control to the actual compensated displacement and its remnant. Existence of a finite growing branch was already addressed in 454.

## Launch and transfer

In the reference, E′=12I+t²(v−w̄) with I=y−v. From 450 and 491, 6I₂=−0.36−0.096f and the integrated error is at most (12·0.0069+0.288)t⁴/4. Using even the looser finite correction gives

    0.335125 ≤ −E(u)/u² ≤ 0.480875,     0<u≤1/2.

The common radiation contrast change −FD/ρᵣ cancels the dark contribution to C since F/ρᵣ=α/(3r). All velocities and higher moments are fixed, so ΔQ and ΔS vanish and k>0 forces ΔΦ=ΔΨ=ΔΦ′=0 initially. Setting the new E to zero gives D=E/(1+3F/(4ρᵣ)), with F/ρᵣ=Rx s³ᐟ²≤10⁻⁸. This proves the claimed loose interval 0.31<−D/u²<0.505.

For the transport check, α₀=3Rx grows as t¹⁰ and L=α₀D(u/t)³ grows as t⁷. Thus 494 starts at B=−s³ᐟ²/3 in scaled units. The radiation and metric faces have forcing ≤1.06, 1/3, 0.595 and 0.146 in units of the dark maximum M, below their damped radii. Hence |ΔΨ/L|≤0.26M, |ΔΦ′/L|≤1.26M and |ΔW/L|≤0.23M. In 493's scaled dark equations the integrated perturbations cost at most (0.000401+0.002801/5)M/4 plus one tenth the velocity error in that row. This gives velocity error <0.000269M and y error <0.000835M, hence M<1.001. The test interval 0.143<V₀−Y₀<0.229 of 492 survives with total error <0.00111. Therefore 494's signed transfer and Weyl estimate apply. The lower clock product is 0.141·0.31=0.04371 and the common upper product is 0.231·0.505=0.116655.

The sign refers to reset minus regular per unit positive initial Ψ at t=1, the radiation-only horizon ratio. It is neither a pointwise spatial sign nor a bound valid at every intermediate time. A change in initial velocity, relative composition, or incoming shear changes the problem. This result supplies no uniform lower bound for Weyl error.

## Prior art, relevance and judgments

[Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072v1) give the Einstein and kinetic conventions. [Bashinsky and Seljak](https://arxiv.org/abs/astro-ph/0310198v3) develop the shifted radiation variables and free-streaming dynamics. [Weinberg](https://arxiv.org/abs/astro-ph/0302326v1) treats the long-wavelength adiabatic solution. [Ballesteros and Lesgourgues](https://arxiv.org/abs/1004.5509v3) study initial-state attraction for nonadiabatic dark fluids with constant equation of state and sound speed. I found no corresponding signed, uniform finite-launch coefficient for this rolling law in these sources. The narrower contribution is worth recording as an initial-data error bound, with no priority claim for the method.

* **Empirical viability remains open.** The comparison controls the linear clock and metric errors relative to one regular solution. It does not establish a physical EFT launch, collisional or massive transfer, nonlinear stability or a measured spectrum.
* **Predictive superiority is untested against flat ΛCDM.** Its vacuum has no corresponding rolling clock. No validation observation was used. GR with identical material and data ties on both transfers.
* **Explanatory superiority is unsupported here.** Both descriptions use the same Einstein constraints, minimal couplings, rolling constitutive law, plateau and transition scales, radiation density and fraction, harmonic, normalization, asymptotic branch and compensated reset. Neither derives a primordial preparation, permitted start time or probability law. The bound removes an uncertainty about transport for that choice.
