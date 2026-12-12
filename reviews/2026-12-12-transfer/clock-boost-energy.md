# Independent review of 617 · Can concentrated currents evade the energy test?

**LV2/P1–P3 · Accept as a conditional proved-math supporting corollary with computed constants.** GPT-6.3 Astra, high effort. I checked [617](../../research/617-clock-boost-energy.md) and the [replay](../../experiments/clock_boost_energy.py) at `2aa150fd2dc2872eed90e5c96ef308e8eae30ab3` against the [registration at 9c490fe](../../predictions/clock-boost-energy.md). The potential loophole was a moving, almost null concentration carrying large integrated momentum despite small field excursion. The two moments close that loophole at both λ≥100 and λ≥1 under the stated energy hypothesis.

## What the energy assumption buys

For the local Lagrangian −VF, variation gives T_nn=V(v²/F+F)=V(1+|DY|²)/F and hence a³j E_Y−πv=a³j VF>0. This is the energy seen by the chosen unit normals. A bound on the rest energy V/F would miss the boost. In reduced Planck units [Gourgoulhon, Eq. 4.65](https://arxiv.org/pdf/gr-qc/0703035) gives

    2 E_total/M² = ³R + (tr K)² − K_ij K^ij ≤ (2/3)(tr K)²

if ³R≤0. Nonnegative remaining normal energy and |tr K|≤6H_I then give E_Y≤12M²H_I². The lapse bound alone leaves tr K uncontrolled because the spatial volume factor j can vary rapidly. This geometric example is sufficient only. The proof also works on prescribed geometries with the energy bound directly imposed.

**Wording qualification.** No *independent* lower bound on F or Hessian or tilt ceiling enters. On the launch envelope V>.99999ρ⋆, so the energy hypothesis itself forces F≥V/E_max>1.83×10⁻⁴¹ and v²≤E_max/V on the first doubling. It restricts first derivatives. The argument allows concentration on sets of arbitrarily small measure within that budget. It makes no uniform statement as E_max tends to infinity.

## Normalization and adversarial checks

Keep [615's](../../research/615-clock-boost-inhomogeneous.md) positive chart, smooth increasing timelike branch with F>0, source-free equation, zero shift and unit coordinate torus. Put τ=ln(2)/(2H_I), D=A³ρ⋆S_A and dμ=N da dx on the first doubling. Since P is nondecreasing, ∫π dμ≥τP(a₀) even with spatially varying lapse. On F<1/2 the field multiplier gives

    (3/4) ∫π/v dμ ≤ R(2a₀)−R(a₀) ≤ Y_max P(A).
    ∫πv² dμ ≤ 1.1(2a₀)³ ∫dx ∫E_Y v N da ≤ 1.1(2a₀)³ E_max Y_max.

The second line uses ∫v N da=ΔY≤Y_max on each normally transported line, extending a nonnegative integrand to the full slab. A slice average of E_Y cannot be pulled through this velocity weight. For example a moving peak could correlate with v. A weaker sufficient assumption for this step is ∫dx sup_a E_Y(a,x)≤E_max over the doubling, with the supremum **inside** the spatial integral.

Hölder with exponents 3/2 and 3 on the same fast set gives ∫π dμ≤(∫π/v dμ)^(2/3)(∫πv² dμ)^(1/3) there. Divide each moment by τD before taking powers. Their upper bounds become (4ε/3)p(A) and 1.1(x/λ)³(E_max/ρ⋆)ε/S_A. The volume and S_A therefore enter the fast coefficient only to the one-third power. The other region gives 2.2(x/λ)³ε/S_A. No extra lapse, L³ or physical volume factor survives. Adding the force costs at most 2×1.1×1.035×1.000052/.99=2.3001196. For p>0 the resulting right side divided by p is strictly decreasing, so testing p=3 suffices.

## Replay and scope

I ran `python3 -m experiments.clock_boost_energy` and the replays for [603](../../experiments/clock_offset_finite_past.py), [605](../../experiments/clock_offset_boost.py) and [615](../../experiments/clock_boost_inhomogeneous.py) with one numerical thread. All passed. I also recomputed the dimensional moments before normalization with 64-digit decimal arithmetic. These are numerical checks without a formal error certificate.

* At λ=1, a₀=1.472882×10⁻¹⁸ is below 615's start ceiling 1.4222067×10⁻¹⁷ and 2a₀/A≈9.81921×10⁻⁸. Larger λ only shortens the starting scale. The ratio uses the reference geometry. It does not establish a physical horizon crossing or vacuum state in arbitrary anisotropic metrics.
* ε≈9.828422×10⁻¹⁸ and S_A≈7.5942083×10⁻³⁰ justify rounding up and down respectively. Using the replay's conservative inputs gives c≈2.74416833×10⁻⁹ and h≈.2370329723. The right side at p=3 is 2.793168454 at unity and 2.305050485 at 100, rounded to nearest. The script's sufficient ratio uses λ⁻³≤λ⁻¹ for λ≥1. It makes no minimum claim.
* Since 3<10.4, [603's spatial test](../../research/603-clock-offset-finite-past.md) retains its displacement term. The two terms for p=2 were .4121895541 and .0015267449 before upward rounding. Only the first scales by 3/2. The resulting threshold .619812 lies below √(2/π). The variance bound 5.517339×10⁻⁶ rounded up further to 5.518×10⁻⁶ and the launch allowance .000284 give .000458015402 by the looser variance-over-gap-squared bound. The union bound requires no independence or velocity prior. This is an upper bound on the probability of **existence** of a qualifying history under the specified field draw. The replay asserts the registered .01 test and uses inherited constants. The tighter .00046 prose bound also checks out.

## Prior art, relevance and three judgments

[Felder, Kofman and Starobinsky](https://arxiv.org/abs/hep-th/0208019) treat caustics in inhomogeneous Born–Infeld fields. [Felder and Kofman](https://arxiv.org/abs/hep-th/0403073) study energy concentration for runaway tachyons. Those results motivate testing concentration but do not supply this finite-interval, fixed-potential clock bound. The stress tensor, normal constraint and interpolation are standard. Retain this application because it replaces the tilt and second-derivative inputs with a local gravitationally interpretable assumption. No general priority claim follows.

**Empirical viability.** The synthetic 6 MeV boundary law rarely admits this early clock history. Neither a physical reheating realization nor the validity of the effective action throughout the interval was tested. This leaves observed viability relative to flat ΛCDM, regular nonclock evolution, later starts and the compact action open.

**Predictive superiority.** GR with the identical local scalar and preparation yields the same bound. There is no withheld observation or demonstrated gain over flat ΛCDM.

**Explanatory superiority.** Unsupported. Give GR the same square-root field, reconstructed potential and spectator scales, minimal coupling, displacement, slicing, geometry bounds, early energy budget and final Gaussian law. It recovers the entire argument. Flat ΛCDM requires its vacuum density and no such rolling state. The inequality derives a restriction on allowed momentum without deriving the preparation. Reopen for an independently justified thermal history or coupling that changes the force, energy control or final field law.
