# 682 · Exterior expansion with an unresolved contracting or mixed core

**LV2/P3.** [Protocol 084d2a7](../predictions/clock-exterior-expansion.md). Use the original regular compact model with the [spatially nonlocal constraint](https://doi.org/10.1103/PhysRevD.113.044061), Einstein gravity and minimally coupled dust. Assume a smooth slab, not an evolution beyond a singularity. Use [681](681-clock-interior-budget.md)'s notation. Launch with uniform N₀, ρ₀, s₀ and g₀=−p₀/ρ₀ in [.8,.9]. V₀ is total proper launch volume. Follow the normal flow from an exceptional initial set I₀ of volume δV₀, δ≤.0001. Include all compensators and a buffer. Assume B≤.02 pointwise on those normals. Outside that tube require initially identical flat expanding FLRW data with positive comoving dust, remaining in the local domain of dependence of the homogeneous data for the actual supplied K(φ). The resulting exterior is homogeneous by local uniqueness, but K is still determined globally. A buffer of positive width permits this test for at least a short interval on a regular solution with sufficiently small initial insertion. Increasing the interval can exhaust the buffer or the expansion budget.

**Short duration.** For a nonempty buffered region, continuity of B to the boundary from both sides requires 3 ln a≤.02 because the exterior expands uniformly. Thus a≤exp(.02/3)<1.006689 even without ordinary contact. This upper bound gives no common positive lower lifespan.

## The exterior bounds the common multiplier

Let a≥1 denote the exterior linear expansion relative to launch, measurable from the dust density ratio a⁻³. The exterior volume is (1−δ)V₀a³. Its expansion stays positive by the flat Friedmann equation, so ρ_e≤ρ₀ by conservation. Since W=s₀V₀ and all weights are positive,

    s_e/s₀ ≤ 1/[(1−δ)a³],      λ/λ₀ = (ρ_e/ρ₀)(c_e/c₀) ≤ 1/(1−δ),

where c=bs/N=λ/(bρ) is the dark sound speed and N²=A+b²s². The speed is increasing in s with logarithmic slope at most one. Inside I the same conservation equation gives ρ≥ρ₀ exp(−B) even with repeated contractions. Consequently

    c² ≤ g₀ exp(.04)/(1−δ)² < .938,
    N/N₀ ≤ √[(1−g₀)/(1−g₀ exp(.04)/(1−δ)²)] < 1.27.

The latter expression increases with g₀. The bound keeps the interior from capturing a large winding by approaching c=1. It allows c to approach zero. No derivative of λ has been bounded.

## Closing both integrals

On I, L≤exp(.02), ρL≤ρ₀ exp(.02) by negative pressure work, and s/s₀=(N/N₀)(c/c₀). Thus

    Q_I/Q ≤ 1.27 exp(.02) δ < 1.4δ,
    W_I/W ≤ 1.27 exp(.04) δ/(1−δ) < 1.4δ

for δ>0, with zero contributions when δ=0. These are instantaneous integrals, with no separate conservation assumed. Let a subscript b denote the homogeneous restricted solution with the same initial dark and exterior dust densities, evaluated at the same a. Then

    s_e/s_b = (1−W_I/W)/(1−δ),
    N_e ρ_e/(N_b ρ_b) = (1−Q_I/Q)/(1−δ).

Each ratio lies between (1−1.4δ)/(1−δ) and 1/(1−δ), so its absolute logarithm is below .000101. Both N and c inherit that log bound from s. The density log error is below .000202, the pressure magnitude log error below .000404, and the multiplier log error below .000303. With identical dust at equal a, the Friedmann equation gives

    |ln(H_e/H_b)| < .000101.

This clears .001 uniformly during the specified interval. Integrating da/(aH) gives the same logarithmic bound on the ratio of elapsed exterior proper durations from launch to any common a>1. This comparison uses no repeated input of later exterior momenta. It controls no time derivatives of the pressure.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-exterior-expansion.md). Despite the exact ambiguity in [678](678-clock-trapped-memory.md), the homogeneous restricted reference approximates these exterior readings with a stated error under geometric assumptions. This is a comparison within κ=2, not a likelihood test against ΛCDM. It proves no occurrence rate, long duration, predictive superiority or explanatory saving. In particular trapping does not imply B≤.02, and neither winding nor charge has been extended past singularities.
