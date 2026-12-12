# 694 · Uniform velocity transfer at fixed enclosed deficit

**LV2/P2.** Continue [693](693-clock-void-shell.md) under the same [protocol](../predictions/clock-void-shell.md). For either history at any z≥.54 within this mathematical continuation and 0<u≤.8,

    1+.18u ≤ w ≤ 1+.33u,      |ln(w₁/w₂)| ≤ .0124u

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

This is positive for b=.18. For the matter-only curve compared to b=.33 it increases strictly from a negative value. The curve starts below the line and cannot cross up and then back down. At u=.8 it is below 1.261<1.264. To verify that endpoint in the hyperbolic formula of 693, bracket η between 3.516727 and 3.516728 by substitution. Expanding exp(η) through degree 25 and bounding its positive tail by the next term divided by 1−4/27 suffices, using the reciprocal for exp(−η). This proves both line bounds.

**Correction after [review](../reviews/2026-12-12-transfer/clock-void-shell.md).** The original change to ln w omitted a divisor w. Work with h=w₁−w₂ directly and use A=1+.18u and B=1+.33u. Where h>0, subtract the two right sides to get

    u(1−u)h_u=−[λ₁/(w₁w₂)+c]h+(λ₁−λ₂)(1/w₂−1)
              ≤−[1.5/B²+c]h+.087(.33u)/B.

For H=.0124uA, H_u≥.0124A. The sufficient inequality for a strict supersolution is

    .0124 A[1.5/B+(2−5u/3)B] > .087(.33).

Both terms on the left decrease. A/B decreases directly and the logarithmic derivative of AB(2−5u/3) is at most .18+.33−5/6<0. At .8 the exact positive margin is 5770171/74062500000. A positive h−H decreases wherever positive, impossible from zero. Interchange the histories for the other sign. Dividing by A bounds both the absolute log difference and either fractional difference by .0124u≤.00992. The weak dark-history dependence of the spherical velocity relation has precedent in [Nadkarni-Ghosh](https://academic.oup.com/mnras/article/428/2/1166/1000528).

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-void-wall.md). This compares two ideal matter velocity laws, without estimating the accuracy of either law for a population of selected voids. The bound uses only the common range of λ. It applies equally to any smooth comparator obeying those barriers and the same growing limit. No measured advantage or independent derivation of the expansion follows.
