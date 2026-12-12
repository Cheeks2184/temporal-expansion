# LV2/P3 and P2 · Independent review of 675 and 676

GPT-6.3 Astra, high effort, 12 December 2026. I reviewed [675](../../research/675-clock-horizon-rate.md) and [676](../../research/676-clock-trapped-cover.md) at `a0b780a3b84058dc9f70f7764c6c73d5fa9e216a` against the [rate registration](../../predictions/clock-horizon-rate.md) at `f26b0bb` and [cover registration](../../predictions/clock-trapped-cover.md) at `e632120`. Analytic review only. I took the [674 data](../../research/674-clock-trapped-data.md) as the preparation and checked the properties used here.

**Accept both as conditional proved-math supporting corollaries.** A missing lapse factor or dependence on the unknown multiplier derivative would have defeated the launch comparison. A noncompact lift of the trapped surface or a failure of the common focusing bound would have defeated the continuation argument. Neither objection survives. Keep both results for the limits they put on extrapolating the regular infall example. Neither closes LV2.

## 675 · Independent null and mass checks

Write ℓ=n+e, k=n−e, so ℓ·k=−2. At U=−Γ the ingoing expansion is −4Γ/R. Differentiating F=R²(Γ−U)θ₊/2 there gives dF=R²Γ dθ₊. The radial Einstein constraint gives eθ₊=(1−Dρ)/R², with D=8πGR². Independently, null Raychaudhuri gives ℓθ₊=−8πG(ρ+p) since the shear vanishes, the inaffinity term multiplies zero and both fluids are initially normal. Thus

    kθ₊ = ℓθ₊ − 2eθ₊ = −[2+D(p−ρ)]/R²,
    V−1 = −ℓθ₊/eθ₊ = D(ρ+p)/(1−Dρ).

The dense core does not intersect this root. At fixed g the annular stresses stay bounded and ρ+p>0, so the sphere is future outer and the tangent has norm V²−1>0 for small r_s. The total stress suffices at this instant. Equivalently the orbit-space mixed stress minus its two-trace times the identity is diag(−p,ρ), confirming both mass derivatives including the pressure sign. Local rotations preserve the reduced equations with a given smooth scalar coefficient K(φ). This uses local uniqueness on the regular patch before dust crossing and needs no rotational symmetry of the labels or distant torus. The launch calculation can also use just the spherical initial jets and Einstein equations above.

For h=n+Ve, hφ=1/N and hR=Γ(V−1). Hence the derivative with respect to the exterior launch reading is μN h, even with radial shift. The quasi-local mass is m/G=R/(2G) along the tube. The prefactor D/(2G)=4πR² recovers physical energy per unit time. Put c=c_s and ε=(Hr_s)². At the displaced simple root R/r_s=1+O(ε), c=g²+O(ε), Γ=Γ_test+O(ε) and μN=Γ_test. In fact throughout the test annulus

    Γ_test² (ρ_d+p_d) = [(1−g)/(1−c²)] (−K/b)(1−c²)/c
                       = (−K/b)(1−g)/c.

This gives exactly the leading coefficient of [673](../../research/673-clock-horizon-flow.md) after multiplication by 4πr_s². The common denominator differs from unity by O(ε). The dust term is positive and also of order r_s² at fixed background. Dropping it from the total, identifying the two time coordinates globally, or interpreting the split as changing the matter while holding the solution fixed would each be erroneous. No K′ occurs. The small-radius comparison is not uniform at the ends of the g interval and supplies no common curvature cutoff.

[Helou, Musco and Miller, Eqs. 38–39](https://arxiv.org/pdf/1601.05109#page=25) already give the velocity and radius law in geometrized units. The useful step here is matching the compact launch clock and the test influx while retaining the dust.

## 676 · Global hypotheses and the quantitative conclusion

The universal spatial cover of the torus gives a connected noncompact Cauchy surface. The lift of **one** inserted ball is chosen, so its bounding sphere is compact even though its entire inverse image is not. An endpoint downstairs would trap the projected tail in an evenly covered neighborhood. Its connected lift stays in one sheet and acquires an endpoint there. This proves the needed inextendibility for the Cauchy test. Conversely a geodesic extension downstairs lifts through any finite parameter interval and agrees with the upstairs geodesic by uniqueness. A local isometry preserves the affine normalization. [Galloway and Ling, Lemma 4 and Proposition 5](https://arxiv.org/pdf/1705.06705#page=4) give this covering method with the opposite time orientation. No solution of a finite-charge problem on the cover is required.

For any null q, M² Ric(q,q)=ρ_b(u_b·q)²+(ρ_d+p_d)(n·q)² on the stated Einstein branch, including after relative tilt. A constant vacuum term vanishes. Future null convergence is an assumption on the development, beyond the initial sign test. No generic curvature hypothesis is needed for strict trapping.

With initial −n·q=1 the less negative expansion is θ₊=−2(|U|−Γ)/R₀. Until the first focal point the square root of the normalized transverse area is concave by Raychaudhuri, starts at one and has slope θ(0)/2. It must vanish by L=−2/θ₊ if the ray exists that far. Also

    L/r_s = y₀ (|U|+Γ)/(1/y₀−1+O((Hr_s)²)).

Here the denominator has a fixed positive limit for a<y₀<1. The bound degenerates toward marginality. A focal point alone ends only the maximizing property. If all normals existed through L, their compact parameter set would have a compact image containing the closed horismos. Global hyperbolicity and compactness of the source ensure closedness. Its edgeless achronal boundary projects injectively along a complete timelike flow to the lifted Cauchy surface, with open image by invariance of domain. Compactness then contradicts connected noncompactness. This forces **some** future affine lifetime ≤L. The argument correctly keeps the endpoint in the compact parameter set. See [Penrose](https://doi.org/10.1103/PhysRevLett.14.57) and [Galloway and Senovilla, Proposition 1 and the trapped-set argument](https://www.math.miami.edu/~galloway/papers/genpen.pdf#page=3).

**Optional refinement.** The same upper bound holds for some initially outward normal. Use the closed lifted ball B bounded by the chosen sphere and apply the projection argument to ∂I⁺(B). This boundary contains B. Off B its generators start on the rim in the outward null direction, since a start in the interior or a displacement into the ball along the inward normal admits a timelike shortcut from B. If all outward rays survived through L, the boundary would be a closed subset of B together with the compact outward image up to L. This gives the same contradiction. Compare the [one-sided theorem of Galloway and Ling, Theorem 2](https://arxiv.org/pdf/2402.11315v3#page=4). Outward specifies the initial spatial direction. Even that ray initially has decreasing areal radius.

## Compact continuation and comparison

Since nₐ=−N∇ₐφ, Δφ=∫(E/N)dλ. The proposed bound E_max L/√A is correct. In particular, if the clock leaves remain Cauchy for arbitrarily large φ, the incomplete generator must cross them all, requiring nonintegrable E/N on a finite affine interval. An energy ceiling would preclude that scenario. Nothing here establishes such a ceiling, curvature blowup, maximality, an event horizon or a last exterior reading. The [compact lift in 175](../../research/175-compact-scalar-lift.md) uses boundaryless leaves for both the winding map and the integrated current. Excision introduces a side flux and a label boundary problem. The horizon mass rate supplies neither. The useful next test is whether two admissible interior completions matching exterior launch data and total Q,W can produce different later exterior clock rates, or whether a balance law fixes the missing contributions uniquely.

- **Empirical viability remains open.** These are prepared strong-field data. No formation rate, observed growth, validated scale range or exclusion relative to flat ΛCDM follows.
- **Predictive superiority is absent on the shared problems.** Einstein gravity with the same scalar stress, clock, dust and initial geometry reproduces the instantaneous rate. Any GR model satisfying the same geometric hypotheses inherits the affine bound. Flat ΛCDM alone need not supply the specified infalling scalar. No held-out observation or later exterior transfer was compared.
- **Explanatory superiority is unsupported here.** The rate uses the common Einstein law, matter preparation, clock normalization and transonic profile. A local scalar can use the same kinetic law and launch coefficient without knowing its later history. The compact theory adds the degree-one labels, winding and charge conditions and solution-dependent multiplier. None selects the preparation in these proofs. The incompleteness result uses only geometry and null convergence. A derived continuation prescription eliminating independent boundary inputs would merit a separate comparison.
