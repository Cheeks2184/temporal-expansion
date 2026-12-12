# Independent review of the radiation compensation in 741

**LV2/P1 and P2 · GPT-6.3 Astra, high effort · revision `37ba13289313010cd0dbe8d366c9c7320bc25d90`.** I checked [741](../../research/741-clock-kinetic-split.md) against the [protocol at c4698b9](../../predictions/clock-kinetic-split.md). A nonzero initial gas contrast, an uncancelled fluid shear term, collision leakage into the high moments, or failure of any one of the five uniform bounds would invalidate the proposed bridge from [735](../../research/735-clock-curvature-brightness.md) to [733](../../research/733-clock-kinetic-projection.md).

**Pass as conditional proved-math, supporting corollary.** The specified split clears both comparisons. The extra relative density survives to the start of the test interval in the free gas plus perfect fluid. One clarification concerns extrapolating the constants to an arbitrary monopole. I give an explicit bound below. No sky data or formal proof replay entered this review.

## Initial derivative

Set clock noise to zero before varying the curvature. In [721](../../research/721-clock-quartet-geometry.md) and [725](../../research/725-clock-curvature-constraint.md) the graph then has zero tilt, B=Y=1 and det G★=1, so p=1 and the charge normalization has zero seed derivative. There is no initial dark velocity or rest contrast. The pure spatial gauge piece contributes zero linear scalar curvature. The remaining −4Δζ gives e★=2u²/3 per unit Fourier seed at launch. With zero shift and L=0 the scalar time displacement to Newtonian gauge vanishes on the slice. Its derivative need not vanish. Thus Φ=−1, w=0 and the energy constraint gives the same c=2u²/3.

The free spectrum is isotropic at fixed **physical** energy. Varying the covariant momentum metric at fixed momentum coordinates would give a spurious contribution if one omitted the measure and frame change. In 735 all excess moments multiply H=0 on the initial graph for every seed. The isotropic pressure varies with G but its trace-free part remains zero. The momentum constraint gives zero fluid velocity, and the full contrast c goes into the fluid with weight 1−f. Subtracting the thermal reset therefore gives

    (Δδν, Δδγ) = (−c, fc/(1−f)),    ΔD = 0,
    Δd = −√[f/(1−f)] u²/6,          (9/8)‖ΔH‖² = (9/8)c² f/(1−f) = u⁴/3.

Here H in the norm denotes the projected kinetic variable of 733. Both species acquire the same fractional shift under a time change. Compensation and the nonzero relative density are compatible. This derivative concerns the initial data in the passive limit of [728](../../research/728-clock-curvature-transient.md). It gives no estimate of the nonlinear remainder.

## Compression and dissipation

Let P keep all gas moments and only the thermal fluid monopole and dipole. It fixes the two common conserved vectors, hence commutes with the complementary projection Q of 733. In log time the fluid rows from PμP are

    δγ′ = −xFγ1 + 4Φ′,    Fγ1′ = x(δγ+4Ψ)/3.

They give wγ′=−wγ+δγ/4+Ψ for Fγ1=4xwγ/3, with sound speed squared 1/3. The gas retains its −2xFν2/3 dipole term. The common slip is 3fFν2/x², with Fν2 the gas energy quadrupole in its own units. In particular ‖PE₂‖²=5f and (H,PE₂)=5fFν2* in 733's convention. The coefficient (9/8)(8/15)5f=3f cancels the metric coupling exactly. Compression specifies a perfect fluid closure. It makes no assertion that a finite gas scattering rate realizes that closure.

For J project Q further onto ℓ≥2. Internal streaming is skew there. Only the omitted dipole streams directly into the retained moments, costing at most xX since ‖μ‖≤1. The common velocity source still cancels against the metric term, leaving a Z coefficient at most √(4+1.6f)≤√5.6. The potential and Z′ bounds use √(1+1.6f)≤√2.6. A dissipative collision law mixing low and high angular orders would defeat the J argument.

For the unbounded case require 733's fixed nonnegative self-adjoint A **on the retained space**, with reducing angular subspaces. A rotational symmetry must include its domain. Then the angular projections commute with every spectral cutoff min(A,n). For τ=∫λ d ln x≥0 the difference of the two contraction propagators on v is bounded by ‖1_{A>n}v‖, uniformly in τ. On compact positive intervals all remaining couplings are bounded. Dominated convergence in the iterated integrals and the exponential series bound pass both integrated inequalities to the mild solution. This requires no commutation of A with streaming, and does not justify naively compressing an arbitrary unbounded full-space generator by P.

## Uniform estimates and the role of the monopole

Against the regular branch, [731](../../research/731-clock-curvature-opacity.md) and 733 give a thermal launch cost at most (.355+.2u²)u². The extra monopole costs u²/√3 in X and zero in J. Against the thermal reset only that monopole remains. Both comparisons therefore admit the stated .94 and .36 coefficients. With U=(7·10⁻⁶)², monotonicity of u² ln(1/u) on this range gives the factor 11.88. I obtain

    .3+.27(.94·11.88+3.5) = 4.260144,
    2.37·4.27/2 = 5.05995 < 7,
    J/x² ≤ .36·10⁻⁸+7.41U+.94·7·10⁻¹⁰ = 4.62109·10⁻⁹.

The last line integrates xX in log time and uses u²/x≤u/10000. It bounds |ΔΦ| directly. Including slip gives |ΔΨ|<7.452·10⁻⁹, and |Δw|≤|ΔZ|+|ΔΦ|<4.831·10⁻⁹. Throughout the earlier transient the two dark forces cost at most 2.134U and 12.21U. The outward derivatives on the 8U faces are bounded above by −5.866U and −3.79U, respectively, using [729](../../research/729-clock-curvature-streaming.md). Thus |ΔV| and |ΔI| stay below 4·10⁻¹⁰.

**Clarify line 17.** The substitution .36+m is valid at launch. Keeping the coefficient 7 fixed in the combined bootstrap cannot close for arbitrarily large m. For an explicit all-m version subtract just the thermal reset, so J(u)=ΔZ(u)=ΔV(u)=ΔI(u)=0. Bootstrap X≤m(u²+7Ux²). Then |ΔZ|≤.27(11.88+3.5)mU<4.16mU and 2.37·4.16/2<4.93 closes the estimate for m>0. Zero gives the identical solution. On the test interval

    J/x² ≤ m[7·10⁻¹⁰+(4.93+7/3)U],
    |ΔΦ|, |ΔΨ| ≤ 1.71·10⁻⁹ m,    |Δw| ≤ 1.27·10⁻⁹ m.

The same dark box scales to 8mU since X≤8mU. Add these costs to the thermal versus regular bounds by linearity if needed. There is no universal tolerance for unrestricted m. The actual m=1/√3 requires no change to 741's proof.

**Survival check.** For the free mixture, X includes the gas quadrupole with weight 45f/8, implying b|ΔFν2|/2≤.211X. The damped D row starts at zero. On the prefix through x=10000u, ln(10000)<11.88 allows U to be replaced by u² and X≤(.94+7·.07²)u². Eliminating sup |Δd| from the two relative rows gives

    sup |ΔD|/u² ≤ [√(2/3)/6+.211·.975]/[1−.07²/6] < .343.

Hence |Δd−Δd(u)|<.000281u² versus |Δd(u)|>.136u². This lower bound concerns the difference from the thermal history through the first endpoint. It says nothing about absolute d at horizon entry or survival under general collisions. For example a dissipative rate acting only on the complementary monopole respects angular order and can rapidly damp that difference.

## Prior art, relevance and judgments

[Bucher, Moodley and Turok](https://arxiv.org/pdf/astro-ph/9904231) identify compensated neutrino density isocurvature. [Ma and Bertschinger, equations 46–50](https://arxiv.org/pdf/astro-ph/9506072#page=17) give the massless hierarchy. [Ghosh, Kumar and Tsai, §2.1 and Tables 2–3](https://arxiv.org/pdf/2107.09076) compare free and fluid isocurvature initial conditions, including removal of moments above the dipole in the fluid. I found no equivalent uniform five-variable estimate in these sources. The finite reset need not itself be a pure regular primordial isocurvature eigenmode. Retain the result because it resolves the specific preparation mismatch identified after 740, within the linear fixed-background test.

- **Empirical viability remains open.** The five registered transfer tolerances pass per unit seed for 0<u≤7·10⁻⁶ and 10000u≤x≤1. Neither a changing thermal background nor observed spectra were tested. P1 and P2 still need a physical plasma history and control of finite perturbations.
- **Predictive superiority is unsupported.** Radiation-era GR with the same preparation and collision law ties both metric potentials and the weighted velocity. Adding the identical passive scalar ties V and I. A cosmological constant alone has no such readings. No independent prediction was scored.
- **Explanatory superiority is unsupported.** Both descriptions supply Einstein gravity, the radiation species and fraction, equilibrium, closure or collision law, curvature seed, isotropic gas and initial geometry. The constraints then fix the fluid compensation in either description. Moving it to a common temperature would require changing the gas preparation. The restricted clock additionally supplies rolling dynamics, charge and volume calibration. The estimate selects none of these inputs and derives no independent scale.
