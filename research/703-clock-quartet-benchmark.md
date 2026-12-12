# 703 · A fixed-parameter comparison of the compact Ricci response

**LV2/P1.** [Benchmark 7f29a44](../predictions/clock-quartet-benchmark.md). Compare the exact distinct derivative of the marked curvature in [699](699-clock-quartet-launch.md) with the exact radiation-limit integral of [701](701-clock-quartet-duration.md) at h=10⁶ and N=50. Below we bound the change analytically, separately from the integration error. Use [702](702-clock-quartet-gravity.md)'s derivative algebra throughout. All estimates concern one classical preparation. They place no bound on quantum fluctuations.

## Smooth reconstructed coefficients

Set e=10⁻⁶, η=ρ⋆/(3M²H²)<4×10⁻³³, x=5.49×10⁻⁵⁶ at launch. In [700](700-clock-quartet-trace.md)'s variables put

    J²=1+η[a⁴/√(1+xa⁶)−1/√(1+x)],   a′=e J/a,
    U=−(1+x)^(3/2) a⁶/(1+xa⁶),
    ∂_Y=D= e J(1+xa⁶) a⁻⁴ (1+x)^(-3/4) ∂_a.

Subscript zero denotes radiation limit J=1, x=0 *in these regular expressions*. On 0≤z≤50, |a−a₀|<10⁻³⁵ by integrating (a²)′. The change of ℋ is below 10⁻³⁷. Background Y′=a³(1+x)^(3/4)/(1+xa⁶) changes by less than 10⁻³³.

For an explicit derivative check take |a−1|≤.02 in the complex plane, positive branches at one. The coefficients multiplying ∂_a have magnitude below 2e−6 and differ by less than 10⁻³⁷ by the displayed expressions, using |J−1|≤2×10⁻³². Here 2e−6 denotes two millionths. The functions U have magnitude below two and differ by less than 10⁻⁵³. Shrinking the radius by .003 per differentiation, Cauchy's inequality bounds the next norm by .001 times the preceding norm, and the next difference by .001 times the preceding difference plus 10⁻³⁴. Thus for j=1 through 4 the DʲU differences at common a are below 2×10⁻³⁴. The shift of a costs at most another 10⁻³⁵ for j≥1 by the same estimate on the remaining disk. Use 10⁻³³ for each coefficient including j=0 at equal z (for j=0 use the explicit derivative of −a⁶). The limiting derivatives are exactly those in 700–701. In particular through degree three the force U_Y has nonconstant part Lipschitz in the perturbation y=Y−Y_background with constant below 10⁻¹⁰ for ‖y‖≤10.

## Closing the scalar bound

Bootstrap ‖y‖,‖y′‖≤10, ‖y″‖≤100 together with 702's geometry. Write d=(∂Y)², t=F/V=x/[(1+x)^(3/2)(1+x U/(1+x)^(3/2))], S=√(1+td). In natural dimensionless variables the pressure after constant subtraction is P=−U−d/(1+S), with P_d=−1/(2S). The stress after subtracting the constant background vacuum tensor, in units of F, is P g_μν+∂_μY∂_νY/S. In particular its nonconstant normal and spatial projections are below 10⁶ as required by 702.

Here are conservative arithmetic details. Including background, first derivative norms are below 40 and coordinate second derivatives below 200 by the frequency bound and Y′ above. The inverse spatial metric has operator norm below 2 in the algebra. Thus ‖d‖<10⁴ and every coordinate first derivative of d is below 10⁶ by the product rule. Taylor substitution gives ‖U‖<3, ‖U_Y‖<.001, ‖t‖<10⁻⁵⁴, t_Y=−t²U_Y. Therefore S and 1/S differ from one by less than 10⁻⁴⁹, with first derivatives below 10⁻⁴⁷. These binomial bounds also follow by absolute series since ‖td‖<10⁻⁵⁰. They imply the stated stress bound, including the change to a spatial orthonormal frame by the binomial series for G^(−1/2).

The exact scalar equation is ∇_μ(∇^μY/S)+P_Y=0 with the partial derivative at fixed d. The correction P_Y+U_Y=d²t_Y/[2S(1+S)²] is negligible here. Multiplication by S leaves the canonical equation □Y−U_Y=0 to residual below 10⁻⁴² by the derivative bounds. Replacing the metric in the wave operator by its homogeneous part costs less than 10⁻⁴⁸ by 702, using the trace T for the velocity coefficient. These are spacetime estimates in the launched synchronous chart, prior to following the radiation. The stress estimates needed by 702 use only the initial bootstrap margins. There is no assumption of a uniform nonlinear amplitude radius.

For each mode use the oscillator pair (k y/a,y′). The time-dependent frequency contributes nonpositive diagonal damping and the off-diagonal pair is skew. The sum of initial Euclidean norms is three. The integrated nonconstant potential force is at most 50×10⁻⁹ on the bootstrap, so the norm stays below four. The equation then gives ‖y″‖<20. At launch the acceleration bound also follows directly by solving the coefficient of y″, which differs from its canonical value by less than 10⁻⁴⁸ from the first derivatives alone. This closes the joint estimate by continuity. The same oscillator bound holds for the radiation-limit solution.

## Error in the actual reading

Subtract the two scalar equations using the physical oscillator on the left. The source other than the Lipschitz difference has norm below 10⁻²⁹. Indeed the potential coefficient errors cost at most 10⁻³³(1+10+50+1000/6), the spatial frequency shift at most 10⁻³² and the damping shift below 10⁻³⁴. Initial field perturbations and normal perturbation velocities coincide. Integrating for 50 with Lipschitz factor at most 2×10⁻¹⁰ gives both field and velocity differences below 10⁻²⁷.

For W=(M²R−4ρ⋆)/F the exact trace is −4P−d/S. It differs from 4U+d by less than 10⁻⁴³. In the common chart the latter differs from its radiation-limit counterpart by less than 10⁻²³, by the same potential estimate, the two first derivative bounds and the inverse metric difference. It remains to check the event. By 702 the radiation coordinate velocity has norm below 10⁻⁵⁷ from the perfect-fluid momentum relation. Evaluating it along the displaced position multiplies that bound by at most exp(2‖ΔX‖) by Fourier translation. Integration gives ‖ΔX‖<10⁻⁵⁴. The proper-time correction starts at degree two in velocity, with norm below 10⁻¹¹⁰ over the interval. Inverting the time map changes its sign through degree three because its derivative also starts at degree two. Thus only one time derivative of W is needed, with norm below 10⁸ from the same first and second derivative bounds. The event correction is below 10⁻⁴⁴. Marking preserves the initial measure. No spatial volume Jacobian at readout enters.

Consequently even 10⁻²² times h³/24 bounds the absolute fixed-phase change, below .000005 and hence .001. This compares exact classical derivatives. The separately computed [701](701-clock-quartet-duration.md) integral is approximately .004583+.378094i. Its grid check is not interval arithmetic.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-quartet-benchmark.md). This result tests the actual compact action at fixed reference parameters with compensated ideal radiation, without a physical production mechanism, a thermal plasma calculation or a finite-amplitude remainder. The matched local scalar ties on the selected derivatives by 699. The limiting canonical comparison is supplied the potential and the same history. No UV cutoff or cosmological preference follows.
