# How quickly can the redshift of a regular planar horizon approach its boundary value?

**LV1/D47 and LV2.** The [charged example](357-charged-bulk-redshift.md) motivates the decision registered at f75497f. A decreasing static redshift per spatial scale from an ordinary positive-energy bulk would reopen the mechanism. Even if the redshift increases, its reciprocal could be proposed as the clock. Test both against the asymptotic law, allowing the radial metric to vary independently. The null-contracted Einstein equation for a time warp and its relation to horizon regularity are prior work. The consequence needed here is a lower bound on the redshift deficit without assuming a mass expansion. [Cline and Firouzjahi](https://arxiv.org/abs/hep-th/0107198v2) · [Gubser, Eqs. 5 and 12](https://arxiv.org/pdf/0812.5107v1)

Use a connected five-dimensional, static, planar isotropic exterior in Einstein gravity. Assume a monotonic areal radius r, a finite nonzero horizon radius R, and metric

    ds² = (r/L)² [−u(r)² dT² + d x²] + B(r)² dr².

The boundary coordinates T and x and the areal coordinate have length units. Take u,B>0 and smooth outside, u(R+)=0, u(∞)=1 and B(r)r/L→1. Proper spatial volume of a label cell is proportional to r³. A stationary proper clock divided by its spatial warp reads u dT. A minimally coupled null ray instantaneously tangent to the wall has coordinate speed u. A wall moving radially relative to this static frame acquires its own velocity factor. Impose the single tangential null inequality ρ_bulk+p_parallel≥0 in an orthonormal frame. A cosmological constant saturates this inequality.

Write s for outward proper distance, C=ln(r/L), A=C+ln u and use dots for d/ds. The two mixed Ricci components are −[Ä+Ȧ(Ȧ+3Ċ)] and −[C̈+Ċ(Ȧ+3Ċ)] for time and any one planar direction, respectively. Their spatial-minus-temporal difference gives

    Q = exp(A+3C)(Ȧ−Ċ) = (r/L)⁴ u′/B,
    dQ/dr = B exp(A+3C) κ₅² (ρ_bulk+p_parallel) ≥ 0.

The prime is d/dr. This derivation retains an independent radial metric. Q is the outward proper derivative with a geometric weight and has units of inverse length. The argument uses no lower bound on horizon temperature. If Q were negative at some radius, it would be negative throughout the interior portion of the exterior, forcing positive u to decrease from its zero horizon limit. Hence Q≥0. Since u has distinct horizon and boundary limits, Q(r₀)>0 somewhere. For all r≥r₀, integration yields

    1−u(r) ≥ Q(r₀) ∫ᵣ^∞ B(y)(L/y)⁴ dy,
    liminf[r⁴(1−u(r))] ≥ L⁵ Q(r₀)/4 > 0.

The integral asymptotic follows by bounding yB(y)/L between 1±ε at large y. No derivative of the asymptotic ansatz or assumption of finite total bulk mass enters. A neutral planar AdS black hole has u²=1−R⁴/r⁴ and saturates the fourth-power asymptotic with constant Q. For an extremal charged black hole Q can start at zero and grow at larger radii. These cases distinguish positivity somewhere from a universal positive horizon bound.

The restricted normalized lapse √(1+c/r⁶), c>0, decreases on every open exterior interval. Its reciprocal increases but has 1−u~c/(2r⁶), contradicting the integrated bound on any tail extending to the AdS boundary. Inverting the clock convention therefore does not restore the exact asymptotic shape. A reciprocal fit over a bounded interval is a different question. The bound has no model-independent coefficient and supplies no finite-precision observational exclusion.

**Scope and costs.** The proof needs a connected horizon-to-boundary exterior, the chosen physical boundary normalization, a static readout per areal scale, two-derivative Einstein dynamics and the tangential null inequality. A thin layer satisfying this inequality distributionally gives an upward jump of Q in outward proper distance and preserves the argument if the induced metric is continuous. Cutting at a finite wall removes the boundary-tail conclusion. A negative jump, different asymptotics, a moving clock or a new coupling changes an explicit premise. Neither an energy condition nor the clock convention determines the gravitating density, transition cell volume or spectator vacuum. The equal-input Einstein baseline proves the same bound for any such material. The result restricts a class of proposed explanations, gives no held-out prediction and changes no empirical cosmology score. No model of cosmological perturbations is inferred.
