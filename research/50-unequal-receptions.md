# Which pairs of reception dates discriminate opposite acceleration histories?

The [two-path test](49-two-cone-paths.md) used a common tensor reception epoch. Now fix distinct emission scale factors e₁<e₂ and allow arbitrary later tensor receptions oᵢ>eᵢ. Test whether the predicted fractional mismatch has a positive floor after profiling *all* accelerating material histories. Use the stiff Einstein background first; then retain only a lower deceleration bound. Coincident photon and tensor emission and reception are the exact-match control. Nonzero source lags require the separate endpoint integrals already derived.

## Classification at fixed tensor history

In x=ln a write Iᵢ=[ln eᵢ,ln oᵢ], Lᵢ=|Iᵢ| and Jᵢ=∫ over Iᵢ of h(x) dx for a positive strictly decreasing h. In the stiff background h=a²b and Uᵢ=(oᵢ²−eᵢ²)/2 is the dimensionless tensor path. For any fixed positive tensor paths the whole attainable interval of material path ratios is

    J₁/J₂ ∈ (m,∞),       m=ln(min(o₁,o₂)/e₁)/L₂.

For a cutoff t let Cᵢ(t) denote the length of Iᵢ to the left of t. Pointwise C₁≥m C₂: while only I₁ has begun the inequality is immediate; when both accumulate, their prefix-length ratio decreases up to the earlier endpoint, and if only I₂ still accumulates it decreases until I₂ ends. If I₁ continues beyond I₂ its excess only increases the ratio. This includes disjoint intervals when I₁ ends before the second emission. Integrating the prefix lengths against −h′ and adding the contribution from the positive final value of h gives the lower bound, strictly since h decreases in the initial I₁-only segment. For o₁≤o₂ approach a constant; for o₁>o₂ approach a positive smooth approximation to a downward step at ln o₂ with vanishing tail. These realize ratios arbitrarily close to m. Taking h=exp(−λx), λ→∞ produces unbounded ratios since e₁<e₂. Positive mixtures preserve strict decrease and attain every intermediate ratio.

Write R=U₁/U₂. At fixed ratio J₁/J₂ choose one common multiplicative normalization to balance the signed fractional errors, giving the sharp infimum

    inf maxᵢ |Jᵢ/Uᵢ−1| = max(0,m−R)/(m+R).

Exact cancellation requires R>m. At equality the infimum is zero but is unattainable under strict acceleration. At fixed e₁=0.8, e₂=0.9 and o₂=1 in the stiff model, exact cancellation requires o₁>1.020980866. This is a relative change in scale factor. Converting a calendar separation to such a change requires expansion information. During material acceleration, a later endpoint obeys 1−o₂/o₁<H_m(o₁)Δτ by integrating the growing material expansion speed. With photon redshifts and coincident endpoints use eᵢ=oᵢ/(1+zᵢ) jointly; the fixed-emission numerical threshold does not apply when these eᵢ move. [Synthetic unequal-epoch replay](../experiments/unequal_epochs.py)

## How much Einstein dynamics is needed?

For metrics sharing homogeneous spatial slices and scale factor, let T=1/(aH_T) and M=1/(aH_m) be the path integrands in x, with the tensor proper time defining H_T. Then dln T/dx=q_T and dln M/dx=q_m. This is kinematics. The distance is radial comoving arc length along an identified path; on curved slices its transverse angular-diameter counterpart requires the curvature-dependent mapping.

Suppose q_T≥q₀≥0 while q_m<0 throughout. For common reception define Lᵢ=ln(o/eᵢ) and Vᵢ=(1−exp(−q₀Lᵢ))/q₀, with Vᵢ=Lᵢ at zero. Since T exp(−q₀x) is nondecreasing, its weighted average with weight exp(q₀x) is smaller or equal on the longer path than the shorter. The tensor path ratio is at most V₁/V₂. The material path ratio strictly exceeds L₁/L₂. The fractional mismatch thus has sharp class infimum

    (L₁V₂−L₂V₁)/(L₁V₂+L₂V₁).

Positive q₀ gives a positive floor. At q₀=0 the strict sign test survives but its precision floor vanishes. Taking q_T=q₀ and q_m=−ε jointly approaches the bound with a single normalization. For example flat Einstein gravity and a canonical scalar on an exponential potential can realize H_T=H₀a^(−1−q₀), dφ/dln a=√(2(1+q₀))M_Pl and V(φ)=(2−q₀)M_Pl²H_T². Direct substitution into Friedmann and scalar conservation verifies the solution; V≥0 for 0≤q₀≤2. A positive lapse b proportional to a^(−q₀−ε) gives the material history, with D reconstructed as before. This is joint achievability in a test-matter theory. [Primary power-law scalar solution](https://doi.org/10.1016/0370-2693(87)91011-2)

If one window strictly contains the other at both ends, the tensor history can instead make exact matching possible for *any* such two windows under only a lower bound on q_T. Increasing q_T in T=exp(q_T x) can make the outer-to-inner tensor ratio arbitrarily large owing to its late exclusive segment. A sufficiently rapidly decreasing M gives an arbitrarily large ratio through the early exclusive segment. Choose finite slopes giving the same ratio, then normalize M once. On two log-time windows symmetric about zero, T=exp(qx) and M=exp(−qx) already have exactly equal integrals for both. Two identified objects alone are insufficient to guarantee an obstruction.

## Two proposed second paths against GW170817

A distance and an optical discovery date cannot on their own identify the emission delay. For each candidate seek a secure association, a prompt photon marker and a source-lag interval supported independently of the propagation fit. Both audits below are retrospective.

- **GW231109_235456.** The targeted GW search reports a trials-adjusted false-alarm rate of about one per 12 years. GRB 231109A occurred 17 h 21 min *before* the GW trigger. The proposed optical transient AT2023xqy was first detected at 3σ about 1.1 days after the trigger and reached >5σ after 4.1 days. Its galaxy has z=0.0390, but an approximately two-week rise presents a kilonova interpretation problem. No associated prompt epoch or independently bounded source lag is supplied. [GW search v3](https://arxiv.org/html/2509.09741v3) · [Fermi trigger](https://gcn.nasa.gov/circulars/34974) · [Optical follow-up](https://arxiv.org/html/2509.14124v1) · [Light-curve test](https://arxiv.org/abs/2510.22290v2)
- **S250818k.** The LVK online false-alarm rate was about one per five months. Fermi GBM found no candidate in its ±30-second targeted search, with 51% sky-probability coverage. The earliest listed ZTF detection of SN2025ulz was about 3 h 11 min later. Spectroscopy gives a host z≈0.0848 for the optical transient. A proposed association is conditional; ENGRAVE favors an unrelated Type IIb supernova. Neither interpretation supplies a measured prompt flight residual. [LVK](https://gcn.nasa.gov/circulars/41437) · [GBM](https://gcn.nasa.gov/circulars/41441) · [Host redshift](https://gcn.nasa.gov/circulars/41436) · [Proposed association](https://doi.org/10.3847/2041-8213/ae2000) · [ENGRAVE v2](https://arxiv.org/abs/2605.02639v2)

Neither candidate enters a combined statistic. A secure second association with an independent emission-lag interval, redshift, calibrated endpoint dates and comparable paths would permit an empirical test. The rejection concerns these transfers only.
