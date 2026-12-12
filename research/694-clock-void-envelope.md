# 694 · Uniform velocity transfer at fixed enclosed deficit

**LV2/P2.** Continue [693](693-clock-void-shell.md) under the same [protocol](../predictions/clock-void-shell.md). For either history at any z≥.54 within this mathematical continuation and 0<u≤.8,

    1+.10u ≤ w ≤ 1+.33u,      |ln(w₁/w₂)| ≤ .0124u

at equal u. The two trajectories may reach that u at different redshifts. Thus the 1% relative test passes throughout, while linearity fails for u≥.2. The enclosure does not claim the sign of the smaller numerical difference.

## Background barriers

Write m=Ω_m. Direct substitution at a=1/1.54 gives m>.60 and x=−w_dark>.986, and both increase toward the past or stay fixed. In [543](543-smooth-second-order.md)'s lower growth barrier take γ=.555. The residual lower bound

    1.5m^.445−m^.555−.5+.165(.986)(1−m)

is concave, zero at one and above .006 at .6. The upper barrier √m is unchanged. Hence 1.5≤λ≤1.5(.6)^−.11<1.587. Decimal power comparisons here can be raised to integer powers.

## Comparison in deficit space

Write c=1−2u/3 and compare using

    u(1−u) dw/du = λ/w−(λ−1)−cw.

For w≥1 the right side decreases with λ and strictly decreases with w. Thus the matter-only curve bounds both solutions from above even at the singular initial endpoint. On a positive difference interval that difference decreases and cannot start from zero, including in the limit u→0. For a line w=1+bu, multiply the right side minus the left by w/u to obtain

    2/3−(λ+2)b+(7b/3−2b²)u+5b²u²/3.

This is positive for b=.10. For the matter-only curve compared to b=.33 it increases strictly from a negative value. The curve starts below the line and cannot cross up and then back down. At u=.8 it is below 1.261<1.264. To verify that endpoint in the hyperbolic formula of 693, bracket η between 3.516727 and 3.516728 by substitution. Expanding exp(η) through degree 25 and bounding its positive tail by the next term divided by 1−4/27 suffices, using the reciprocal for exp(−η). This proves both line bounds.

For L=ln w the new right side is λ(exp(−L)−1)+1−c exp(L). Where d=L₁−L₂>0, the mean value theorem gives, with B=1+.33u,

    u(1−u)d_u ≤ −(1.5/B+c)d + .087(.33u)/B.

At d=.0124u the derivative is strictly below .0124 because

    .0124[1.5+(c+1−u)B] ≥ .0124[1.5+(2/3)1.264] > .087(.33).

The bracket decreases on the interval. The same decrease-of-positive-excess argument from zero applies to both signs. Finally exp(.00992)<1.01.

**Judgments.** Conditional draft pending review. This compares two ideal matter velocity laws, without estimating the accuracy of either law for a population of selected voids. The bound uses only the common range of λ. It applies equally to any smooth comparator obeying those barriers and the same growing limit. No measured advantage or independent derivation of the expansion follows.
