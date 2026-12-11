# 469 · Interference between primordial and gravitational mode coupling

**LV2/P2.** Can the random-field omission failure of [468](468-local-primordial-pair.md) affect density power through a term linear in the local amplitude? [Registration at 9bc1e07](../predictions/primordial-mixed-power.md). This uses a retrospective calibration envelope and no survey measurements.

Use the same Newtonian-slicing baryon plus CDM density at z=0.25. Define curvature Z with positive overdensity transfer M=−T_native on these modes. Write Z=g+(3/5)f(g²−〈g²〉) for Gaussian g. Reversing the curvature convention reverses f. Both endpoints ±10.896 are tested without attributing the signed central value of a published estimator to either convention. At order f a Gaussian contraction on each leg gives the [local bispectrum](https://arxiv.org/abs/0808.4085) (6/5)f times the cyclic sum of two primordial powers. Use a pressureless Newtonian growing-mode kernel as a diagnostic on these transfers. This mixes a subhorizon approximation with relativistic linear data and cannot establish gauge-independent second-order accuracy.

For output k=0.02/Mpc and p,q in the respective long and short bands of 468 set μ=(k²−p²−q²)/(2pq). With P the Gaussian curvature power and dI=pq dp dq/(4π²k), the contribution to the fractional linear power is

    F₂ = 5/7 + μ(p/q+q/p)/2 + 2μ²/7
    Δ = 4 (6f/5) ∫ dI F₂ M(p)M(q) [P(p)P(q)+P(k)P(p)+P(k)P(q)] / [M(k)P(k)].

The rectangle is complete by the [triangle check](../reviews/2026-12-11-transfer/primordial-pair.md). One factor two counts the two internal orderings, another the cross in the power. For the first product alone one can instead contract the filtered fields with coefficients (6f/5)M(k) and 2F₂M(p)M(q), once each, and double the result. The other two terms place the primordial quadratic mode inside gravitational evolution. Dropping them would leave an incomplete order-f comparison even on this rectangle.

**Failed control and remedy.** CLASS requires ordered mode batches here. An unsorted batch failed the wave-number check and was discarded. Sort before splitting and invert the permutation after checking every reported coordinate. The signed integral then stabilized but the original absolute-value rule failed. [Independent analysis](../reviews/2026-12-11-transfer/mixed-power.md) found the same failure on synthetic transfers M=10⁷(k Mpc)² and derived the zero of F₂. For u=p/k and v=q/k,

    28u²v² F₂ = 2 + 3(u²+v²) − 5(u²−v²)²,
    v₀² = u² + 0.3 + √(49+120u²)/10.

The kernel is positive below v₀ and negative above. The [amended numerical rule](../predictions/primordial-mixed-power.md) integrates each smooth part separately with cubic interpolation of M(q), including the small extrapolation to the band edges from interior Gauss nodes. It also checks a global polynomial on the fine nodes. A [synthetic replay](../experiments/check_primordial_split.py) recovers both review integrals. The synthetic grid changes drop from about 7.6×10⁻⁸ to below 2×10⁻²⁰. Native hierarchy errors require their own test.

**Native results.** In ΛCDM and κ=2 respectively the original unsplit grid changes were 1.1245×10⁻⁷ and 1.1200×10⁻⁷, both failures. After splitting, the largest change across grids, hierarchy and interpolation controls is 1.20×10⁻¹² against 10⁻⁸ allowed. In units of 10⁻⁶ of linear power the three products at positive f contribute (4.26336,1.77670,0.06870) and (4.24878,1.77277,0.06860). Their sums are 6.10876 and 6.09015. Negative f reverses every sign. Even integrating absolute values gives only 15.95061 and 15.89036 in these units, below 500. [Native rows](../data/primordial-mixed-power.csv) · [Code](../experiments/primordial_mixed_power.py)

**Judgments.** Conditional computed supporting corollary. The order-f term clears the amended numerical test on these triangles. This leaves the original field-level misses intact. The reviewer independently verified the signs and synthetic integral, while the native split run is a lead computation. Neither an observed power nor all scales were tested. Predictive superiority is open and explanatory superiority unsupported. Equal-input GR with the same material and supplied spectrum, primordial law, kernel and cuts reproduces the comparison. A bias response or different support needs a separate test.
