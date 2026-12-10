# How much expansion can a signed kinetic operator produce?

**LV1/D47 and LV2.** A [referee's twelve-site state](../reviews/2026-12-09-transfer/vortex-and-quantum-volume.md) gives positive instantaneous excess expansion when the one-step coefficient is a>0 and the two-step coefficient is −a/8. The total kinetic energy is nonnegative. The test at e98685d asks for the best rate obtainable across arbitrary preparations of this same operator. The sign of one instantaneous excess is insufficient to generate the positive late dust coefficient. Generalized holonomy representations and the ordinary dust-time construction motivate testing kinetic terms beyond a single step. This particular polynomial is the referee's control. [Higher-spin Hamiltonians](https://arxiv.org/abs/1612.07615v1) · [Dust-time construction](https://arxiv.org/abs/1306.4995v1)

Keep note 388's positive half-lattice of physical volumes with step δ, the square-root-volume ordering and the compression of each shift by zero extension. Take dust proper time, W=〈V〉 finite and positive, D=〈A〉>0 the conserved dust energy, x=D/W and 3H=Ẇ/W on the Ehrenfest domain. The positive realization uses the closure of the nonnegative energy form. The Einstein normalization is aδ²=3/(2M²). For a pure state Fourier-transform the zero extension of u=√V ψ/√W. Its squared modulus gives a normalized measure on the dimensionless angle θ. The likelihood of this angle is a mathematical representation of these two expectation values. Mixed states give a convex mixture weighted by the component volumes.

    q=1−cos θ,        g=q+q²/2,         0≤q≤2,
    x/a=〈g〉,          3H=aδ〈g′(θ)〉.

Here g′=(1+q)sin θ up to the common convention for time orientation. This follows directly from the compressed one- and two-step commutators in [note 388](388-dust-time-quantum-volume.md); no assumption of a sharply peaked state is required.

## Exact boundary of the normalized rate

On 0<θ<π, g increases from 0 to 4. Define f(g)=g′ there and extend it by zero at both endpoints. On the other semicircle |g′| has the same value f(g). The sign of the second derivative of f with respect to g is the sign of (log g′)″ with respect to θ. Writing c=cos θ gives

    (log g′)″ = (2c−1)/(2−c)² − 1/(1−c²).

After multiplication by the positive common denominator its numerator is 6c−5−2c³. It increases on (−1,1) and reaches −1 at c=1. Thus f is strictly concave. Jensen's inequality gives |3H|≤aδ f(x/a). The bound is sharp in the closure of possible pairs (x,H). Take u_j=exp(−ijθ)/√n for 1≤j≤n. Its step-k overlap tends to exp(ikθ). At each finite n this u corresponds to the normalizable state proportional to V^(−1/2)u, with finite W and finite support. Both time orientations are available. This sharpness concerns rate versus ratio x; it does not assert attainability at separately prescribed D and W or along a single trajectory.

Put q_x=√(1+2x/a)−1. Squaring and using the Einstein calibration gives the full upper boundary

    3M²H²−x ≤ a(q_x²−q_x⁴/2) ≤ x²/a,       0≤x≤4a.

Positive excess is possible in the interior 0<q_x<√2 for pairs sufficiently close to the upper boundary. Near the dilute limit even the supremum falls quadratically in x. The result applies at every regular time independently of the evolution that led to the state.

## A finite exclusion scale

The restricted target requires 3M²H²−x=K/√(W²+U²), where U>0 is the material transition volume and K>0 the extensive rolling energy. Whenever W≥U the target excess is at least K/(√2 W); the quantum bound is at most D²/(aW²). In particular no state of this operator can match the prescribed rate at

    W≥U   and   W>√2 D²/(aK).

The dimensions on the second right-hand side are volume. The test is at equal independently measured dust energy, mean volume, Newton constant and proper time. A second zero of a different dispersion with larger curvature, a new conserved sector, a different operator ordering or a different expansion readout needs its own check. The result verifies the referee's asymptotic inference for this symbol and strengthens it to a finite-volume bound. It leaves the general signed family outside this classification.

**Reviewed assessment.** This is a conditional viability obstruction for a proposed purely geometric source. The inputs include the gravity quantization, half-line edge, δ, coefficient ratio, energy calibration, dust clock and state. The Einstein comparator given the same quantum kinetic law, state and readout has the same bound. The instantaneous counterexample survives; its large-volume continuation cannot supply the rolling energy. The derivation adds no empirical likelihood, prospective advantage, transition scale or vacuum selection.

The [independent review](../reviews/2026-12-09-transfer/signed-envelope-and-condensate-clocks.md) checks the derivation and the scope of its physical readout.
