# 433. Does regularity of the unnormalized clock protect the early pressure law?

**LV2/P4, foundations relevant to P1.** For a constant coefficient, [note 430](430-acceleration-radiation-transfer.md) gives an early fractional kinetic correction growing as a⁻⁸ at fixed comoving k. Test whether a local action analytic in the unnormalized scalar gradient can have that same divergence. An analytic counterexample for the *isolated* acceleration term, valid on unconstrained field derivatives, would defeat the proposed suppression. Compare the clock-only and Einstein descriptions with the same premise and all the same coefficients. No survey or parameter scan enters.

## A condition on the local action

Write v_μ=∂_μφ, Y=−v² and z=AY where A>0 is the clock-rate calibration of the base action. At regular timelike gradients u_μ=−v_μ/√Y. Its acceleration is the negative orthogonal gradient of ln √Y. In the local action β(z)a_μa^μ/2 the exact numerator can be expressed with two polynomial contractions of the Hessian:

    4Y³ a_μa^μ = Y (∇Y)² + (v·∇Y)²,        ∇_μY=−2 v^ν∇_μ∇_νφ.

Assume that this *local density itself*, with no integrations by parts or compensating operators, extends as a real analytic function of the gradient and Hessian through small null gradients, including nonzero null vectors. This is a premise about a possible underlying scalar action. A material defined only for timelike normals can violate it. Choose a fixed nonzero null v and a symmetric Hessian for which v·∇Y≠0, for example H_μν=t_μt_ν with v·t≠0. Along an analytic transverse path crossing v²=0 the numerator stays nonzero. The inverse function theorem lets one use Y as the path coordinate. Dividing the assumed analytic density by this numerator shows β(AY)/Y³ must extend analytically at zero. Conversely β(z)=z³B(z) with analytic B makes the displayed density analytic there. Requiring a limit only on the exactly homogeneous FLRW path would impose no restriction since the acceleration vanishes on that path. Including null vectors in an open neighborhood of zero is stronger and supplies the necessity argument.

The polynomial contractions belong to the established quadratic scalar-tensor operator basis. This is an off-shell restriction on one representative of one term. It does not classify degenerate actions, guarantee a well-posed coupled Cauchy problem, enforce regularity of the full constrained volume theory, or forbid cancellations involving independent curvature and Hessian operators. A separate reference current defining a preferred direction also changes the allowed invariants. [Langlois and Noui](https://arxiv.org/abs/1510.06930v2) · [Geometric decomposition](https://arxiv.org/abs/2012.10218)

## Uniform bound on the expanding background

On the base branch take x=R a⁶, R=(1−Y₀)/Y₀, with Y₀=−w₀, a₀=1. Then c²=1/(1+x), z=1−c²=x/(1+x), ρd=ρ⋆/√(1+x), and h=ρd z. Because the acceleration vanishes on the background, perturbing β(z) first contributes at cubic perturbative order. The rest-pressure calculation in note 430 therefore uses its background value. Substitution gives the exact linear kinetic correction

    r = B(z) k² R^(1/3)/ρ⋆ × x^(5/3)/(1+x)^(5/2).

If |B|≤B_max on 0≤z≤1, the scalar factor attains its unique positive maximum at x=2. Its logarithmic slope with respect to x is 5/3−(5/2)x/(1+x). Thus for 0<k≤k_max and all positive a,

    |r| ≤ (2^(5/3)/3^(5/2)) B_max k_max² R^(1/3)/ρ⋆.

Constant |B|=B_max attains the bound. Near the early endpoint r is O(a¹⁰). With the separate boundedness premise at the late endpoint it is O(a⁻⁵) there. Local analyticity at zero alone places no bound on B at z=1 or on its normalization. A prescribed fractional tolerance δ in the instantaneous pressure law C/c² requires, as a sufficient condition for both signs, that the right-hand side be at most δ/(1+δ). In that case 1+r>0 over the band. This is a bound on this operator's linear constitutive effect; a cosmological transfer still accumulates its time-dependent influence. No extension of the base EFT or regular initial state all the way to a=0 has been established.

**Judgments.** This construction removes the early divergence of the isolated correction for a specific regularity class. It supplies neither an empirical viability result nor predictive superiority to ΛCDM. The original clock and label symmetries permit a constant coefficient on their timelike domain. The analytic extension, the matching scale B_max and the remaining operators are additional physical inputs. The same regular scalar action in GR gives the same bound. Explanatory superiority is unsupported against that baseline. Conditional, supporting, corollary; scientific review pending. The next test is whether regularity of the *combined* operators, modulo covariant integrations by parts and the physical label constraints, permits a less suppressed mixed scalar readout.

**Subsequent review at 1800ddd.** [Independent scientific review](../reviews/2026-12-10-transfer/derivative-regularity-and-radiation.md) accepts the single-component gravity reduction, both signed finite radiation responses and the isolated-density analytic criterion. Its polynomial cancellation preserves the calibrated background and linear tensor action and changes a low-energy scalar pole. Controlling the combined action in mixed-species transfer remains open.
