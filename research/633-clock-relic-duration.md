# 633 · A finite-duration response and its exact linear nullspace

**LV2/P3.** [Registration 76703f5](../predictions/clock-relic-duration.md). Work on a regular expanding FLRW background of [629](629-clock-relic-support.md) with both densities positive. Take an initial perturbation δf compact in space and momentum, radial at each point, with zero particle count, density and pressure changes. For the bounds let it be the difference of two nonnegative preparations of the same launch density ρ_m0 as the background, with fraction f_B and speed cap as in [632](632-clock-relic-envelope.md). Require the background to allow small multiples of the perturbation, e.g. a homogeneous average of the two signed preparations. Only the derivative at zero amplitude is considered.

Use n=ln a on the reference history from a=1 and write primes for its derivative. All equations apply until .01 or the end of the smooth pre-contact slab if earlier. Differentiability on such a small common slab follows by the [575](575-clock-local-lifespan.md) first-difference argument with the finite momentum supports of [516](516-compact-vlasov.md). In particular linearizing transport costs one derivative on the background distribution, and a second-order Taylor remainder in two fewer derivatives is bounded by the square of the input change. No uniform smoothness in the width of an approximating shell is assumed.

## Zero mode at fixed dark label

Use h=A/N², g=1−h, Ω=ρ_d/ρ_total, e=−H′/H and s=−ρ_m′/ρ_total. Here m denotes the massive population. Then g′=−6hg, (ln N)′=−3g, (ln|K|)′=−6h, 0≤e≤3, 0≤s≤4 and Ω′≥0 since the gas redshifts at least as fast as dust. Let μ be the signed spatial average of E δf d³q/ρ_m0 pushed to X=m_particle/E. Its zeroth through second moments vanish.

As in [573](573-clock-local-action.md), averaging the linearized equations removes spatial derivatives. The homogeneous radial perturbation has isotropic stress. Its momentum distribution in covariant components is constant along homogeneous characteristics. At fixed scale the particle density forcing is therefore

    J(n) = ρ_m0 exp(−4n) ∫ √(1+C X²) dμ,       C=exp(2n)−1.

For y=δ ln a at fixed φ and L=δ ln|K| at fixed φ the homogeneous winding and charge fix N and K as functions of volume. Vary d ln a/dφ=NH. With zero initial response,

    y′=−(3g+e)y+J/(2ρ_total),       L=−6h y.

This projection includes the homogeneous metric response. It does not approximate the local prepared gas by a homogeneous one.

## Exterior at fixed proper time

Write b=δ ln a_ext, d=δ ln ρ_d, z=N δφ and r=−6hH z at equal geodesic elapsed proper time, using the corresponding background n only as a time parameter. The multiplier perturbation here is L+r. From ρ_d=−KN/(b_clock² s_clock) in [178](178-compact-pressure-response.md), δ ln N=(g/h)(L+r−d). Varying the local Friedmann, conservation and clock-rate equations gives

    b′=(Ω d−s b)/2,
    d′=−3h b′+6g(L+r−d),
    r′=(9g−e)r+6g(L−d).

For example z′=−3g z−(δ ln N)/H. The exterior metric is homogeneous for its prescribed multiplier until contact. The curvature reading is

    M² δR = ρ_d[(1−3g)d+6g(L+r)] + (ρ_m−3P_m)′ b.

The particle trace equals the integral of mass squared over redshifted energy times the number measure. Its logarithmic slope is between −3 and −2. With D=max(|r|,|d|/g,|b|/(Ωg)), the equations give

    D⁺D ≤ 20D+6|L|,     |M² δR/(gρ_d)−6L| ≤ 11D.

Indeed |b′|/g≤2.5D, and retaining the negative diagonal −6g in the d row gives 7.5+6+6≤20. The b row after rescaling costs at most .5+6, the r row at most 9+6. Hence D≤.067 sup_[0,n]|L|. In particular if δR vanishes on any initial interval, the sup norm forces L=0 there. Then J vanishes. The Taylor expansion of the transform at C=0 has nonzero coefficients at every power, so all even moments of μ vanish. Polynomials in X² are dense on [0,1] by the homeomorphism X↦X². Thus μ=0. Conversely μ=0 gives zero response. This is a uniqueness statement with continuous exact data, without a stable inversion estimate.

## Size on the full interval

Write w=1−√(1−v_max²). Taylor subtraction through quadratic order at the interval midpoint costs at most C²w³/16 per unit variation since the third derivative is −3C²X/(1+C X²)^(5/2). Total variation ≤2f_B then gives |J|≤ρ_m0 f_B w³ n²/2 using 1−exp(−2n)≤2n. Since ρ_total≥ρ_total,0 exp(−6n), h≤h₀ exp(6n),

    sup_[0,n]|L| ≤ exp(.12) h₀(1−Ω₀) f_B w³ n³/2.

For a positive third divided difference at four distinct X values in (0,1), or a positive mixture thereof with finite total variation and common compact interior support, set U=∫X⁴ dμ>0. Use, for instance, four disjoint compact intervals with smooth nonnegative weights and average over one node in each. The divided-difference weights are 1/∏_{j≠i}(X_i−X_j), giving a smooth signed spectrum annihilating all quadratics. It can be scaled small inside a positive homogeneous population and multiplied by a spatial bump.

The ratio of minus the kernel's third derivative to the third derivative of X⁴ lies between C² exp(−5n)/8 and C²/8. The same bounds apply to the ratio of divided differences by the mean-value sign test on their linear combinations. Thus −J lies between exp(−9n) and 1 times ρ_m0 U n²/2. Integrating with damping at most 6 gives, for B=h₀(1−Ω₀) U n³/2,

    exp(−.15)B ≤ L(n) ≤ sup_[0,n]|L| ≤ exp(.12)B,
    4.3 B < M² δR/(gρ_d) < 7.7 B     (n>0).

Here 6 exp(−.15)−11×.067 exp(.12)>4.3. For general spectra the absolute upper bound uses 7.7 with U replaced by f_B w³. The leading limit 6B has the cubic normalization of 629 by 3M²H₀²=ρ_total,0. No lower speed or component fraction floor enters the normalized estimates on the open branch.

**Judgments.** Conditional proved-math supporting corollary. The support cost persists on a finite pre-contact interval at linear order for a class of spectra, with a sharply defined invisible subspace. The .01 endpoint requires a regular causal buffer that long. The statement supplies neither an amplitude-independent nonlinear error nor a measurable exclusion. A prescribed common local scalar gives zero exterior response. No predictive or explanatory advantage over ΛCDM follows.

**Scope of the sign.** The [independent review](../reviews/2026-12-12-transfer/clock-relic-duration.md) gives a smooth signed contrast with positive fourth moment and a reversed later response. The third divided-difference condition cannot be replaced by the initial sign alone.
