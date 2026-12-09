# Can the volume of inhomogeneous dust generate the restricted history?

**LV1/D47–D49.** Use proper volumes of comoving dust worldlines to define the candidate volume, with the dust proper time as the clock. Regional expansion and gravitational collapse can change the acceleration of an averaged volume. Test the exact restricted history with ordinary dust alone as a necessary subfamily of an explanation that also permits separately prepared radiation. Grant arbitrary positive dust normalization on the target side. The test compares the evolution of volume before attempting an optical distance or redshift comparison. Averaging on spatial slices alone does not determine what a distant observer infers. [Buchert](https://arxiv.org/abs/gr-qc/9906015v2) · [Räsänen's regional model](https://arxiv.org/abs/astro-ph/0607626v3)

## Curvature moments of separate dust regions

Take a finite collection of homogeneous isotropic dust regions with zero cosmological constant, positive time-independent comoving volume weights vᵢ, positive dust scales qᵢ and signed curvature parameters Eᵢ. Their common proper time starts at a simultaneous bang. Ignore boundary layers and exchange between regions, as in the separate-region toy construction. Each expanding branch obeys

    ȧᵢ²=qᵢ/aᵢ+Eᵢ,        V(t)=Σ vᵢ aᵢ³.

Let bᵢ=(9qᵢ/4)^(1/3), uᵢ=(Eᵢ bᵢ/qᵢ)t^(2/3). Substitution of aᵢ=bᵢ t^(2/3)(1+αuᵢ+βuᵢ²+…) gives 5α=1 and 7β=−3α². The expansion follows also by locally inverting t=∫₀ᵃ ds/√(q/s+E); t^(2/3) is analytic in a near zero with nonzero derivative. Thus

    aᵢ³=bᵢ³ t² [1+(3/5)uᵢ+(12/175)uᵢ²+O(uᵢ³)].

By contrast the flat restricted target with ordinary dust has

    V̇²=(3/M₄²)[M_d V + C V²/√(A V²+b²)],     M_d,C,A,b>0.

At its bang V/t² tends to 3M_d/(4M₄²) with relative correction O(t²). This follows by writing the equation for √V, whose proper-time derivative is a positive constant plus O(V). In particular neither t^(2/3) nor t^(4/3) occurs in V/t². For an equality on any open regular interval one can align the bang times: the two positive analytic histories extend toward the earlier-time endpoint common to their intervals. If one reaches its bang first, its volume vanishes there while the other stays positive. Analyticity of a collapsing cell across its smooth turnaround follows from ä=−q/(2a²). Use only the connected interval before the first shell or cell singularity.

Signed regional curvatures can cancel the first fractional-power coefficient. The next one is proportional to Σ vᵢ bᵢ³(Eᵢ bᵢ/qᵢ)². All weights are strictly positive. Its vanishing forces all Eᵢ=0, giving V proportional to t² exactly. This cannot solve the displayed target equation with C>0 because V/√(A V²+b²) is strictly increasing. Changing dust mass, spatial units or the number of curved regions in a finite sum cannot restore exact matching.

## Exact parabolic dust with non-simultaneous bangs

For a separate control allow arbitrary smooth radial mass and bang-time profiles in an exact marginally bound Lemaître–Tolman–Bondi solution. On a regular oriented comoving patch with R′>0 and positive areal radius, the proper volume element is R²R′ sinθ dr dθ dφ. The dust solution is R³=(9G/2)M(r)[t−t_B(r)]². Consequently every time-independent bounded comoving window of finite volume with integrable coefficients has volume quadratic (or of lower degree) in dust proper time: integrate one third of its radial derivative against the fixed angular and radial mask. This includes windows with angular boundaries. Spherical central balls are the familiar special case. Singularities or changing the set of worldlines invalidate this operation. [Sussman, exact dust equations and domain averages](https://arxiv.org/abs/1102.2663)

On an expanding piece a quadratic volume has V̇² affine in V, even if it has a nonzero linear term in t. The target right-hand side above is not affine on any open interval. Its analytic nonlinear term behaves as V²/b near zero, and cannot be affine elsewhere by analytic continuation for V>0. This rules out the exact matching independently of local bang-time variation in this flat-shell class.

**Judgments.** The two obstructions concern a common proper-time volume in specified dust models. They provide no test of light-cone averaging, selection of observers, or approximate fits over a survey window. The independent inputs are GR, conserved dust, its foliation and zero vacuum term, the domain and its weights, and either regional curvature and masses with common bang, or the mass and bang-time profiles up to radial gauge. The baseline with the same geometry and dust gives the same averages. No target scale, lapse readout or vacuum protection is derived. Models with spatial curvature and varying bang time in an exact spacetime, evolving domains, pressure, or different physical observer clocks require separate tests.

The [independent reviewer](../reviews/2026-12-09-transfer/reacting-sound-and-dust-volumes.md) derived the coefficients from the age integral, including the nonzero positive squared-curvature term, and checked the regular-interval continuation and parabolic volume measure.
