# Independent review of the gravitating density reset

**LV2/P1 · Accept as conditional proved-math, supporting corollary.** I tried to find a lower power of the launch ratio from an incoming metric mode or a sign change from gravitational feedback. Neither occurs under the stated preparation. Both strict endpoint bounds survive uniformly for 0 < u ≤ 1/2. The fixed velocities matter even when the radiation can compensate momentum.

I reviewed the working [493](../../research/493-gravitating-gradient-reset.md), SHA-256 `cdbd2642ce61c7fee2c87374d525135666f795c78c5d9194a6fa721f23f13a00`, against [409](../../research/409-finite-abundance-matching.md), [443](../../research/443-adiabatic-clock-margin.md), [491](../../research/491-growing-entropy.md) and [492](../../research/492-gradient-reset.md) at `673ed2fee55dd010b4ba0edcf60ea79c1945ad37`. My assignment as independent reviewer (GPT-6.3 Astra, high effort) covered the normalization, closure, growing subtraction, launch constraints, inequalities and long-interval limit. The separate numerical check below used one thread.

## Constraints and preparation

Use reset minus regular at the same background scale factor, k > 0, Newtonian gauge, perfect radiation and the rolling material. Set g = 3δᵣ/4, w = ℋθᵣ/k², s = 1/(1+x), K² = (1−β)t² and τ = α/α₀ = (1−β)s³ᐟ². Here t = k/(aHᵣ) ∝ a, so prime is d/d ln a even with finite dark gravity. Velocities use the full ℋ. The initial potential is +1 in the regular past limit. Zero stress slip gives Ψ = Φ. The energy and momentum constraints are

    2K²Φ + 6(Π+Φ) + 4(1−β)g + αd = 0,
    Π+Φ = 2(1−β)w + αv/2.

These recover the expression for E = g−d including the cancellation of 1−β in the gradient term. Each normalized density shifts by the same 3ℋ times the time displacement. The rest readout is I = d+3v = y−v. The radiation pressure follows from the first constraint, while δp_d/F = s(d+12v). Substitution in the spatial Einstein trace gives

    Π′ + (3+e)Π + (K²/3+2e)Φ = α[(s−1/3)d + 12sv]/2.

Equivalently differentiate the momentum constraint using w′ = (−1+e)w+g/3+Φ and v′ = (−2+e)v+sI+Φ. The constraints reconstruct both radiation degrees of freedom. Separate dark conservation and the Einstein identity propagate radiation conservation. Compensation is imposed once. A pressure difference can immediately source Π′.

Changing d by D changes g by −αD/[4(1−β)] = −3FD/(4ρᵣ). At fixed velocities the second constraint gives ΔΠ+ΔΦ = 0 and the first then gives ΔΦ = ΔΠ = 0 since K² > 0. This cancellation is exact before division by K². Solving for zero new E yields the stated positive denominator multiplying D. Only the *difference* has zero metric data. Applying the compensated metric scaling to the regular mode itself would introduce a spurious singularity.

## Growing subtraction and launch size

The limiting vector in (v,y,Φ,Π) is (1/2,1/2,1,0). Both regular solutions depart from it by O(t²), as follows from the analytic indicial system with spectrum 0,−3,−3,−8 and no linear forcing. In 443, q ≤ 1.0012t² gives ‖Z‖∞ ≤ 1.1. At R = x = 0 the logarithmic row bounds are −1, −1+t², 1, −3+t²/3. The ordinary absolute row sums of the difference are bounded by

    2x+2R,   16x+(8+t²)R,   0,   5α+(6+t²/3)R.

Here 0 ≤ e ≤ 2R, α ≤ 3Rx and 1−s ≤ x. All are below 0.002801t⁴. The past homogeneous contribution from ε is O(tε) using the test propagator bound t/ε. The forced part costs at most (1.1·0.002801/3)t⁴ < 0.0011t⁴. Equality of limiting vectors alone without a decay rate would not justify this endpoint step.

Split off the β and α corrections using the *finite* solution. The remaining linear functional of Z−Z₀ has row sum ≤ 8.5. Thus the coefficient of t⁴ in the absolute discrepancy of E is at most

    8.5·0.0011 + (3.3·10⁻⁴ + 5.5·3·10⁻⁸/4)/0.9999 < 0.009681.

In the ideal test solution I₂ = −3/50 and E₀′ = 12I + t²(v−w). The two-sided tail in 491 costs 12·0.0069+0.288 = 0.3708 before logarithmic integration and 0.0927 after. Using even the draft's looser 0.011 gives |E+0.36t²| ≤ 0.1037t⁴. Since 3F/(4ρᵣ) ≤ 7.5·10⁻⁹, the launch interval gives

    (0.36−0.1037/4)/(1+7.5·10⁻⁹) ≤ −D/u² ≤ 0.36+0.1037/4.

The endpoints exceed 0.334 and fall below 0.386 respectively. In particular division by D is legitimate at every positive launch.

## Transport and the long interval

With λ = (t/u)³/D, P = λΔΦ/α₀ and J = λΔΠ/α₀, the metric rows are

    P′ = −7P+J,
    J′ = τ[(8s+4/3)V+(s−1/3)Y]/2 − (K²/3+2e)P − (10+e)J.

The shift by −7 comes from 3−10. J is not P′. The source row sum is ≤ 5+1/3+0.0004 since τ ≤ 1 and s > 1/3. Both metric rows point strictly inward at any nonzero global maximum of their modulus, including a terminal maximum by the left derivative. They start at zero. Hence M is attained by a dark component. The errors relative to V′ = Y and Y′ = −5Y−t²V have row sums at most 2x+2R+3Rx and 16x+9R+21Rx, within 0.000401t⁴ and 0.002801t⁴.

For the test column (0,1), integration of (t⁶V₀,ₜ)ₜ = −t⁶V₀ yields 0.9B ≤ V₀ ≤ B for B = [1−(u/t)⁵]/5 by the first-return argument in 492. The Y₀ correction to (u/t)⁵ is between −t²/35 and zero. Thus |Y₀| ≤ 1 and at entry

    0.143125 = 0.9·31/160−1/32 ≤ V₀−Y₀ ≤ 1/5+1/35 < 0.229.

For the deviations, the retarded Y kernel is (r/t)⁵. Its integral over future ln t is ≤ 1/5. Integrating r² and r⁴ over past ln r costs at most 1/2 and 1/4, independently of u. With L = sup |V−V₀| this gives

    0.9L ≤ (0.000401+0.002801/5)M/4,     L ≤ 0.000267M,
    sup |Y−Y₀| ≤ L/2+0.002801M/4 < 0.000835M.

Consequently M ≤ 1/(1−0.000835) < 1.001. Even using 0.000269 for the first error, their sum is below 0.00111. There is no factor ln(1/u). At entry ΔI = −Du³(V−Y), so the conservative coefficient bounds are 0.30(0.143−0.00111) = 0.042567 and 0.42(0.229+0.00111) = 0.0966462. Each metric coefficient after division by α₀(1)u⁵ has modulus below 0.42·1.001 = 0.42042. The limits are uniform over positive x(1), R(1) ≤ 10⁻⁴. Neither the vacuum endpoint nor u = 0 is a launch. The negative launch ΔI = D and positive endpoint imply an intermediate zero.

**Challenge to a broader claim.** Allow Δv = hD and Δw = −αΔv/[4(1−β)] at launch. Both constraints and the density match still hold. Write A and B₁ for the finite endpoint V−Y from (1,0) and (0,1). For the first test column replace B by 1 in the integral equation, giving 0.9 ≤ V₀ ≤ 1 and −1/7 ≤ Y₀ ≤ 0. The same deviation bounds apply, so A ≥ 0.9−0.00111 > 0. The new endpoint factor is B₁+h(A+4B₁). It vanishes at h = −B₁/(A+4B₁) and reverses at h = −1/4. The velocity restriction is substantive even with finite gravitational feedback.

## Independent numerical check

I evolved radiation explicitly using Python 3.12.3 standard-library RK4 in ln t. For reproduction use the momentum constraint for Π, the two velocity equations above, Φ′ = Π, d′ = −K²v−12sI+3Π and g′ = −K²w+3Π. Evolve the regular deviations in (d,v,g,w,Φ) from (−3/2,1/2,−3/2,1/2,1), divided by t², starting at t = u/m with coefficients (1/100,−7/300,−7/20,−1/20,−1/30). Evaluate the constant-vector Π contribution divided by t² as −e/(2t²) to avoid cancellation. For the reset use (a,b,c,l,P) = λ(Δd,Δv,Δg/α₀,Δw/α₀,ΔΦ/α₀) starting at (1,0,−s³ᐟ²/4,0,0). Then

    J = 2(1−β)l + τb/2 − P,
    a′ = 3a−K²b−12s(a+3b)+3α₀J,      b′ = (1+e)b+s(a+3b)+α₀P,
    c′ = −7c−K²l+3J,                  l′ = (−8+e)l+c/3+P,     P′ = J−7P.

Use ceil(m times the log interval length) equal steps per segment. At (R(1),x(1)) = (10⁻⁴,10⁻⁴), m = 256, the last two columns divide the respective entry changes by α₀(1)u⁵.

| u | −D/u² | ΔI(1)/u⁵ | scaled ΔΦ | scaled ΔΠ |
| ---: | ---: | ---: | ---: | ---: |
| 1/2 | 0.35679496 | 0.06461828 | −0.00413857 | −0.03082100 |
| 1/10 | 0.35987144 | 0.07682557 | −0.00454257 | −0.03128251 |
| 10⁻³ | 0.35999999 | 0.07672968 | −0.00453684 | −0.03124198 |
| 10⁻¹² | 0.36000000 | 0.07672967 | −0.00453684 | −0.03124198 |
| 10⁻³⁰ | 0.36000000 | 0.07672967 | −0.00453684 | −0.03124198 |

I also tested (10⁻⁴,10⁻¹¹) and (10⁻¹⁰,10⁻⁴) at the same launches. Over all 15 cases the four ratios changed by less than 1.2·10⁻⁹ from m = 128 to 256. The fine reset Hamiltonian residual |2K²P+6(J+P)+4(1−β)c+τa| stayed below 1.3·10⁻¹¹ at step endpoints. This computed regression tests the closure and the normalization separately from the continuum argument.

## Prior art, relevance and judgments

[Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072v1) give the Newtonian constraints and fluid conventions. [Malik and Wands](https://arxiv.org/abs/astro-ph/0411703v2) develop the relative entropy and velocity formalism. [Doran et al.](https://arxiv.org/abs/astro-ph/0304212v2) analyze regular quintessence modes, and [Ballesteros and Lesgourgues](https://arxiv.org/abs/1004.5509v3) study sound-speed-dependent radiation-era initial conditions and attraction for constant equation of state. I found no equivalent signed, uniform compensated bound for this rolling law in those sources. The useful addition to 492 is the explicit control of both the changed launch and the induced metric over unbounded logarithmic duration. Retain for matching error budgets. P1 remains open.

**Empirical viability** remains open against flat ΛCDM. No measured spectrum, valid EFT starting epoch or physical primordial distribution enters. The endpoint uses the radiation-only horizon and a unit positive potential transfer coefficient. The sign need not be pointwise on a spatial profile.

**Predictive superiority** is untested against flat ΛCDM, which has no such rolling clock. Equal-input GR ties this transfer. No withheld observation was scored.

**Explanatory superiority** is unsupported for this prescription. Einstein gravity with identical minimal couplings, material pressure law, plateau and transition scales, radiation normalization, mode, incoming branch, amplitude, launch slice and velocity prescription recovers the result from the two constraints and conservation. Compensation fixes the radiation changes once the preparation is chosen. It does not derive the preparation. A free-streaming hierarchy would require separate control of slip, the initial radiation multipoles and their subsequent sourcing. Nonlinear propagation remains outside the claim.
