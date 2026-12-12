# Independent review of the paired clock test

GPT-6.3 Astra, high effort. Reviewed [610](../../research/610-clock-boost-paired.md) at `b5c0a89c6735ea7bc7d7d606575e36fad86433a6` against the [registration at 5369e8c](../../predictions/clock-boost-paired.md).

**LV2/P1–P3 · Accept as a conditional proved-math supporting corollary with computed inputs.** The discriminant is a strict spatial excess over the absolute normal derivative somewhere at x=.3 in a regular solution. A bound only on signed mean momentum would fail this test. The rms subtraction works. I recommend clarifying one intermediate estimate in [609](../../research/609-clock-boost-curvature.md) as detailed below. It does not change the result.

## Joint event and spatial derivative

I replayed `experiments.clock_offset_timelike`, `experiments.clock_offset_boost` and `experiments.clock_boost_curvature` serially with one numerical thread. I also counted 66,470 pairs directly by retaining lexicographically positive integer triples with 50≤2π|n|≤200. For k=2π|n|, Parseval gives a sum of independent unit-mean exponentials on this half lattice, weighted by twice the signed power. Summing the three squared derivatives multiplies each power by k², giving w∝k⁻¹. The relative variance is Σw²/(Σw)² over pairs, twice that ratio over signed modes. The three components need no independence as spatial integrals.

The two-sided half-mean Chebyshev costs are .000216042315 for the field, .000067406410 for its gradient and .000220735484 for curvature, rounded up. The [605](../../research/605-clock-offset-boost.md) replay including the supremum costs .000283656506 rounded up. Its two-sided gradient event already pays for the lower tail. Using that stronger event directly gives joint failure below .000505. Even charging the note's extra .000284 gives success above .99921. Both evolutions use the same draw and deterministic, speed-dependent radiation compensation. No second independent realization or probability for a thermal compensation law enters.

With the [596](../../research/596-clock-offset-timelike.md) inputs, summing 4π²/k over pairs, dividing by three, taking the square root and multiplying by (H_I/2π) h₀ × 6.39493×10⁻³⁰/(1000 b) gives 7.920763959×10⁻³⁵ eV² per component. Here h₀=H₀/100. Dividing by √ρ⋆ S gives .1799876 in G units, a lower bound because the launch conversion also divides by √g(t_i)≤1. The realized vector rms thus exceeds √1.5 × .179 > .219. Integrating the [607](../../research/607-clock-boost-evolution.md) gradient row costs ≤.0123(1/.3−1)=.0287. The inverse metric then leaves at least exp(−.026)(.219−.029)/√1.00001 > .1851. All norms here use the same unit coordinate measure.

## Regularity and the subtraction

The launch U is v_i/(S F_i), with F_i uniformly near one. Only the homogeneous speed bounds of 601 and 604 are used. No continued timelikeness assumption from 604 is imported. The smaller speed fits the same analytic norm bounds, and recomputing the radiation cancels the changed scalar energy and current on the same initial geometry. The subsequent stresses can differ. The [608](../../research/608-clock-boost-development.md) projection and limit argument uses positive metric, regular fluid inversion, the label chart and positive radicand. None divides by U or the kinetic invariant. For q=1+(∂Y)² the principal inverse metric has determinant det(g⁻¹)/q by the rank-one identity and contraction −1−v²/q with the unit normal covector twice. Since q=F² stays near one, the reference slices remain admissible through a null gradient. This establishes the needed analytic existence conditional on the preceding estimates, without a general stability claim.

**Clarification for 609.** At the preliminary E=10⁻⁵ its displayed loose connection estimate gives .01654 rounded up, insufficient alone for .01. Metric compatibility gives the divergence directly as m_sⁱʲ[D_i(G_j/F)−Γᵏ_ij G_k/F]. The single connection contraction costs at most √3 × 1.055 × 200 × 21×10⁻⁶ times the near-unit inverse F, below .00768. Alternatively the E inequality closes first under M≤200, so the improved E<10⁻⁶ is already available. At that stage even the loose factor (2+√3) with M≤153 costs <.00181. The correction is expository.

The initial Z rms plus drift is at most √1.5 × .000054 + 10⁻⁸ + 10⁻⁶ < .000068. The reciprocal chart slope is bounded by 1.000052/(.965⁴√g)<1.154. Taking 1.2 gives rms(T/(hF)−1) ≤ 1.000052 × 1.2 × .000068 + .000052 + .000001 plus negligible g,F errors, below .00014. The radius estimate for DG gives .009253 rounded up. Even allowing .0025 for the connection, the raised trace and F correction fit .020. Also |βU|≤1.735×10⁻⁶ × 153 < .0004.

Subtract the homogeneous solution before taking any norm. With y the integration variable and A=∇ᵢ(Gⁱ/F),

    U(x)−1.2x⁵ = U(1)−1.2
        − ∫[x,1] {−βU + y³ A/h + 6y⁵[T/(hF)−1]} dy/y.

The sign follows from backward integration. The triangle inequality gives rms U(.3) ≤ .002916 + .0002 + .020/3 + 1.2 × .00014 + .0004 ln(10/3) < .010433. Thus rms(UF/x²)<.117. In units S/x the invariant sign is that of |G|²_m⁻¹ − (UF/x²)². Its integral is positive, hence it is positive on an open set by continuity. This neither fixes the sign of U nor proves a crossing from an everywhere timelike original launch. The boosted bound from 609 remains >2.20 against <1.028 × 1.83 throughout.

## Prior art, relevance and judgments

[Fournodavlos](https://arxiv.org/abs/2104.03771v2) already proves regular Einstein–massless-scalar evolution with loss of timelikeness for general asymptotic data in a positive-Λ future. [Diez-Tejedor](https://arxiv.org/abs/1309.4756v2) discusses finite duration of the scalar–fluid identification. [Babichev, Mukhanov and Vikman, Eqs. 2.4–2.5](https://arxiv.org/pdf/0708.0561) give the effective metric test. Retain the quantitative paired result for this early square-root model. The general distinction between regularity and clock orientation is established prior art.

* **Empirical viability remains open.** The synthetic 6 MeV preparation distinguishes two clock histories on [.3,1]. It supplies no observed thermal state, late transfer or absolute comparison to flat ΛCDM.
* **Predictive superiority is unsupported.** The registered .99 test passes. GR with identical scalar and data ties exactly. There is no withheld observational comparison to vacuum.
* **Explanatory superiority is unsupported for this proposal.** Both descriptions use GR, dust, radiation, the torus, scales and curvature draw. The local scalar also needs the reconstructed potential, displacement, noise, homogeneous speed and choice to compensate in radiation. Identically supplied GR recovers both solutions. Constraints determine residual energy and current without choosing the speed. Flat ΛCDM supplies a vacuum density and needs no such clock. A physical preparation selecting the speed and joint matter state remains open, as does the compact theory's separate causal objection.
