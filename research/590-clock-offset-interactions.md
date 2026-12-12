# 590 · A finite canonical fluctuation window for displaced local fields

**LV2/P1.** [Protocol af58442](../predictions/clock-offset-interactions.md). Take the local homogeneous [offset family](589-clock-local-offset.md), with constant dust and radiation coefficients and illustrative [165 inputs](165-restricted-early-interactions.md) ρ⋆=2.72×10⁻¹¹ eV⁴, r=.178, Hᵣ=1.38×10⁻³⁵ eV. This tests potential vertices complementary to the [derivative partial wave](https://arxiv.org/abs/1502.07304). It assumes no additional operators. All energies are local in units ℏ=c=1.

## Invert in the fifth power

Choose dq=√V dY and q(0)=0 at field label zero. Then L=−V(q)√(1+(∂q)²/V(q)), so q has canonical leading kinetic term at zero gradient. With t the field label, write

    W(t)²=1+(m/R)t+(ρ⋆/R)t⁴√g(t),    B=√(ρ⋆r)/Hᵣ,
    dq/dt=B t⁴ g(t)/W(t),            V=ρ⋆g(t).

Throughout a≤10⁻⁶ we have d≤t≤1.44×10⁻⁶ and a/t≤exp(.36). About any such t use u=(z/t)⁵−1 for complex field label z, with z=t(1+u)^(1/5) on |u|<1. Then |z|<1.66×10⁻⁶, |W²−1|<.0084, |g−1|<10⁻³⁴. The binomial series bounds |g/W−1|<.005. Since dq/du=B t⁵ g(z)/(5W(z)), the normalized increment 5[q(z)−q(t)]/(Bt⁵) differs from u by at most .005|u|. On |u|=.999, Rouché's theorem against u gives one simple inverse throughout the q-disk of radius

    L_t=.198 B t⁵.

In that disk |V−ρ⋆|≤3ρ⋆r t⁶ since |z/t|⁶≤2^(6/5). Conversely the real cusp at q=0 bounds the Taylor radius above by q(t)≤Bt⁵/5. Indeed q∼Bt⁵/5 at zero and V−ρ⋆ has a nonzero fractional power 6/5. Thus the lower estimate loses at most one percent of the latter upper bound.

## Local diagnostics

Set E=30H and 10⁻¹⁰≤a≤10⁻⁶. Then 1≤Ha²/Hᵣ≤1.003. By Cauchy's coefficient estimate,

    Σ_{j≥3} |V^(j)| E^(j−4)/j! ≤ 3ρ⋆r t⁶/[L_t³ E (1−E/L_t)].

For the prefactor use a²/t⁹≤exp(.72)/d⁷. For the quadratic term differentiate V_q=−6√(ρ⋆r) Hᵣ t g W. Hence V_qq=−6Hᵣ² t⁻⁴ W²(1−6h+tW′/W). The definition of W gives 0≤tW′/W<.004, so |V_qq|≤6.2Hᵣ²/t⁴. This potential curvature is negative. Its smallness compared with E² does not imply long-wavelength stability. Also v²=1−V²/ρ²≤1−g(t)²<10⁻³⁴, so the homogeneous kinetic normalization differs negligibly from its zero-gradient limit.

[Replay](../experiments/clock_offset_interactions.py) with python3 -m experiments.clock_offset_interactions. Uniformly L_t/E>76, the summed tail is below 2.33×10⁻⁷, |V_qq|/E²<.0291 and E⁴/V<1.1×10⁻⁴³. The radius guarantee alone extends to a≥3.624×10⁻¹¹ within the early epoch using Ha²/Hᵣ≤1.001 below d. It cannot extend indefinitely. At a=10⁻¹¹ and d=10⁻⁸, 589 gives t⁵≤d⁵[1+3.02(a/d)⁴], so the upper radius divided by E is below one. The exact matched trajectory t=a already misses the radius criterion at a=10⁻¹⁰. These are limitations of a Taylor description on a specified excursion.

**Judgments.** Conditional proved-math supporting corollary with computed bounds. The initial displacement buys a finite classical window under the supplied history. E is a diagnostic, not a measured fluctuation, a plasma temperature or a unitarity cutoff. The bounds do not quantify loops, coupled metric amplitudes, an initial fluctuation distribution or transfer through changing thermal species. The compact winding theory does not inherit this preparation. No predictive or explanatory gain over vacuum energy follows.
