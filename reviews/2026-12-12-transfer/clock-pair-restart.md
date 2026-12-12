# Independent review of 749 · Compensated dark restart

**LV2/P1 · Accept as a conditional proved-math supporting corollary.** GPT-6.3 Astra, high effort. I checked [749](../../research/749-clock-pair-restart.md) at `0df067fd19c643e59fa45cecbd1a37db153f6bf9` against the unchanged [registration](../../predictions/clock-pair-restart.md) at `4d13ace`. The earlier box passes uniformly. The delayed example is admissible and actually fails **both** dark readings throughout the band. I tested whether the constraints exclude that direction, whether thermal corrections invalidate the decay estimate and whether mixing with the fast mode could hide the failure. No sky data or numerical evolution entered this review.

## What is held fixed

Use two solutions of the same [745](../../research/745-clock-pair-gravity.md) equations at equal a and comoving k, with the same curvature normalization, 0<R≤1, 0<ρ⋆≤5·10⁻¹¹ eV⁴ and the [744](../../research/744-clock-pair-matter.md) ideal matter prescription. Both starts are after neutrino release. Take 0<x_f≤.07 at a_f=10⁻⁶. All perturbations below are differences per unit seed. In particular h=ΔΦ, the affine source cancels, and the dimensionless ordinary velocity is U=v̄−h with v̄=Σ_ord qᵢvᵢ/Σ_ord qᵢ. The relative reading is V=v_d−v̄. The vacuum limit has zero dark enthalpy and lacks these normalized dark data.

The difference in momentum M vanishes because q_γv_γ=−q_d B. The density contribution q_d(A−3B) cancels q_γd_γ. The coupled fluid includes the baryon response at fixed number per unit entropy, so this uses just its two available variables. Keeping the free quadrupole fixes the slip, and h=M=0 then fixes the initial derivative h′=0. A pressure jump between solutions need not vanish. This is a comparison of Cauchy data, with no demonstrated physical process that converts one solution into the other.

For a propagation check set Kᵢ=dᵢ+3vᵢ for ordinary species, K_d=I, bᵢ=dpᵢ/dρᵢ along the background and b_d=−3s. Equations [743](../../research/743-clock-pair-band.md) and 745 give, in ln a,

    qᵢ′=(2q−3−3bᵢ)qᵢ,
    Kᵢ′=3bᵢKᵢ+3(M−qvᵢ)−3σᵢ−x²(vᵢ−h).

With S=3fG₂, 3Σqᵢσᵢ=x²S. Substituting h′=−(1+q)h+S+M and x′=(q−1)x gives C′=(2q−3)C for C=ΣqᵢKᵢ+x²h. Thus C stays zero, with momentum imposed by the h row. The nonzero harmonic has zero spatial mean and permits the longitudinal label adjustment of [409](../../research/409-finite-abundance-matching.md) at linear order. Neither regularity back to a=0 nor finite-amplitude charge matching is a hypothesis of the test.

## Independent margins

- With z=a/10⁻⁶, the [matter conversion](../../experiments/clock_pair_matter.py) and [constants](../../experiments/lepton_weak_freezeout.py) give 3H₁₀₀²/(8πG)≈8.09590·10⁻¹¹ eV⁴ and ρ_m<1.142·10⁷ z⁻³ eV⁴. The floor Tν>160 eV/z implies ρν>1.1319·10⁹ z⁻⁴ eV⁴. Even using 1.15·10⁷ gives ρ_m/ρν<.01016 z.
- Conserved bath entropy gives Tγ≤T₀/a, hence y>21.75. The dimensionless trace integral has weight y²√(E²−y²)/(exp E+1) after changing variables. Dividing the bound by π²/15 gives 30y²(y+1)exp(−y)/π⁴, decreasing above 21 and below 2.266·10⁻⁶ there. Including the dark trace ≤4β in total-density units gives δ<.005082. Also ρν/ρ_photon≤21/8 and ρ_m<ρ_photon, so q_γ≥1.5(1−β)/(2+21/8)>.3. Positive q−1 keeps x≤.07.
- From β≤5·10⁻²⁰ z⁴ and ε≤10⁻³⁶ z⁶, q_d≤7.5·10⁻⁵⁶. Thus the initial ordinary norm is ≤4q_d D/q_γ≤10⁻⁵⁴D. In 745's norm the full difference starts at most D. Removing the dark columns cannot increase the ordinary signed row bounds. The scaled tail starts at zero difference and remains in c₀ under bounded nearest-neighbor streaming. This argument needs no truncation or control of an inverse power of k from solving for Φ.
- Only q_d v_d enters the ordinary rows from the dark block. Convolving the two growth bounds exp(1.5ΔN) gives ordinary norm E≤1000(10⁻⁵⁴+7.5·10⁻⁵⁶ ln 100)D<1.346·10⁻⁵¹D. Then |M|≤2E+1000q_dD, |ΔΨ|≤2.5E, |U|≤2E and |v̄|≤E. The quoted leakage allowances hold.

## Can the fast mode cancel the slow one?

The limiting dark matrix has characteristic polynomial (λ+3)(λ+8). In the stated P,Q coordinates the two residuals, including forcing, are

    P′+3P = [(9δ−x²)v+3εI+9M+x²h]/5,
    Q′+8Q = −[(4δ−x²)v+8εI+4M+x²h]/2.

The inverse rows have absolute sums 1.4 and 3.4. Thus the matrix cost is at most 1.4(2δ+x²/2)+14ε≤.02023+14·10⁻³⁶ using δ≤.006. The forcing costs <2·10⁻⁵⁰D even counting all of M as an external bounded term. Its integral after rescaling by exp(3N) is <6.667·10⁻⁴⁵D. The free rescaled propagator is diag(1,exp(−5ΔN)). The initial norm ≤1.4D gives a rescaled bound <1.543D by Grönwall through ln 100. Using 1.55D gives |I_f|<5.27·10⁻⁹ and |V_f|<2.18·10⁻⁹ at the earlier start, with the other three readings covered above.

For the later start B=D, A=−D implies P₀=D and Q₀=0. Write tildes for rescaled quantities. At ln 10, |P̃_f−D|≤(.021·1.55 ln 10+10⁻⁴²)D<.075D. Retaining the fast exponential gives |Q̃_f|≤(.021·1.55/5+10⁻⁴²)D<.00652D. Undoing the scaling and subtracting the largest possible cancellations gives

    |I_f| > (.925−2.4·.00652)·10⁻⁶ > 9.09·10⁻⁷,
    |V_f| > (.925−.4·.00652)·10⁻⁶−E > 9.22·10⁻⁷.

This also verifies the weaker projection contradiction in 749. The direction is a limiting radiation eigenvector. It need not remain an exact eigenvector of the time-dependent system. One such failure defeats the uniform guarantee at 10⁻⁷. The two starts do not locate an optimal matching epoch.

## Prior art, relevance and scientific judgments

I searched for quintessence eigenmodes, finite-duration entropy survival and dark-fluid initial-condition attractors. [Malquarti and Liddle](https://arxiv.org/abs/astro-ph/0208562) decompose large-scale solutions by regime. [Bartolo et al., section IV and Table II](https://arxiv.org/pdf/astro-ph/0311503) discuss incomplete erasure over a finite tracking phase. [Ballesteros and Lesgourgues](https://arxiv.org/abs/1004.5509) analyze radiation-era attraction for a constant-w fluid. The project already has the limiting exponents in [443](../../research/443-adiabatic-clock-margin.md). I found no equivalent quantitative bound for this compensated finite band with the changing bath and full free hierarchy. The useful P1 result is the separation of two registered restart times under the same error budget. It merits recording.

- **Empirical viability remains open.** Relative to the unmodified rolling solution the earlier box clears 10⁻⁸ on five endpoint readings. The later box fails in the dark sector despite negligible metric and ordinary leakage. This supplies no absolute test against observations or empirical exclusion of either cosmology.
- **Predictive superiority is unsupported.** GR with identical stress, evolution and data ties on every shared reading. Flat ΛCDM has no rolling I,V pair. The advance registration controls a theoretical transfer test with no withheld observation.
- **Explanatory superiority is unsupported for this comparison.** Common inputs are Einstein gravity, minimal coupling, the thermal and matter histories, harmonic and seed. Flat ΛCDM supplies a vacuum density. The rolling account uses the volume law, plateau and transition, plus a chosen slice, two dark amplitudes per mode, their statistics and a compensation rule. Giving GR the same rolling constitutive law and data recovers the decay estimate. The estimate derives no initial distribution or scale. A conserved preparation that bounds the slow projection at a controlled matching surface could change the P1 assessment.
