# 181. The regular exponential branch at the radiation endpoint

**LV2 and LV3.** Can exponential quintessence compete with the restricted distance fit if radiation must dominate arbitrarily far into the past of the classical background equations? Exact rest at a finite early surface fails this stronger test for positive slope. The [fixed-coordinate design](../predictions/asymptotic-radiation-witness.md) at 4fc7102 keeps the two slopes, limiting potentials, calibration choices, covariance and restricted reference scores from the training comparison. The differential equations contain ideal radiation, separately conserved dust, Einstein gravity and a canonical exponential. No primordial observation or Planck-era extrapolation of a measured law enters. Radiation fixed points and thawing quintessence trajectories have extensive prior art. [Alho and Uggla](https://arxiv.org/abs/2306.15326) · [Copeland, Liddle and Wands](https://arxiv.org/abs/gr-qc/9711068v2)

**Variables and equations.** Normalize densities by today's matter density and H by Hₘ=√(ρm₀/3M²). In these units r=ρᵣ₀/ρm₀>0, p=χ̇/(√6 M Hₘ), V is the dimensionless positive exponential potential, and P=a³p. Write F=a²H/Hₘ. The expanding branch has

    F² = r+a+a⁴V+P²/a²,
    dP/da = c λ a⁴ V/F,          d ln V/da = −√6 λ P/(a² F),    c=√(3/2).

**What radiation dominance removes.** Suppose (p²+V)a⁴/r→0 for a solution on 0<a≤d, with finite λ≥0. Then P=o(a) and F→√r. The logarithmic derivative |d ln V/d ln a| tends to zero. For any fixed 0<ε<1 this bounds V by a constant times a⁻ᵋ near zero. Integrating the force from P(0)=0 now gives P=O(a⁵⁻ᵋ). Inserting that bound in d ln V/da shows its absolute integral to zero is finite. Thus V has a finite strictly positive limit V*, and

    lim P/a⁵ = c λV*/(5√r) = B.

This removes the independent homogeneous momentum mode. It leaves the density V* undetermined. At λ=0 the regular solution is P=0, V=V*. For λ>0 regular P is strictly positive at every positive a. Imposing exactly zero P at a finite starting surface chooses a different solution.

**Existence at fixed V*.** Put U=P/a⁵ and ℓ=ln(V/V*). Integrate the two equations from zero, using

    U(a)=cλV*∫₀¹ x⁴ exp(ℓ(ax))/F(ax) dx,
    ℓ(a)=−√6 λ∫₀ᵃ z³ U(z)/F(z) dz,
    F²=r+a+a⁴V*exp(ℓ)+a⁸U².

These Volterra equations have a unique bounded continuous solution near zero. For detail, restrict |U|≤2B+1, |ℓ|≤η with exp(η)<2. The first equation maps into this U range since F≥√r. The second maps into |ℓ|≤η on a sufficiently short interval [0,d]. On the box the Lipschitz bounds for the two rows in the sup norms of (U,ℓ) have orders (O(d⁸), O(1)) and (O(d⁴), O(d⁸)). These follow by differentiating 1/F and the exponential on the box. First give U a sufficiently small fixed weight in the maximum norm, then shrink d. The map is a strict contraction. The integral equations are differentiable at positive a, so ordinary uniqueness extends the solution. Scalar energy decreases with expansion and is bounded by V*. The positive Friedmann root and finite p,V then give continuation to a=1. The inequalities also give an early dominance bound (p²+V)a⁴/r≤V*a⁴/r. This is a classical homogeneous initial-data result under the specified thermal and gravitational assumptions.

**Starting enclosure.** On 0<a≤d, positivity and scalar energy conservation give 0≤P≤B a⁵ and 0≤ln(V*/V)≤L(d)=3λ²V*d⁴/(20r). With Fmax²=r+d+d⁴V*+B²d⁸, the regular initial velocity is between B d² exp(−L)√r/Fmax and B d². The replay starts at the upper velocity and limiting potential and shrinks the starting surface. The enclosure bounds the omitted early interval. The later distance error is assessed by numerical refinement.
