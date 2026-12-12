# Independent review of 621 · A clock after a spatially varying rest launch

**LV2/P1–P3 · GPT-6.3 Astra, high effort · revision `57588bb7c775270f78cfc4d825cbf29652c1a6eb`.** I checked [621](../../research/621-clock-emergence.md) against the [protocol](../../predictions/clock-emergence.md) in its parent `7d8cdf0`. I tried to spoil the .99 criterion by rescaling the field law, restoring curvature and connection terms at the new endpoints, and allowing the gradient to vanish at the change of sign.

**Accept as a conditional proved-math supporting corollary with computed inputs.** The event has probability above .9994956 on the assigned law. The local field admits a smooth constrained development with a genuine null passage somewhere and timelike increase everywhere on the requested late interval. The positive-source argument below would clarify the passage. No blocking error found. The arithmetic checks are independent regressions, with no formal proof or full evolution simulation.

## Launch and probability

At a=bx₀ the spatial scalar curvature is Hᵣ² R_D/(b⁴x₀²). Multiplication by M_P²a⁴/(2R) gives **+x₀²R_D/6** in e, since R=3M_P²Hᵣ². Constant mixed expansion has vanishing momentum divergence. The normal dust and resting scalar have zero momentum, so the radiation can use J=0 and p=e/3. Its density includes the entire scalar residual, even the zero mode. With κ=6.23×10⁻⁶ the initial curvature cost is bounded by

    .09 exp(.052)[4κ²(.026)+2(κ×.026)²]/6 < 6.461×10⁻¹⁴.

Here κ is the derivative multiplier of [608](../../research/608-clock-boost-development.md). In [606](../../research/606-clock-boost-constraints.md) the scalar energy at rest is V√(1+S²|G|²_m/x₀²). The kinetic correction inside the root is below 3×10⁻⁵⁰ even with 1.055 for the inverse metric. The plateau error below 10⁻⁴⁵ in V/ρ⋆ is further suppressed by ρ⋆a⁴/R. Thus e is positive and E(0)<10⁻¹³ with the static conformal factor removed.

I checked the [training archive](../../data/induced-primary-fits.json) against the SHA-256 in [the loader](../../experiments/boss_primary_growth.py), then counted nonnegative triples with 64≤|n|²≤1013, weighting by 2 per nonzero coordinate. This gives 132940 signed modes. With k=2π|n|, the three power weights for Z, the squared gradient norm and ζ are proportional respectively to k⁻³, k⁻¹ and k⁻³(kh₀/50)^(n_s−1), with h₀=.6716280741. For the last, include 2π²A_s for the absolute variance. The [6 MeV prescription](../../experiments/clock_offset_timelike.py) gives rms bounds .000053853 for Z and .179988 for each component of G, including the tiny reference conversion. G uses LbS, independent of x₀. Only the physical gradient gains 1/x₀. Resetting the mean to Y_b(d) removes the former homogeneous Z offset.

Each conjugate pair shares an exponential power. Chebyshev at half the mean costs 8Σw²/(Σw)² on the signed set. The three costs are .000216042315, .000067406410 and .000220735484 rounded up. Cubic symmetry gives independent Gaussian components at each point. Project onto the direction at a maximum for Bernstein interpolation, then use the vector Maxwell tail at the nearest grid site. The 4000³ union at z=1.8(1−96π/4000)/.181 costs <2.07782×10⁻⁷. Total failure is <.000504393 without any spatial independence assumption. The common lift exp(.05)√(1.5×132940) yields weighted bounds .025351, 147.173 and .025237 for Z, G and ζ. U starts exactly at zero. This is the joint draw of [605](../../research/605-clock-offset-boost.md) and [609](../../research/609-clock-boost-curvature.md) with deterministic compensation. No fluid acceptance probability is required.

## Forward estimates and existence

In [607](../../research/607-clock-boost-evolution.md), d/ds=d/d ln x and h²=1+ma/R+ρ⋆a⁴/R. Thus 1≤h<1.000001 and 1.99<η≤2 still hold. Lower with m̄ and evolve C=Dm̄. The curvature term is −(x/h)² exp(−2ζ) Ric_lower(m_s). The conformal Hessian, gradient square and their metric traces cost at most

    exp(.052)×4.01[κ²(.026+.026²)+2Eκ×.026]
      < 4.374×10⁻¹² + 1.369×10⁻⁶ E.

The time-independent term carries x². The barred Ricci derivative and quadratic pieces fit 30κE₁+200E² after the exponential factor. For radiation the connection on the identity cancels. Using the covariant derivative of J before tracing and differentiating the pressure and dyad as in [the 609 review](clock-boost-curvature.md) leaves 30κE₁+200E²+.0001E for both divergences. The forward factors give 2.25×30+1.5×30+2=114.5 for the derivative coefficient, 750 for E² and at most .00018 for the extra linear coefficient. The algebraic ceilings sum to 4.1+2+.001+2.4+.018+.2=8.719. In particular weighted dust costs at most 1.5×1.733×100×7.5×10⁻⁷ E in the expansion equation. At E≤10⁻⁵ these fit 9E. Even at x=1.5 the plateau stress relative to M_P²H_*² is below 10⁻⁷⁶, ample within the remaining x² allowance.

The width ends at .05−.01 ln 5>.0339. Both 120κ−.01 and 21κ−.01 are negative. Integrating the geometric inequality gives

    E(s) ≤ exp(9s)[10⁻¹³+.09×10⁻¹¹(1−exp(−7s))/7] < 4.465×10⁻⁷.

Fractional drift from the initial spatial metric after removal of (La)² is bounded by ‖m̄−I‖≤10E. This does not bound the prescribed static seed by .001.

For the field, x≥.3 keeps both binomial corrections below 6×10⁻⁴⁸ on M≤200. The [605 inverse](../../research/605-clock-offset-boost.md) on ‖Z‖≤.03 gives ‖T/F−1‖<.04. In D(UF) the metric derivative carries S². With A=G/F the other flux is m_sⁱʲ(DᵢAⱼ−ΓᵏᵢⱼAₖ), so the single connection trace costs ≤√3×1.055×201×(2E+10⁻⁶)<.00772. This recovers 2κM₁+10⁻²⁰ and 4κM₁+.01. The two derivative factors sum to 2/.3+4×1.5³<21, and 10⁻²⁰/.3+.01×1.5³+1.735×10⁻⁵×200<.04. Consequently

    M ≤ 148+.04 ln 5+6.24(1.5⁵−.3⁵)/5 < 157.539,
    ‖ΔZ‖ ≤ .005⁴×201/.3 < 4.19×10⁻⁷.

The strict improvements are uniform in the Fourier cutoff. Common projection preserves C=Dm̄ and G=(d/b)⁴DZ because h is spatially homogeneous. The positive residual radius allows the compactness argument of 608, with fixed ζ and symmetric lower evolution. Separate matter conservation and the Bianchi equations propagate the exact constraints in the limit. This establishes existence on the stated interval for these analytic data. It does not require a general Sobolev well-posedness claim for this gauge.

## Causal character

The radius-zero derivative factor κ×162/(.0339 exp(1)) is below .010953. The near-unit factors F and 1/F leave .012 for either unraised flux derivative. The raised divergence costs <√3×1.055[.012+163(2×4.47×10⁻⁷+10⁻⁶)]<.0225. Thus |G|≤1.8+.012(1/.3−1/1.5)=1.832. The integrated |βU| costs <1.735×4.47×10⁻⁷×162 ln 5<.000203. With T/(hF)≥.96/1.000001>.959, the lower bound

    U/x² ≥ 1.2×.959(x³−.3⁵/x²)−.01x−.003/x²

is increasing on [1.2,1.5] by differentiation and starts above 1.97255. Hence UF/x² exceeds |G|_m≤1.028×1.833=1.884324. This compares v=SUF/x³ to S|G|_m/x. In signature (−+++) the scalar increases along future timelike curves, so its metric-dual gradient **vector** is past directed.

Almost surely the initial trigonometric polynomial is nonconstant. Its differential is spacelike on an open set at rest and vanishes at extrema. Continuity alone could allow a sign change through zero. Here the exact real equation gives, at every fixed spatial position,

    U′+βU ≥ x³(6×.959x²−.03) ≥ .48786 x³.

The positive integrating factor gives U>0 for every x>.3. Thus any initially spacelike position passes through a **nonzero null covector** before x=1.2. The principal inverse g⁻¹−∇Y⊗∇Y/F² has determinant det(g⁻¹)/F² and evaluates to −1−v²/F² on the unit normal covector. It remains Lorentzian by continuous deformation, with common spacelike evolution slices even at the crossing. This supplies neither a unique onset time nor permanence.

## Prior art, relevance and judgments

[Babichev, Mukhanov and Vikman, §§2 and 4](https://arxiv.org/pdf/0708.0561) distinguish the effective cone and common Cauchy slices. [Fournodavlos](https://arxiv.org/abs/2104.03771) obtains the opposite transition for a massless Einstein scalar with positive Λ. [Felder, Kofman and Starobinsky](https://arxiv.org/abs/hep-th/0208019) study caustics in rolling Born–Infeld regimes, a reason to retain the finite endpoint. I found no corresponding quantitative probability and interval for this preparation. The relevance is the distinction between requiring a clock throughout the past in [617](../../research/617-clock-boost-energy.md) and allowing the local field to acquire that role later. This changes the boundary law and leaves the earlier obstruction intact.

* **Empirical viability remains open.** The synthetic ideal-fluid torus passes a consistency test. No thermal production, calibrated transfer to an observation or absolute comparison with flat ΛCDM follows.
* **Predictive superiority is unsupported.** The preregistered mathematical test passes. GR with the identical local scalar and data ties exactly. No withheld measurement separates this model from vacuum.
* **Explanatory superiority is unsupported for this preparation.** Both scalar descriptions use Einstein gravity, the same ordinary species, square-root law, reconstructed potential and spectator scales. The displacement, epoch, zero speed, noise laws, geometry and choice of compensating species are supplied. The constraints fix the residual radiation and the force generates later momentum. Equal-input GR obtains both results. Flat ΛCDM supplies a vacuum density and needs no such scalar state. An independent preparation mechanism could change this assessment. The compact constraint has no demonstrated continuation here.
