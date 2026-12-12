# 688 · Slower volume expansion with a positive acceleration shift

**LV2/P2.** [Protocol 965a3bd](../predictions/clock-volume-hubble.md). The choice of expansion estimator matters in [second-order averaging](https://arxiv.org/abs/1011.3959). Take the volume of a complete dark clock slice and dT=⟨N⟩dφ with proper averages. Set a_V proportional to V^(1/3), H_V=d ln a_V/dT. Compare with the flat homogeneous solution H at equal V, winding, charge and dust mass. Use [564](564-clock-volume-general.md) and the one-mode scalar growing preparations of [565](565-clock-growing-acceleration.md) and [566](566-clock-growing-lift.md). There are no linear homogeneous or tensor perturbations here.

## The missing curvature term

On a flat periodic background the integral of spatial scalar curvature has zero first variation for every smooth metric variation. The linear integrand is a double divergence. Thus no second-order metric coefficient enters the quadratic integral, and a spatial gauge change at linear order is immaterial by diffeomorphism invariance. Remove the longitudinal metric perturbation to compute with γ=a²exp(2ζ)δ. Exactly for this representative,

    ∫R₃ dV = a ∫ exp(ζ)(−4Δζ−2|∂ζ|²) d³x = 2a ∫exp(ζ)|∂ζ|² d³x.

In 541 notation let L=q²z−P, t=L+3bz and C=bM+fD−L. The first-order curvature amplitude is 4H²C, so ζ=C/q². In the following quadratic expressions multiply all amplitude products by the same cosine mean square 1/2, likewise for sine products.

Averaging the Hamiltonian constraint gives ⟨θ²⟩/9=⟨ℰ⟩/(3M_P²)−⟨R₃⟩/6+⟨|Σ|²⟩/6. For H_V² subtract Var(θ)/9 and add 2H⟨ℓ δθ⟩/3 through second order where ℓ=−gD. The mean energy terms are the [684](684-clock-volume-work.md) dark excess and the dust tilt at fixed rest mass. With the common mean square suppressed, the quadratic coefficient of (H_V²−H²)/H² is therefore

    B = (gfD² + b q²z² − C²/q²)/3 + (L²−t²)/9 − 2gDt/3.

There is no arbitrary homogeneous spatial curvature parameter on this fixed flat background torus. This statement concerns the perturbative integral, not the sign of curvature for general data.

## A differential test and the high-frequency sign

With primes d/d ln a_V and n=b+f, the coefficient of the acceleration shift divided by H² must be (1−n)B+B′/2, since ä_V/a_V=H_V²+(H_V²)′/2. The [driver](../experiments/clock_volume_hubble.py) substitutes the four [541 equations](541-acoustic-growing-bound.md) without normalizing the evolving wave by M before differentiation. The exact rational residual against 564 vanishes. This tests the lapse contribution and pressure weight independently of a numerical difference.

At fixed late a, [565](565-clock-growing-acceleration.md) gives L,t,D=O(q⁻²), q²z=P+L and C=bM+O(q⁻²). Thus

    q² B/M² = b[(P/M)²−b]/3 + o(1).

The limiting smooth growth rate obeys (P/M)²<Ω_m=2b/3. The speed correction is negative from the curvature term, even when the acceleration correction is positive. The latter concerns a derivative of the evolving speed difference. These are signs of shifts at fixed volume. Neither fixes the absolute acceleration.

Run python -m experiments.clock_volume_hubble with SymPy, NumPy and SciPy. In order z=1,.5,0, the scaled fine results are

| k/H₀ | z=1 | .5 | 0 | maximum absolute leading residual |
| ---: | ---: | ---: | ---: | ---: |
| 150 | −.15502420 | −.09444007 | −.02999069 | .00011836 |
| 300 | −.15493540 | −.09439822 | −.02998069 | .00002957 |
| 600 | −.15491322 | −.09438778 | −.02997820 | .00000739 |

The largest refinement change is below 1.1×10⁻¹⁵ using the same divided variables and solver tolerances as 565. This is a repeatability test. The two runs share equations and algorithms. All nine signs and both tolerances pass.

**Judgments.** Conditional proved-math and computed supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-volume-hubble.md). This controls a quadratic coefficient on a mathematical dust history, without a nonlinear remainder, thermal transfer or measurement on the past light cone. A constrained GR fluid with the same clock and sector ties. ΛCDM needs a declared comparison slicing. No empirical or explanatory advantage follows.
