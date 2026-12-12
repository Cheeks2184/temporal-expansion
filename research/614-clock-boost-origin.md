# 614 · The doubled speed cannot be inherited from an early free homogeneous scalar

**LV2/P1.** [Registration 6fa8912](../predictions/clock-boost-origin.md). Could a large freely chosen incoming momentum pay the cost of [605](605-clock-offset-boost.md)? For the motivation for subhorizon preparation see [Baumann, inflation lectures](https://arxiv.org/abs/0907.5424). Use only a necessary scale condition for such a scenario, without assuming any vacuum, horizon-crossing spectrum or specific decay mechanism. Retain the positive field chart of [589](589-clock-local-offset.md) with zero at its lower endpoint.

## Incoming momentum cannot be hidden in a short field interval

Use a homogeneous field on any of the specified expanding backgrounds. Write H₀=Hᵣ/b² here for the launch radiation rate, not today's Hubble constant. Require f H₀≤H≤2H_I with f=1 or .9. At the earlier slice a₀ the k=2π×8/L mode satisfies k/a₀≥H(a₀). Thus x₀=a₀/b≤k/(bfH₀). Let v be signed proper speed, S=√r d b² and P=a³Vv/√(1−v²). The [602 equation](602-clock-offset-past.md) implies P is increasing on the positive chart.

If v(b)≤0 the target already fails. If P changes sign, the entire positive final momentum is accumulated since its zero. On that segment t≤t_i≤1.000001d since the field is increasing. Otherwise take P(a₀)>0. On [a₀,2a₀] the proper duration is at least ln(2)/(2H_I). Also Y(b)≤Y_max=√r(1.000001d)⁵/(5Hᵣ) by integrating Y_t from zero. Since Y(a₀)>0 there must be a point on this first doubling where v≤ε=2H_I Y_max/ln(2). At that point P is already at least P(a₀), so

    P(a₀)/(b³ρ⋆ S) ≤ (2x₀)³ ε/(S√(1−ε²)).

This handles even initial speeds arbitrarily close to unity. It uses the available distance in field space, not a linear small-speed expansion. The earlier negative-speed segment, if present, needs no bound on its field other than remaining in the stated chart.

## Maximum impulse

On the final positive segment −V_Y=6ρ⋆√r Hᵣ t g^(3/2) W(t) with W≤1.000052. Hence integrating a²(−V_Y)√(1−v²)/H up to b adds at most 2×1.000001×1.000052/f in the same momentum units. Divide by .99999 to bound v(b)/S because V(b)>.99999ρ⋆.

The [replay](../experiments/clock_boost_origin.py), python3 -m experiments.clock_boost_origin, uses the [595](595-clock-offset-reheating.md) 6 MeV rate, the [590](590-clock-offset-interactions.md) illustrative constants and the [596](596-clock-offset-timelike.md) box. Even at f=.9, x₀<1.75×10⁻⁶, ε<10⁻¹⁷ and the incoming term is below .000005. The speed ceilings rounded upward are **2.00013 S** and **2.22237 S** respectively, both below 2.39998 S.

**Judgments.** Conditional mathematical draft pending review. This rejects source-free preparation of the specified doubled homogeneous speed across this domain. It leaves smaller increases, later initialization, other expansion histories, inhomogeneous stress and new coupling mechanisms open. The finite-start constructions remain intact. It neither rules out a timelike scalar at smaller speed nor establishes an empirical failure of either cosmology. A GR scalar at identical inputs has the same obstruction. There is no explanatory or predictive gain over flat ΛCDM.
