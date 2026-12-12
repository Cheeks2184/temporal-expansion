# Independent review of 747 · Angular truncation through the pair transition

**LV2/P1 · Accept as a conditional proved-math supporting corollary.** GPT-6.3 Astra, high effort. I reviewed [747](../../research/747-clock-pair-angular.md) at `66ebe3b3fdee655e790862961b12cf818dcc04d8` against the [protocol](../../predictions/clock-pair-angular.md) at `5725bbd`. A constraint defect at the cutoff, an initially populated tail or amplification beyond the stated prefactor could defeat the uniform 10⁻¹⁰ allowance. I find no such failure on the registered data. This is an analytic review with no numerical run or sky access.

## Does substituting the energy constraint change the comparison?

Use primes in ln a. Distinguish the actual momentum P=Σqᵢvᵢ, including q_d v_d, from the value A used in place of M in the evolution rows. Put Kᵢ=dᵢ+3vᵢ and bᵢ=cᵢ² for ordinary species, K_d=I and b_d=−3s. Set q_d=0 for a spectator. The Hamiltonian residual and the value in 747 are

    C=ΣqᵢKᵢ+x²(h−1),      A=P−C/3.

In particular the density part for the rolling field is q_d(I−3v_d), since its Newtonian density in enthalpy units is I−3(v_d−h). Using I alone there would double count dark momentum. From [743](../../research/743-clock-pair-band.md) and [745](../../research/745-clock-pair-gravity.md),

    qᵢ′=(2q−3−3bᵢ)qᵢ,
    Kᵢ′=3bᵢKᵢ+3(A−qvᵢ)−3σᵢ−x²(vᵢ−h).

The shear sum 3Σqᵢσᵢ=3fF₂=x²S uses qν=2f and the quadrupole of the particular trajectory. Combining these rows with h′=1−(1+q)h+S+A and x′=(q−1)x gives

    C′=(2q−3)C+(3q+x²)(A−P).

The momentum form has C′=(2q−3)C. The substituted form has C′=(q−3−x²/3)C. They agree on C=0 despite different evolution of residuals. No derivative of F₂ enters, so this calculation works even after cutting the edge between L and L+1. It would fail if the slip used a different quadrupole from the Euler row. In particular the bound on the substituted propagator need not hold for arbitrary errors of the momentum-form solver.

The incoming density correction x²(1−h)/q cancels the initial gradient term in both hot and cold starts. At the thermal split the daughters' enthalpy weights sum to the parent's, the copied d and v preserve C, and zero new shear preserves the slip. The reset has q_fluid d_fluid=x² with all other state entries zero. At fixed k the common factor 1−β in q_fluid and x² cancels for the finite reset. This covers [744](../../research/744-clock-pair-matter.md)'s two matter calibrations, its matter omission control, the changing bath and the pure radiation controls at both the final free fraction and .40. No finite-gravity incoming history is required.

## Independent bounds

Take the weighted maximum norm of 747 with angular part in c₀. The thermal derivative dp/dρ is a positive weighted average of p_mom²/(3E²) at fixed physical momentum, reduced further by baryon loading. Thus 0≤cᵢ²≤1/3. Counting only free pressure gives q≥1.5(1−β)+f/2≥1.49+f/2 and q≤2. The free-to-photon energy ratio is at most 21/8, hence f≤21/29. By 745, q_d≤1.5β and β≤5·10⁻²⁰ on the finite reset. The homogeneous part of A costs at most

    [.1(q−q_d)+4q_d+x²]/3 < .069.

The constant x²/3 enters h and both velocity types, and three times this enters I. The source norm is at most 1+.0049/3<1.01. After removing only adjacent angular streaming, the signed diagonal plus absolute off-diagonal sums obey

- h gives −1−q+2.7f+.069 or less. The note drops a full unit of damping safely.
- Densities give at most .098. Ordinary velocities give at most −1.49+1+.1/3+.069+.9(.0049)/2<0. The dark velocity gives at most −1.49+1+.069<0.
- I gives at most −9s+3(.069+2)+.0098<0 with s=1 for the spectator.
- G₂ gives at most −.98+16/(15·.9)<.206. Higher moments give at most −.98.

The diagonal is uniformly bounded, so applying the row estimate to identity plus a small positive multiple of the generator works also on c₀. The release map has norm one. The pre-release entropy degrees of freedom lie between 2 and 10.75, hence the duration in ln a is below 14+ln 2+ln(20000)<25 using [622](../../research/622-clock-thermal-rate.md)'s a_D>5·10⁻¹¹. The cold controls have duration at most 14 and the reset ln(10⁴). Initially h≤1/3, |G₂|≤4/45, 10|dᵢ|≤10(.0049)/1.49 for incoming data, and 10|d_fluid|<.17 at reset by q_fluid>.3. The initial norm is below one.

## Can a shorter path reach a reading?

Extend the cut system by decoupled high rows. Both evolutions then have the same propagator between streaming insertions, with no mixing above two. Each streaming operator has norm at most x since the two absolute Legendre coefficients sum to one, or less at a boundary. Every prefix has ∫x d ln a≤.07/.49<.143=b. The ordered n-fold integral is bounded by bⁿ/n!, including for the bounded shifts on c₀. The intervening growth factors multiply to at most exp(Δ ln a/4). Integrating the affine source over its possible entry times gives a combined coefficient below (1+4·1.01)exp(25/4).

All starts and source entries are supported through two. A differing path must reach L+1 and return to two, requiring at least 2(L−1) streaming insertions even if the low block mixes instantly. An independent initial G_{L+1} would permit a one-way return in L−1 steps. This is why the result cannot bound errors in the finite-start approximation to an incoming physical distribution.

The ordinary and relative velocity differences each cost at most two using the ordinary normalized enthalpy weights. Φ and I cost one, and Ψ costs 1+2.7f<3.7. Summing both tails from m=2(L−1) bounds each error by 2·3.7·5.1 exp(6.25+b)bᵐ/m!. For outward arithmetic, exp(6.393)<598 (sum through degree 20 and bound the remainder by the first omitted term divided by 1−6.393/22), b¹⁰<3.577·10⁻⁹ and b¹⁸<6.257·10⁻¹⁶. Dividing by 10!=3628800 or 18!>6.402·10¹⁵ gives respectively **<2.23·10⁻¹¹** and **<2.21·10⁻²⁷**. Even adding two L=6 errors for a difference stays below 10⁻¹⁰. These absolute estimates per unit seed say nothing about relative precision near a zero.

## Prior art, relevance and judgments

I searched for Newtonian neutrino cutoff reflection, angular moment closures and propagation bounds for sparse time-dependent matrices. [Ma and Bertschinger, equations 47–51](https://arxiv.org/pdf/astro-ph/9506072) give the hierarchy and discuss reflected cutoff error. [Giscard et al., section VI](https://arxiv.org/pdf/1410.6637) give walk expansions and distance-dependent factorial bounds for time-ordered propagation. The argument here counts both legs of a cutoff excursion after absorbing the low block into the propagator. I found no prior estimate for these five readings in this specific thermal history. The method is established. The application is worth recording because it separates one contributor to the joint refinement in 743–744.

- **Empirical viability remains open.** Against the continuous untruncated ideal history, both zero closures pass uniformly for the specified finite starts and nonzero modes ending at x≤.07. Physical decoupling, thermal quadrature, time integration and initialization still need separate evidence. No observational adequacy follows.
- **Predictive superiority is unsupported.** GR with identical stresses and initial data has the same transfer and angular estimate. Flat ΛCDM has no intrinsic rolling V or I. These are auxiliary readings in the vacuum control. No withheld observation was tested.
- **Explanatory superiority is unsupported for this result.** Both sides supply Einstein dynamics, the ideal species and thermal law, matter weights, harmonic, initial partition and angular support. The rolling description also supplies its volume premise, plateau, transition and field data. GR given the same constitutive law reproduces the bound. Angular locality explains the small truncation error without deriving any dark scale, material law or initial condition.
