# 617 · Early energy control removes both derivative and tilt priors

**LV2/P1–P3.** [Registration 9c490fe](../predictions/clock-boost-energy.md). Use [615](615-clock-boost-inhomogeneous.md) without the tilt ceiling and without [616](616-clock-boost-hessian.md)'s spatial regularity bound. Let λ=k/(a₀H_I) with λ≥1, including the registered λ≥100. This specifies the initial physical wave number in the reference geometry. On the first doubling impose

    E_Y = V(1+|DY|²)/F ≤ E_max = 3 M²(2H_I)²

pointwise in the stated normal frame. This is an additional assumption. A bound on volume-averaged energy alone would not justify it. For the stress tensor see [606](606-clock-boost-constraints.md). For the associated Einstein normal constraint compare [Gourgoulhon](https://arxiv.org/abs/gr-qc/0703035). With nonnegative energy from other sectors, spatial scalar curvature ≤0 and |tr K|≤6H_I, the constraint implies this bound since tr(K²)≥(tr K)²/3. These extra geometric conditions are sufficient, not required.

## A mixed estimate from two moments

Use the same launch event, P, π, Y_max, ε and normalized p as in 615. Write ∫∫ for integration over the first doubling and unit coordinate torus with measure N da dx. On F≥1/2 use π≤2a³jρ⋆v as in 616. On the complementary region, 615's multiplier gives

    ∫∫ π/v ≤ (4/3) Y_max P(A).

Also πv=a³j V v²/F ≤ a³j E_Y since F²>0. Thus on this region

    ∫∫ πv² ≤ 1.1 (2a₀)³ E_max Y_max,

using the pointwise normal-line integral ∫Nv da≤Y_max. Hölder on (π/v)^(2/3)(πv²)^(1/3) bounds the integrated fast momentum. This step allows large speeds to be concentrated on arbitrarily small sets.

As in 615 the integral of π over both regions dominates P(a₀) ln(2)/(2H_I). Define x=2k/(A H_I). After normalization and addition of the same force integral,

    p(A) ≤ 2.30012 + c/λ³ + h p(A)^(2/3)/λ,
    c = 2.2 x³ ε/S_A,
    h³ = (4ε/3)² × 1.1 x³ (E_max/ρ⋆) ε/S_A.

The [replay](../experiments/clock_boost_energy.py) with python3 -m experiments.clock_boost_energy gives c<2.75×10⁻⁹ and h<.23704. Even at λ=1 the right side at p=3 is below 2.794. Dividing by p gives a decreasing right side, so p(A)<3. With 603's spatial test T/σ≤.619812, the failure allowance for the launch envelope plus the probability of this lower tail is below .00046. Hence the clock-history success ceiling passes the .01 test also at λ=1. This is a sufficient scale ratio, not an optimized minimum.

**Judgments.** Conditional proved-math supporting corollary with computed inputs. The construction excludes high-probability timelike preparation on this interval given the normal-energy ceiling. It requires neither a small spectator fraction nor a bound on the second derivatives of Y. The energy ceiling already implies F≥V/E_max. No independent floor is assumed. It still presupposes fixed potential and geometry limits, a final field distribution and no direct matter source. It does not demonstrate that an actual reheating model realizes these assumptions. The scalar can evolve without being a clock. No empirical rejection, predictive gain or explanatory advantage over vacuum follows, and a matched GR scalar obeys the same restriction.
