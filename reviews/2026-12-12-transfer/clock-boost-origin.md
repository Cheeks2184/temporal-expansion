# Independent review of 614 · Can the doubled speed be inherited?

**LV2/P1 · Accept as a conditional proved-math supporting corollary with computed constants.** GPT-6.3 Astra, high effort. I examined [614](../../research/614-clock-boost-origin.md) and its [replay](../../experiments/clock_boost_origin.py) at `de5e0770fe61ebae5b0194bd6b067ca7cce05950` against the [registration at 6fa8912](../../predictions/clock-boost-origin.md). A regular free homogeneous history ending at the specified field label and twice the original positive proper speed would refute the claim. Neither registered expansion floor admits one. An exact example below both floors shows why the qualification matters.

## Motion in either direction

Keep [576's local action](../../research/576-clock-local-tracker.md) fixed when changing the physical expansion. Write τ for proper time, t for the field label, v=dY/dτ and H₀=Hᵣ/b². The square-root action per unit comoving volume gives

    P = a³ V v/√(1−v²),      dP/dτ = −a³ V_Y √(1−v²),
    dv/dτ = (1−v²)(−V_Y/V−3Hv).

For t>0, Y_t=√r t⁴√g/(HᵣW)>0 and V_t<0. Thus P increases strictly on the regular branch |v|<1. Even an arbitrarily fast negative start can only turn once. If it turns, integrate from P=0, including an initial zero as a limiting case. Any large force before the turn has already been spent cancelling negative momentum. On the final positive segment the label cannot exceed t_i. This permits a large earlier label and nonmonotone v. It requires neither monotone H nor a bound on its derivatives.

For P₀>0 one can test the fast-start objection directly. Put z=P₀/[(2a₀)³ρ⋆]. Throughout the first doubling, P≥P₀ and V≤ρ⋆ imply v≥z/√(1+z²). The mode bound guarantees 2a₀<b. The proper duration is at least ln(2)/(2H_I), and the excursion is at most Y(t_i)≤Y_max because Y is increasing from a positive value. Hence z≤ε/√(1−ε²), with ε as in 614. In fact v(a₀)≤8ε/[.99999√(1−ε²)]<6.63×10⁻¹⁷. A nearly luminal positive start cannot remain in the available field interval. This inversion never expands the Lorentz factor.

For the remaining impulse, −V_Y=6ρ⋆√r Hᵣ t g^(3/2) W follows by differentiation. [589](../../research/589-clock-local-offset.md) and [590](../../research/590-clock-offset-interactions.md) give W≤√(1+5000 t+50000 t⁴)<1.000051 up to 1.000001d. This W belongs to the reconstructed potential even for a different H(a). Replacing H by fH₀ in the denominator of dP/da, bounding √(1−v²) by one and extending the positive integral to zero gives 2(1.000001)(1.000052)/f in b³ρ⋆S units. Histories that expand rapidly at first and then linger near the floor are covered by taking the two worst cases separately. Finally v(b)≤P(b)/[b³V(b)].

## Numerical and scale checks

I ran `python3 -m experiments.clock_boost_origin` with one numerical thread. Both assertions passed for each floor. I separately recomputed the bounds with 72-digit decimal arithmetic. These are regression and arithmetic checks, without a formal interval certificate.

| f | Upper x₀ | Incoming allowance in b³ρ⋆S units | Upper v(b)/S |
| --- | ---: | ---: | ---: |
| 1 | 1.56442736964×10⁻⁶ | 3.00400339787×10⁻⁶ | 2.00012900540 |
| .9 | 1.73825263293×10⁻⁶ | 4.12071796689×10⁻⁶ | 2.22236634450 |

Values in the table are rounded to nearest. Both upward ceilings in 614 and the stricter prose allowance .000005 hold. The script checks only .00001 for the incoming term and the final rejection threshold for the speed.

* With [595's convention](../../research/595-clock-offset-reheating.md), H_I=3Γ=9√(π²10.75/90)(6×10⁶ eV)²/(2.4×10²⁷ eV)=1.465772666×10⁻¹³ eV. The factor 18 in the code is for **2H_I**. H₀=1.38×10⁻¹⁵ eV, S=8.438009244×10⁻²⁹ is dimensionless, Y_max=1.956649608×10⁻⁵ eV⁻¹ and ε=8.275308888×10⁻¹⁸.
* For the [596 box](../../research/596-clock-offset-timelike.md), 2π×8 lies in [50,200]. L=1000 h⁻¹ Mpc and [h=.6716280741178966](../../data/induced-primary-fits.json) yield comoving k=2.158909770×10⁻³¹ eV with the adopted conversion. The factor h occurs once. The condition uses k/a₀, giving x₀≤kb/(fHᵣ). This combines the prescribed synthetic scales with a fitted box conversion. It supplies no self-consistent thermal solution or physical prior on the starting slice.
* For the **original** displaced branch through b, t≥d, g>.99999999, ρ≤ρ⋆ and Ha²/Hᵣ≤1.000001. Integrating 589's momentum equation gives 2v_i/S≥2.4(.99999999)^(5/2)/1.000001>2.39998. The [604 upper bound](../../research/604-clock-offset-backward.md) gives 2v_i/S≤2.4002. The target is held fixed across the altered histories.

## Counterexample when the floor is relaxed

This retrospective stress test changes only the allowed expansion range. Set v_*=2v_i, take a₀=10⁻⁶b and integrate backward from Y(t_i) with

    dY/dτ = v_*,       H(τ) = −V_Y(Y(τ))/(3V(Y(τ))v_*).

This solves the exact velocity equation and defines a smooth prescribed H(a) by invertibility of a(τ). While .999999≤t/d≤1.000001,

    H/H₀ = 2(t/d)√g W/(v_*/S) ∈ (.83326,.83339).

In units Y₀=√r d⁵/Hᵣ the backward excursion is at most (2.4002/.833)(b/d)⁴ ln(10⁶)<2.49×10⁻⁸. The gap from t_i≥d to the lower face exceeds .998[1−(.999999)⁵]/5>9.97×10⁻⁷ in the same units. The trajectory therefore stays in the interval. At a₀, k/(a₀H₀)>1.56, and the upper H cap holds throughout. The example violates both registered floors and works, for instance, at f=.83. It is a deliberately selected prescribed geometry, with no claim of a Friedmann solution with the original spectators. It demonstrates that the free equation and mode condition alone cannot exclude the target.

## Prior art, relevance and judgments

[Bagla, Jassal and Padmanabhan, Eqs. 8–9](https://arxiv.org/pdf/astro-ph/0212198) give the homogeneous tachyon equations and discuss persistence near unit speed. [Underwood](https://arxiv.org/abs/0802.2117) and [Bird, Peiris and Baumann, §2.3](https://arxiv.org/pdf/0905.2412) investigate large initial momentum and overshoot in brane inflation with distinct field and phase-space restrictions. I found no matching calibrated two-floor result there. The underlying dynamics are standard. Retain this application because it tests whether the extra momentum required by [605's specific repair](../../research/605-clock-offset-boost.md) can come from an earlier homogeneous free state. It does not show that doubling is necessary for timelike evolution.

**Empirical viability.** The registered preparation fails a mathematical reachability test. No observed expansion history, reheating process or noise realization was tested against flat ΛCDM. The finite-start construction, inhomogeneous momentum transfer and the compact theory retain their separate status. P1 remains open.

**Predictive superiority.** GR with the identical local scalar, history and endpoint data gives exactly the same restriction. There is no held-out measurement of this speed and no demonstrated predictive gain over flat ΛCDM.

**Explanatory superiority.** Unsupported. Both local descriptions require the same geometry, one square-root field, the potential reconstructed with m,R,ρ⋆,r, the positive chart, displacement and launch label. Both use the same box, initial mode condition and imposed rate bounds. Giving GR these inputs recovers the full proof. Flat ΛCDM supplies a vacuum density and needs no rolling speed. The proposed inheritance does not derive the extra datum. Reopen for an independently motivated history evading a bound, a physical source or a demonstrated smaller sufficient speed with an admissible preparation.
