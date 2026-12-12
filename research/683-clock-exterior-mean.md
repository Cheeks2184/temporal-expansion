# 683 · Expansion control without a pointwise interior speed margin

**LV2/P3.** [Registration 46524d0](../predictions/clock-exterior-mean.md). Keep the smooth protected exterior and uniform launch of [682](682-clock-exterior-expansion.md), but let 0<g₀<1 be arbitrary. Replace the pointwise interior expansion restriction by

    ε = ∫_I₀ exp(B) dV₀ / V₀ ≤ .001,    δ=V_I₀/V₀≤.0001.

Here B is accumulated positive logarithmic volume expansion on a clock normal, as in [681](681-clock-interior-budget.md). The condition must hold on the interval being estimated. No interior pointwise distance from c=1 is specified. The stronger exact obstruction in 678 requires an additional freely variable massive gas and is not proved for dust alone. Use the [compact charge reduction](175-compact-scalar-lift.md) and the [restricted homogeneous law](131-induced-volume.md).

## The global charge is a projection

For each sound speed c define the Euclidean unit vector v=(√(1−c²),c). Put v_b and v_e for the homogeneous reference and exterior, respectively, at the same exterior expansion a. Let r=ρ_e/ρ_b denote their dark density ratio and D=J_I/Q the missing kinetic fraction. Since N_b ρ_b V₀a³=Q, s_b V₀a³=W and λ=bρ_e c_e,

    1−D = (J_ext + λ W)/Q
        = r [(1−δ) v_b,1 v_e,1 + v_b,2 v_e,2] ≤ r.

This uses total winding, without estimating the interior winding. The energy estimate gives D≤√(1−g₀) ε≤ε. Thus r≥1−ε even when the interior lapse is very large. Neither a small pressure difference nor matching interior mass has been assumed.

For the other direction positivity gives s_e≤s_b/(1−δ). Let g_b=c_b² and g_+=g_b/[g_b+(1−g_b)(1−δ)²]. Then c_e²≤g_+. Energy conservation with x=ln a gives

    d ln r/dx = 3(c_e²−g_b) ≤ 3(g_+−g_b).
    d ln(g_+/g_b)/dx = 6(g_+−g_b),

since both reference functions obey dg/dx=−6g(1−g). Starting with r=1 and g_+≥g_b gives r≤1/(1−δ). The bound is independent of duration, conditional on the exterior domain and budget lasting that long.

Consequently |ln(H_e/H_b)|≤max{−ln(1−ε),−ln(1−δ)}/2 < .000501, including the shared dust. The same bound holds for elapsed proper duration ratios between common expansion endpoints. It is uniform in initial g₀ on the open interval. This is an estimate for existing solutions, not a uniform local existence theorem.

## Pressure loses precision

The projection gives v_b·v_e≥(1−ε)(1−δ). In two dimensions the difference of squared second components is bounded by the sine of the angle between these unit vectors, by the difference of two squared sines. Thus

    |g_e−g_b| ≤ √(1−(1−ε)²(1−δ)²) < .047,
    |p_e−p_b|/ρ_b ≤ |r−1| + |g_e−g_b| < .048.

This argument does not deliver the stronger pressure accuracy of 682, nor does it prove saturation. In particular the integrated identity for ln r could hide brief pressure changes. Relative errors in very small pressures require separate analysis.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-exterior-mean.md). The exterior expansion estimate on regular solutions survives concentration under a spatially integrated budget. It does not yet cover an evolved structure population, an arbitrary exterior or data after a singularity. The homogeneous comparator is the restricted model itself. No direct empirical verdict against flat ΛCDM or predictive or explanatory advantage follows.
