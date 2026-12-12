# 624 · Thermal expansion recovery without rebuilding the potential

**LV2/P1.** [Protocol 3208ad8](../predictions/clock-thermal-recovery.md). The [trajectory stability problem](https://arxiv.org/abs/astro-ph/0504576) here has a persistent forcing. Keep the ideal m,R in the [action](576-clock-local-tracker.md). Replace R by q(a)²R only in the physical Friedmann equation and the compact rolling comparison. Use m/ρ⋆≥.1, 1000≤m/R≤5000 and 0<r≤.4. The [entropy replay](../experiments/clock_thermal_rate.py) at 96 and 192 nodes gives q=.99725566 at a=10⁻⁶ and in the cold limit. By [623](623-clock-thermal-onset.md) use .9≤q≤1 throughout and .997≤q≤1 from 10⁻⁶. The proof below is conditional on these envelopes and does not need a derivative of q.

## Rest to positive momentum

Start at a₀=3×10⁻¹¹ with t=d=2×10⁻⁸ and P=0. Use [589](589-clock-local-offset.md) with its original H_b and physical H. For t≤2d and a≤d the physical Ha²/Hᵣ lies in [.9,1.001], the ideal H_b(t)t²/Hᵣ in [1,1.001]. Conservation and positivity give .99999ρ⋆≤V≤ρ≤ρ⋆. Consequently

    5.98 C d a⁴ ≤ P_a ≤ 13.36 C d a⁴,    Y_a ≤ 3 L d a³.

Thus .998(t⁵−d⁵)/5≤.75 d a⁴, improving t<1.38d. At d, 1.19<P/(C d⁶)≤2.672 including the missing lower integration endpoint. With y,w from [580](580-clock-local-basin.md), b=max(|y|,|w|/2.5)<.45.

## Forced log estimates

Use 580's partial derivatives unchanged with physical Ω and ideal E. At y=w=0 both A and B now equal

    δ = ½ ln[(R+ma+a⁴D)/(q²R+ma+a⁴D)].

Hence 0≤δ≤.106, improving from 10⁻⁶ to δ≤.00302/(1+1000a) by ln(1+x)≤x. For d≤a≤10⁻⁶ the same early derivative bounds hold even at b=.45 since t<1.57×10⁻⁶. The signed exponents on the two faces are ≤−1.97b+δ and ≤−.97b+δ. Both are strictly inward at .45. From 10⁻⁶ to 10⁻⁴, still inside .45,

    D⁺b ≤ −1.2b + .008/(1+1000a),   derivatives in ln a.

Indeed the unforced lower inward rates divided by b are at least (1−exp(−1.97×.45))/.45 and 2.4×.999999(1−exp(−.97×.45))/.45, each above 1.2. For positive faces the extra cost is at most 2.4 exp(δ)δ. Negative faces improve. Hence b(10⁻⁴)≤.45×.01^1.2+.008/1.2<.009. To .1 use 580's stronger −1.8b with the same additive term, which keeps b below .04. Integrating with 1/(1+1000a)≤1/(1000a) gives b(.1)≤.009×.001^1.8+.008/80<.000101.

## Late comparison

Now take c=max(|y|,|w|/3)≤b at the switch and bootstrap c≤.001. Through a=.5 one has h(ψ)<.007 and E≥.66 since m/t³≥.797ρ⋆. Therefore A_y≤−3.576 and |B_y|≤2.34. With |A_w|≤1 and B_w≤−1 both faces give

    D⁺c ≤ −.45c + .0062/(1000a).

Here the exponent margins are .576c and .66c, and 2g(n)>1.98. Thus c(.5)≤.000101×.2^.45+.0062(.2^.45−.2)/(100×.55)<.000082.

Through today h(ψ)<.29 and E≥1.5h(ψ) by the ideal mixture. Also |G−g(ψ)|<.01 since log[(1−G)/G]−log[h(ψ)/g(ψ)]=2w−6y+2 ln[g(n)/g(ψ)], of magnitude below .016, and logistic slope is bounded by 1/4. Thus A_y+3≤1.5h+9h(1.01−h)<2.32 and −3≤1−15h+6hG≤B_y≤3. The w face has no outward homogeneous term. Exponentiation gives D⁺c≤2.5c+.0000125. Hence c(1)≤.000082×2^2.5+.0000125(2^2.5−1)/2.5<.00049, closing the bootstrap.

Through .1, t≤max(2d,a exp(.45)). Conservation from rest and the potential floor put both densities between ρ⋆/(1+.4×10⁻⁶ exp(2.7)) and ρ⋆. Thus the log expansion error is at most .5 ln(1+.4×10⁻⁶ exp(2.7))<.000003. This [review correction](../reviews/2026-12-12-transfer/clock-thermal-recovery.md) avoids applying the .04 estimate of 580 before the state enters that box. Later |ln(ρ/D)|≤(6×.29+3×.30)c by the two density partials. Since the **physical** spectators agree, |ln(H/H_rolling)|≤|ln(ρ/D)|/2<.00065 throughout.

**Judgments.** Conditional proved-math supporting corollary with a computed bath example. This compares homogeneous expansions with one fixed spectator mismatch in the potential. The reference bath is an idealization with supplied entropy and decoupling, and the initial displacement and resting state remain inputs. No propagation of the random inhomogeneous solution to today, data validation, origin of the potential or preference over ΛCDM follows.
