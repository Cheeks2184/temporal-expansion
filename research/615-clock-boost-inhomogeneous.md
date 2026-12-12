# 615 · A field multiplier controls arbitrary early clock momentum at bounded tilt

**LV2/P1–P3.** [Registration d7f5e59](../predictions/clock-boost-inhomogeneous.md). Allow the full spatial field, velocity and geometry with the [602 conventions](602-clock-offset-past.md). Require an increasing timelike field on the positive chart from a₀ to b. Write A=.3b. Until A take N=1/(aH), .99 Hᵣ/A²≤H≤2H_I and .9≤j≤1.1. Here H defines a lapse bound and need not equal the local expansion. Use a₀≤k A²/(.99 Hᵣ) for k=2π×8/L as a stipulated start condition, not a definition of horizon crossing in a general spacetime. On [A,b] take precisely the geometric bounds of [603](603-clock-offset-finite-past.md). Use the same fixed potential without matter exchange. For the scalar flow interpretation compare [Babichev et al.](https://arxiv.org/abs/0708.0561).

## A weighted charge identity

Set F=√(1−v²+|DY|²) with the physical spatial norm. Let π=a³j Vv/F, P=∫π dx and R=∫Yπ dx with unit coordinate volume. Multiply the scalar equation by Y and integrate its spatial divergence by parts, retaining the derivative of Y. This gives

    R_a = ∫ N a³j [ V(v²−|DY|²)/F + Y(−V_Y) F ] dx.

Both terms are nonnegative. Use the [605 launch event](605-clock-offset-boost.md) for the field only, costing less than .000284. The label bound at b depends only on the field. Thus t≤1.035d and 0<Y≤Y_max=√r(1.035d)⁵/(5Hᵣ) everywhere by monotonicity. Hence R≤Y_max P.

On the first doubling alone require v²−|DY|²≥δ v². Take δ=.19 for the registered .9 tilt ceiling. For v≥1/2 the first integrand bounds Nπδ/2 from below. Consequently the integrated fast contribution ∫∫_{fast}Nπ dx da is at most 2Y_max P(A)/δ. For v<1/2 one has 1/F≤2/√3, and ∫Nv da≤Y_max along every coordinate line. Thus the corresponding slow contribution is at most (2/√3)×1.1(2a₀)³ρ⋆Y_max. These estimates permit the fast region to change location. Neither uses a uniform positive lower bound for F.

Since P increases and N≥1/(2H_I a), their sum dominates P(a₀) ln(2)/(2H_I). Set ε=2H_I Y_max/ln(2), S_A=√r d A² and p=P/(A³ρ⋆S_A). The resulting estimate is

    p(a₀) ≤ (2/√3)×1.1(2a₀/A)³ ε/S_A + (2ε/δ) p(A).

As in [614](614-clock-boost-origin.md), integrate P_a with F≤1. The early lapse and volume bounds give p(A)−p(a₀)≤2×1.1×1.035×1.000052/.99. The [replay](../experiments/clock_boost_inhomogeneous.py) gives 2a₀/A<9.49×10⁻⁷, ε<10⁻¹⁷ and p(A)<2.31. The computed bound is below 2.30017 even at δ=10⁻¹², a retrospective stress test.

## Consequence for the finite field

In 603's final interval replace the input 2 by 2.31. The larger global envelope 10.4 still holds. Therefore T/σ≤(2.31/2)×.412190+.001527. With variance ≤5.518×10⁻⁶ and mean √(2/π), Cantelli plus the launch event cost gives success probability below .00034. Run python3 -m experiments.clock_boost_inhomogeneous. The bound applies even if geometry and incoming velocity depend on the realization. It controls the stated histories with a common force law, without imposing a distribution on velocities.

**Judgments.** Conditional proved-math supporting corollary with computed inputs. Spatial currents cannot pay the momentum cost under these assumptions. Arbitrarily close to null flow relative to the normals, δ can vanish in the family and the estimate ceases to close. This does not prove that such flow works. The initial slicing, early history, distribution and clock requirement are substantive. A local scalar may remain regular outside the clock sector. An identically prepared GR scalar shares this restriction. No empirical exclusion, predictive gain or explanatory saving follows.
