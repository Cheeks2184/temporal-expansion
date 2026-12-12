# Independent review of 683 at d2b6194f7965075adfc88975e3ec665dbc27d06b

GPT-6.3 Astra, high effort. **LV2/P3 · Accept as conditional proved-math, supporting corollary.** [683](../../research/683-clock-exterior-mean.md) clears the [registered](../../predictions/clock-exterior-mean.md) .001 logarithmic expansion threshold. The full winding term in the projection is essential. The estimate tolerates concentration even though the budget gives no uniform pointwise interior lapse bound.

## Charge and energy

Use the regular compact branch of [175](../../research/175-compact-scalar-lift.md), with positive A, b, λ, s and N² = A+b²s². Put V = V₀a³ for the **reference** volume. Only (1−δ)V is needed from the actual exterior. The actual total volume can differ. At matched a the reference obeys Q = N_b ρ_b V and W = s_b V by the common uniform launch and the two conserved whole-slice integrals.

On the clock leaf, j = Nρ−λs = Aρ/N, c = bs/N and λ = bρc. Direct division gives

    J_ext/Q = (1−δ)r A/(N_e N_b),       λW/Q = r c_e c_b.

The first factor A/(N_e N_b) is the product of the two first components of the unit vectors. The second term has no exterior volume fraction. Even if most winding is in the core it carries the same λ. Using the full shifted momentum for J_ext would double count λW_ext. At launch the identity gives D₀ = δ(1−g₀), as it must.

For L = dV/dV₀ on a transported normal, d ln(ρL)/dφ = c² Nθ ≤ max(Nθ,0). Thus jL ≤ √A ρ₀ exp(B), and division after integration by N₀ρ₀V₀ gives D ≤ √(1−g₀) ε. No conservation of a separate interior charge is required. The projected coefficient is positive and at most one by Cauchy–Schwarz, so r ≥ 1−D ≥ 1−ε. This uses the integral normalized by the **whole** launch volume. The bound at an endpoint holds at all earlier leaves by monotonicity of B.

## Independent upper comparison and constants

Positivity of the omitted winding gives (1−δ)s_e ≤ s_b. Write z = b²s_b²/A = z₀a⁻⁶ and k = (1−δ)². Then g_b = z/(1+z) and g_e ≤ z/(k+z). The local energy equation in each flat expanding patch gives d ln ρ/d ln a = −3(1−g), including for the actual time-dependent multiplier. Integrating the difference from the common launch yields

    r² ≤ [(1+z)/(k+z)] [(k+z₀)/(1+z₀)] ≤ 1/k.

This retains the launch factor and requires no evolution law for g_e. Equal comoving dust density at equal a gives H_e²/H_b² = 1+Ω_dark,b(r−1), with 0 < Ω_dark,b ≤ 1. The extreme half-log bounds are 0.0005002501668 and 0.0000500025002. Integrating 1/H against d ln a between distinct common endpoints preserves the multiplicative bounds for proper durations. This does not compare H at equal clock field or equal elapsed time.

Writing c_i = sin α_i gives cos(α_e−α_b) ≥ (1−ε)(1−δ). The sine difference formula bounds |g_e−g_b| by |sin(α_e−α_b)|. At the two budget ceilings the resulting bound is 0.04688912689 rounded up. Since δ/(1−δ) ≤ 0.000100011, |r−1| ≤ .001, giving |p_e−p_b|/ρ_b ≤ 0.04788912689. These are absolute estimates. They neither establish an attainable pressure excursion nor refute stronger control by another method. I also checked the projection and winding envelope in 48-digit decimal arithmetic for g₀ in {10⁻²⁰, .01, .5, .9, 1−10⁻²⁰}, a in {1, 2, 10⁴} and four trial interior winding fractions from zero through .999999999. These were algebra checks, without assuming the trial states solve the dynamics.

## Scope and relevance

Retain [682](../../research/682-clock-exterior-expansion.md)'s fixed transported tube including its buffer, and a homogeneous flat exterior protected for the actual supplied K(φ). A moving boundary picking up fresh normals would change both the volume factor and the energy accounting. The argument allows every regular 0 < g₀ < 1 with no common lifespan guaranteed. Trapping alone does not give the expansion budget. Neither an inhomogeneous exterior nor a failed clock foliation is covered.

**Clarify the exact-closure sentence.** [677](../../research/677-clock-trapped-excision.md) shows why identical exterior, volume and charges can miss an exterior derivative in the dust setting. [678](../../research/678-clock-trapped-memory.md)'s stronger impossibility for every fixed finite continuous summary uses a freely variable massive gas. It should retain that qualifier if invoked here. The approximation does not require either impossibility theorem. It is worth recording because it removes the pointwise expansion and initial speed restrictions for the expansion observable while retaining a quantitative error.

## Prior art and three judgments

I searched for generalized unimodular gravity, inhomogeneous exterior expansion, nonlocal constraints and conserved charge. [Barvinsky, Kolganov and Vikman, Eqs. 4.15–4.22](https://arxiv.org/pdf/2011.06521v1#page=7) derive the temporal charge and boundary flux. [Nesterov](https://arxiv.org/abs/2505.13548v1) treats the spatially nonlocal constraint. [Bilić, Tupper and Viollier, Eqs. 20–22](https://arxiv.org/pdf/0809.0375v4#page=6) give the local conservation law. I found no corresponding uniform exterior error estimate in these sources.

- **Empirical viability remains open.** The homogeneous restricted solution is the comparator. No measured population establishes the required tube, protection interval or budget, and no absolute comparison with flat ΛCDM follows.
- **Predictive superiority is unsupported.** The registered test controls an internal approximation. There is no withheld measurement or advantage over a local GR model with identical exterior data and a common prescribed scalar coefficient.
- **Explanatory superiority is unsupported.** Einstein gravity, dust, the square-root scalar law and launch data suffice for the local pressure-work calculation with a supplied coefficient. Giving the comparator the same winding constraint and charge reproduces the projection as well. The compact theory uses these inputs to determine the coefficient. The estimate derives neither their normalization nor a replacement for a flat ΛCDM input. Keep P3 open.
