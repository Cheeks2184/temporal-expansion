# 711 · One evolving state and the cost of removing the average

**LV2/P1 and P4.** [Protocol f28014d](../predictions/clock-quartet-transport.md). Use [710](710-clock-quartet-gaussian.md)'s successful h=11.80, λ=.08, n=64 state, fixed comoving filter and physical launch wavenumber K. Work in the leading radiation equation of [700](700-clock-quartet-trace.md) with a prescribed metric and unperturbed radiation. Here the initial Hessian is the limiting Z=1, μᵢ²=ρ⋆xᵢ. This changes μᵢ²Zᵢ by a relative amount below 10⁻⁵⁴ from the rounded benchmark convention, increasing it slightly. Define the initial state by the same rule saturating the normalized displacement cap with these limiting parameters. The following statements are marginal at each site and epoch, never a history of simultaneous outcomes.

## A decreasing covariance envelope

Set a=1 at launch. Write a prime for d/d ln a, yᵢ=ht for the initial ratio of physical mode wavenumber to H, y=a yᵢ, and Q for the linear field fluctuation. Use H=Hᵢ/a², μ=μᵢa³. The mode equation is Q̈+3HQ̇+H²(y²−6)Q=0 as in [701](701-clock-quartet-duration.md). Introduce

    b=H Q/μ,     r=Q̇/μ,     b′=−5b+r,     r′=−6r+(6−y²)b.

Its linear evolution transports the symmetric quantum covariance, with the ordinary a³ kinetic measure. Let α=5Ch²q²⟨1/√(t²+λ)⟩ where q,C are from 710. At launch the symmetric covariance of (ωb,r) is scalar on each real mode, for

    B=(α²−1)yᵢ²+α²h²λ,    ω=√(y²+B).

Indeed the mode ratio of the rms rate to the rms of b is 5Ch³/v=αh√(t²+λ), and the field-rate covariance is zero. α lies between .804 and .806. In these variables the evolution has diagonal entries −5+y²/ω² and −6. The sum of off-diagonal entries is (6+B)/ω. For all a≥1 the ratio y²/ω²≤1/.804²<1.55. The absolute off-diagonal sum is below 5. To check this, bound ω below by .804√(yᵢ²+h²λ). The positive numerator is at most 6+.806²h²λ. For negative numerator bound its magnitude by (1−.804²)yᵢ²−6−.804²h²λ, whose positive part divided by the lower denominator is increasing through yᵢ=h. Both endpoint bounds suffice.

The symmetric part plus identity is negative definite since 2.45·5>2.5². Thus each fundamental matrix has norm at most 1/a. Since the initial covariance in these coordinates is scalar, each component variance is bounded by its initial value times a⁻². As ω increases and y grows only as a, the variances of 5b, r and yb are each bounded by their launch values. Summation preserves this bound for the fixed window and cubic symmetry persists.

The rate and displacement intervals therefore still pass. For the timelike probability, the integrand from 710 can only increase for Maxwell radius s≤1/gᵢ, where gᵢ is the initial component rms. Discard the entire tail beyond that point to avoid assuming monotonicity for negative numerators. The lower probability exceeds .9900676. The statement covers every later time in the ideal equation. No approximation error for the actual universe at arbitrarily late times is implied.

## What the filter hides

Run python -m experiments.clock_quartet_transport. The [driver](../experiments/clock_quartet_transport.py) counts the same signed modes with all gains set to one. At launch the raw d and u are 1.63327 and 1.90641. Even changing the squeezing cannot bring both below 1/q. In fact put J=((2n−1)³−1)/(S³−1), the ratio of raw to filtered squared gains. Then √(du)≥√(Ch³J)>1.74 for the raw pair. This follows directly from the commutator. Even without Gaussianity, [709](709-clock-quartet-band.md) applies to this raw one-site pair with b there replaced by 1/(2Ch³J)<.166, far below its necessary threshold. This is an obstruction for any state of this truncated theory meeting the same two raw interval demands. Adding omitted modes and reporting another physical instrument requires a new reduction.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-quartet-transport.md). The supply of a squeezed initial covariance, prescribed radiation and finite band is common to a reconstructed GR scalar. A regulated detector can succeed while unsmoothed linear fluctuations violate the diagnostic. That matters for Taylor expanding the local action, but proves neither a breakdown of the quantum theory nor a measured failure of κ=2. No independent scale, predictive preference or explanatory saving follows. Nonlinear stress, metric response and production of the state remain open.
