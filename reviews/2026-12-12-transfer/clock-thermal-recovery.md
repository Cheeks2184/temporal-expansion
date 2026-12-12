# Independent review of note 624 at c43fa9db34c67b9a97b7ef431a1b2d07df834efd

GPT-6.3 Astra, high effort. **LV2/P1 · Accept the conditional result with one proof correction.** I checked [624](../../research/624-clock-thermal-recovery.md) against the [test at 3208ad8](../../predictions/clock-thermal-recovery.md). The uniform bound on |ln(H/H_rolling)| is below .00065, clearing .001. Record a supporting proved-math corollary conditional on the rate envelopes, with a computed thermal example. The argument needs the following repair at line 35.

## Density estimate outside its stated box

[580](../../research/580-clock-local-basin.md) bounds |ln(ρ/D)| by 11r a⁶ b for b≤.04. At 10⁻⁶ the proof has only b≤.45. It reaches .009 by 10⁻⁴. The smaller-box estimate does not extend to the larger box in general. For u=r a⁶ the exact ratio is

    (ρ/D)² = (1+u)/(1+u exp(6y))² + u exp(2w)/(1+u).

At y=.45 and w=−1.125, |ln(ρ/D)|/(ub) tends to (exp(2.7)−.5−.5 exp(−2.25))/.45 >31 as u→0. This challenges the inference from the box alone, without claiming that the prepared trajectory hits the corner.

**Repair.** Use conservation from rest throughout the early interval. Before d the field label t≤2d, and from d through .1 it satisfies t≤a exp(.45). Therefore V≤ρ≤ρ⋆ and both ρ and D lie in

    [ρ⋆/(1+.4×10⁻⁶ exp(2.7)), ρ⋆].

The common positive physical spectators give |ln(H/H_rolling)|≤½ ln(1+.4×10⁻⁶ exp(2.7))<2.977×10⁻⁶ through .1. This replaces the contested invocation of 580 without any tighter information on q.

## Launch and forcing

In [589](../../research/589-clock-local-offset.md) the physical and ideal normalized H factors have different lower bounds here. With ρ⋆/R≤50000, m/R≤5000 and t≤2d the quoted upper bounds 1.001 hold. Dividing P_a by C d a⁴ gives a lower bound 6×.99999³/1.001>5.98 and an upper bound 12×1.001/.9<13.36. Positive force starts P from zero and implies increasing t. Integrating gives P(d)/(C d⁶)≥1.196[1−(.0015)⁵]>1.19. The upper bound 2.672 gives Y_a/(L d a³)≤2.672/(.9×.99999)<3. With Y_t≥.998 L t⁴ this yields t/d≤(1+3.75/.998)^(1/5)<1.367. Since P_b(d)=C d⁶g(d), b(d)<.394. The logarithm of momentum is only needed after this step.

At fixed n the physical spectator q²R/a⁴+m/a³ is independent of y,w. Put J=1+Ω/2 for physical Ω and use the ideal E at ψ. Direct differentiation gives

    d ln ρ = −6hG dy + (1−G) dw,      d ln H = (Ω/2) d ln ρ,
    dA = −(E+3g) dy + dw − J d ln ρ,
    dB = (3g−E−12h) dy − dw − J d ln ρ.

These reproduce all four partials of 580. The two origin values shift by the same δ because both rates contain H_b/H there and (ln P_b)′=6g(n). No q derivative enters. The first bound is −ln(.9)<.106. Later (1+1000a)δ≤(.997⁻²−1)/2<.003014. In applying the face bounds, subtract the origin value using the radial segment, with Ω evaluated along that segment. The positive faces pay at most exp(δ)δ times their rate prefactor when the homogeneous exponent is inward. Negative faces benefit. At a tie take the maximum of the active upper derivatives, including both signs at zero.

* Through 10⁻⁴ the large box gives t≤1.569×10⁻⁴, so h<10⁻⁶ and 1.48<E≤2. The margins 1.97b and .97b dominate .106 at the outer boundary. Above 10⁻⁶ the inward coefficients exceed 1.306 and 1.886 and the forcing numerator is below .00727. The resulting upper bounds at 10⁻⁴ and .1 are .008459 and .00010004, respectively, using the stronger 1.8 contraction only inside the small box.
* On [.1,.5] the enlarged field range gives m/t³≥.797ρ⋆ and E≥1.5×.797/1.797>.665. With h<.007, A_y≤−3−.66+12×.007 and 1−15h≤B_y≤2.34. Both signed rates contract faster than .45c before forcing. The integral at .5 is below .00008105.
* On [.5,1] the log odds difference is bounded by (.006+.006+12×.29×.001)<.016, hence |G−g|<.004. Even using .01 gives A_y+3≤2.3142 and B_y≥1−15×.29+6×.29×.70=−2.132, with B_y≤3. The growing face costs at most 2.32 exp(.00232)c before forcing. The additive cost on either face is at most 2 exp(.00232+.00302/500)×.00302/500<.0000125. Integrating from .000082 gives c(1)<.00048715, and the increasing comparison bound stays below .00049 throughout. The density partials then give ½(6×.29+3×.30)×.00049=.0006468. This closes the bootstrap for fixed r>0.

## Thermal normalization and prior art

I replayed [the entropy calculation](../../experiments/clock_thermal_rate.py) offline with one numerical thread, NumPy 2.5.5 and SciPy 1.18.1. The 96 and 192 node rows differ fractionally by at most 7.94×10⁻¹². Independently integrating the electron energy and pressure on [0,∞) by adaptive quadrature and solving for aT/T₀ gives a_D=5.59169397813×10⁻¹¹, q(a₀)=.90859960739 and q(10⁻⁶)=.99725565532, the latter matching the cold limit to displayed precision. The nonnegative electron trace and continuity at the split give the intervening bounds as in [623](../../research/623-clock-thermal-onset.md). These numerical checks are not rigorous quadrature error certificates.

Keep Hᵣ=√(R/(3M²))=1.38×10⁻³⁵ eV explicit for the absolute [622 bath](../../research/622-clock-thermal-rate.md). The ratio inequalities alone cannot supply that normalization. Rescaling R at fixed physical temperatures and Newton constant rescales q inversely with √R. The comparison theorem applies whenever its envelopes hold.

[Gorini et al.](https://arxiv.org/abs/astro-ph/0504576v2) study stability of fluid trajectories in field models, including a two-fluid limitation. [Bagla, Jassal and Padmanabhan](https://arxiv.org/abs/astro-ph/0212198v2) treat homogeneous tachyons alongside matter and radiation for inverse-square and exponential potentials. I found no matching finite-interval bound with this fixed reconstruction and varying bath in those works. [Froustey and Pitrou](https://arxiv.org/abs/1912.09378v2) explain why instantaneous decoupling remains a physical approximation. The useful contribution here is the explicit tolerance under a particular mismatch.

## Three judgments

**Empirical viability.** The local preparation passes the internal homogeneous comparison with compact rolling for the same physical bath from a₀ to today. Absolute observational adequacy, perturbation transport, quantum control and parity with flat ΛCDM remain open. No survey data entered.

**Predictive superiority.** There is no withheld observation. GR with the identical square-root scalar, potential and data yields the identical bound. The tolerance gives no predictive advantage over ΛCDM.

**Explanatory superiority.** Unsupported for this proposal. Both histories use flat GR, matter, the chosen thermal history and calibrated dark scales. The local scalar keeps the ideal spectator coefficients inside its reconstructed action and requires a displacement and resting state in place of the compact constraint. Avoiding a fresh reconstruction at this precision is useful robustness. It derives neither the original potential nor the preparation, and leaves the compact causal objection intact.
