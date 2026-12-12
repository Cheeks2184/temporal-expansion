# Independent review of note 603 at 6251b3ec1d89d1489c590b46376d5f6b08986fe9

GPT-6.3 Astra, high effort. **LV2/P1–P3 · Accept as a conditional proved-math and computed supporting corollary.** I checked [603](../../research/603-clock-offset-finite-past.md) against [registration a104329](../../predictions/clock-offset-finite-past.md). The registered one-axis test gives a success upper bound of 0.000048093, below 0.01. A free spatial profile at A, an incorrect multiplicity for a real field, or conditioning the Gaussian law on a small launch could have defeated the argument. None does. Keep the sensitivity statement about doubling the momentum cap specific to the one-axis test.

## Finite endpoint and physical hypotheses

I used the [local action](../../research/576-clock-local-tracker.md) and [602 conventions](../../research/602-clock-offset-past.md). The field must be smooth, periodic, source-free apart from its potential, in the positive chart with 0<Q≤1, and increasing with timelike gradient in the specified zero-shift foliation. The lapse, determinant and spatial metric bounds apply throughout the interval. The launch values are exactly affine in δq with a spatially constant conversion √V(tᵢ). A nonlinearly transformed canonical Gaussian would be a different ensemble.

Set C₀=ρ⋆√r. In the action density −Na³jV√Q, differentiation with respect to ∂ₐY gives a³jVv/√Q. Integration removes the spatial divergence. Since −V_Y=6√r Hᵣ t V √g W in [590 notation](../../research/590-clock-offset-interactions.md), the force coefficient in units C₀Hᵣd is at most 12√(1+5000·2d+50000·(2d)⁴)<12.002 for 0<t≤2d. The launch ceiling propagates backwards by monotonicity. Using the looser 13, N≤2a/Hᵣ and j≤2 gives

    P(a) ≤ C₀d [2A⁵ + (52/5)(a⁵−A⁵)] ≤ 10.4 C₀d a⁵.
    ∫v dx ≤ P(a)/(.8·.99999 ρ⋆ a³).

Positivity precludes cancellation of opposite velocities. Integrating Nv from A to aᵢ bounds √ρ⋆ ‖Yᵢ−Y(A)‖₁ in units B d aᵢ⁴ by 2·10.4[1−(A/aᵢ)⁴]/(4·.8·.99999)<6.448. The stated 11 is safe. At A the dual metric inequality gives |∂₁Y|≤√γ₁₁ |DY|<√1.2 L A v. Translation preserves coordinate measure, so the endpoint increment costs at most ℓ times this derivative's L¹ norm, and the displacement increment costs at most twice its L¹ norm. This recovers both terms with dimensions eV². Spatial geometry need not be homogeneous. The bound is tied to the specified coordinates and spectrum.

The [596 homogeneous estimate](../../research/596-clock-offset-timelike.md) at A gives P(A)/(C₀d A⁵)≤1.2·1.001·1.000001<2. This verifies a reference state only. The local potential breaks shift symmetry and permits independent initial momentum. Already for homogeneous data with j=1 the ratio is g v/(√Q √r d A²), unbounded as v approaches one. This slice example supplies no evolution to the requested launch. The reference radius ratio .198 B d⁵ A²/(300Hᵣ)=21.96204129 concerns the field label d and radiation rate alone. Neither the lapse ceiling nor the launch label supplies an upper bound on the actual curvature or a lower bound t≥d along every history.

## Independent lattice and tail calculation

I ran the [driver](../../experiments/clock_offset_finite_past.py) with python -B -m experiments.clock_offset_finite_past and one numerical thread. Separately I used Python scalar arithmetic and math.fsum over lexicographically positive triples in [−33,33]³ with 64≤|n|²≤1013. Of 66,470 conjugate pairs, 64,976 contribute to the first difference. For each pair put

    w = 1/(2π|n|³),   u = 2[1−cos(2πn₁/400)],   D = 400/(Laᵢ).
    σ² = [H_I D/(2π)]² Σ_pairs w u,
    ∫ C(x)² dx = Σ_pairs (w u)² / [2(Σ_pairs w u)²].

Here w is the contribution of the pair to point variance in units of the squared amplitude. Each of the two signs carries half that power, accounting for the 2 in the Parseval denominator. With H_I=1.46577266589×10⁻¹³ eV from [595](../../research/595-clock-offset-reheating.md), I obtain σ=7.89452866816×10⁻³⁵ eV² and ∫C²=1.51833761714×10⁻⁵.

The centered absolute value has even Hermite degrees starting at two. For correlation c each term contributes its squared coefficient times c to that even power, bounded by the squared coefficient times c². Integrating the covariance gives a variance ceiling 5.51733868941×10⁻⁶ for T/σ. The two normalized costs are .412189554097 and .001526744854. The gap below √(2/π) is .384168261852, giving a Cantelli lower-tail bound of 3.738268092×10⁻⁵ rounded up.

I used the unconditional Gaussian law. Reaching t=2d requires a positive δq excursion exceeding 6Bd⁵ since .998·.99999[32−1−3.02(aᵢ/d)⁴]/5>6.18. Cauchy–Schwarz on all 132,940 signed coefficients and Markov give an additional 132940 [H_I/(2π)]² Σ_pairs w/(6Bd⁵)² < 1.070942455×10⁻⁵. Failure of the lower chart cannot count as success. A union bound suffices even with arbitrary dependence between geometry, velocities and field. This is a necessary-event bound under the stipulated marginal law, not a probability conditional on solving the Einstein constraints. Both numerical implementations agree to the quoted precision without formal rounding certification.

## Retrospective challenge to the momentum sensitivity

With coefficient 4 replacing 2, the registered threshold becomes .82590585σ, above the mean. That one-axis calculation is inconclusive as stated. **The obstruction survives doubling if one averages the three axis tests.** This is a separate reviewer calculation, outside the registration. Let T̄ be the arithmetic mean of the three Tⱼ. By cubic symmetry the mean is unchanged and by Cauchy–Schwarz the same variance ceiling applies regardless of dependence. At A use

    (1/3) Σⱼ ‖ΔⱼY‖₁ ≤ (ℓ/3) ∫ Σⱼ |∂ⱼY| dx
                       ≤ (ℓ/√3) ∫ |∇ₓY| dx
                       ≤ (ℓ/√3) √1.2 L A ∫ v dx.

The motion term stays unchanged since 4<10.4. The new threshold in σ units is 2·.412189554097/√3+.001526744854≈.477482245. The same Cantelli and chart costs give success below .00006446. This does not remove the momentum premise or determine a sharp cap.

## Prior art, relevance and judgments

I searched for timelike-gradient loss, inhomogeneous Born–Infeld scalar evolution and covariance bounds for Gaussian spatial averages. [Felder, Kofman and Starobinsky](https://arxiv.org/abs/hep-th/0208019) study caustics in runaway tachyon evolution. [Corollary 1.6 of the massless-scalar FLRW analysis](https://arxiv.org/pdf/2104.03771v2#page=7) distinguishes loss of the fluid interpretation from scalar evolution. [Nourdin, Peccati and Yang, Theorem 6](https://arxiv.org/pdf/1812.08838v2#page=10) supply the general Hermite-rank covariance inequality. I found no direct equivalent of this finite-interval momentum and increment test in those works. Retain it because it removes the infinite-curvature extrapolation in 602 and separates [launch success](../../research/601-clock-offset-peaks.md) from preparability. The result applies to a proposed local replacement. The compact action has different equations.

**Empirical viability.** The specified synthetic 6 MeV ensemble fails the finite clock-history criterion. The rate assignment, transfer of spectator fluctuations and small initial momentum are supplied. No measured thermal history or absolute comparison with flat ΛCDM is tested.

**Predictive superiority.** GR with the same local scalar and boundary data ties exactly on this test. No withheld observable favors this preparation. Flat ΛCDM requires no such scalar clock.

**Explanatory superiority.** Unsupported. The comparison shares Einstein gravity, ordinary matter and the reference geometry. Both scalar descriptions supply the reconstructed potential and scales, one additional scalar, displacement, torus and band, Gaussian amplitude and rate prescription, affine launch map, clock orientation and endpoint cap. The bound follows equally from either description without using the gravitational field equations. A physical law fixing the admissible momentum and joint launch distribution could change the relevance of this obstruction.
