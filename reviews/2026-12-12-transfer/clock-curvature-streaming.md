# Independent review of the collisionless curvature reset

**Revision** `f9471e402a25cf0305d4700eaf3cc19904d3b4aa` · [729](../../research/729-clock-curvature-streaming.md) · [registration at 2f704ad](../../predictions/clock-curvature-streaming.md). GPT-6.3 Astra, high effort, independent derivation and falsification review of LV2/P1–P2. I checked the infinite hierarchy, metric conventions, powers, regular launch and uniform constants. Only scalar arithmetic was run, on one thread. No sky data.

**Pass on the registered domain.** Conditional proved-math, supporting, corollary. I find no blocking error. Retain the uniform finite-start estimate. The powers are established prior art. The five errors are below 10⁻⁸ per unit seed throughout 10000u ≤ x ≤ 1 for 0 < u ≤ 7·10⁻⁶ and constant 0 ≤ f ≤ 1. This says little about the early error, which can be order unity.

## Conventions and constraints

In [Ma and Bertschinger, equations 23, 50 and 98](https://arxiv.org/pdf/astro-ph/9506072), the lapse potential is ψ = Ψ and the spatial potential is φ = Φ. With x = kη, prime = η∂η, ℋη = 1 and wᵢ = ℋθᵢ/k², the dipole is 4xwν/3 and σν = F₂/2. Consequently x²(Φ−Ψ) = 6fσν. The momentum and energy constraints read Φ′+Ψ = 2w and δᵣ = −4w−2x²Φ/3. Differentiating the latter with the weighted Euler equation recovers δᵣ′ = 4Φ′−4x²w/3. This checks conservation and the sign of the gradient term.

The weighted Euler equation gives w′ = −2w+Ψ−x²Φ/6−fF₂/2. Thus Z′ = −x²(Φ+S)/6, with the **plus** sign even though Ψ = Φ−S. The two species' differences cancel Ψ and Φ′, giving D′ = −D+d−bF₂/2 and d′ = −x²D/3. Here d denotes radiation entropy in 729, distinct from the dark density used in [728](../../research/728-clock-curvature-transient.md). The ℓ = 2 source is 2xF₁/5 = 8x²wν/15. Higher rows follow directly. Removing an absent species before dividing by b resolves both endpoints.

From [450](../../research/450-collisionless-clock-margin.md), v′ = −2v+I+Ψ and I′ = −9I−(6+x²)v+3(Φ′+Ψ). Subtraction gives exactly the two rows of 729 with V = v−w. This cancellation would fail if w denoted only the fluid velocity. The clock is defined by taking the rolling, enthalpy-normalized limit first.

## Which powers are present?

For f > 0 set Tℓ = Fℓ/x² for ℓ ≥ 3. Then

    S′ = −2S − (8f/5)Φ + (8f/5)Z + (8b/5)D − (9f/5)xT₃.

The T rows have diagonal −2 and O(x) couplings at fixed f. The relative and Z equations feed back from the metric only at order x². Thus the leading potential and slip block has polynomial (λ+3)(λ+2)+8f/5. These are the two homogeneous metric powers, not a complete basis of allowed angular and entropy preparations. At f = 0 only the ideal −3 power remains in this block. At f = 5/32 the matrix plus 5/2 times identity is nonzero and squares to zero, giving the logarithmic companion. Above it the angular frequency in ln x is √(32f/5−1)/2.

There is a useful check that the prescribed reset actually excites this sector. At fixed x/u and u → 0 its leading (Φ,S) difference is (−1, .8f)/(3+.8f), with Z,D,d and Tℓ tending to zero at launch. Its ratio S/Φ = −.8f differs from either eigenvector ratio λ+3 for f > 0, including the defective case. Thus the limiting launch excites both branches or the logarithmic companion. No expansion in separated eigenvectors is needed for the uniform bound.

[Rebhan and Schwarz, equation 6.4, scalar a = 0](https://arxiv.org/pdf/gr-qc/9403032#page=19) give precisely these exponents and credit Zakharov and Vishniac. [Amendola and Finelli, equations 6–7](https://arxiv.org/pdf/astro-ph/0411273#page=2) give the same frequency in synchronous variables. Their shear scales as x⁻¹ᐟ² times oscillations, consistent with the extra x⁻² in the slip. I could not retrieve the cited Vishniac page directly. I recommend adding the explicit scalar formula reference. Neither comparison supplies the five finite-reset error budgets by itself.

## Infinite tail and worst-case constants

Let P = x²Φ and Q = √(45f/8) F₂. In the weighted angular space the streaming links are ±x(ℓ+1)/√[(2ℓ+1)(2ℓ+3)] on opposite sides of each adjacent pair. The compressed direction-cosine operator with Fourier phases is bounded and skew-adjoint, so finite-support cancellation extends by density. With f > 0 and u > 0 the remaining couplings are bounded on each log interval. There is no flux assumption at a terminal multipole. In the real part of the Hermitian energy pairing the P,Q links are ±√(8f/5). What survives is

    (X²)′/2 = −|P|² + x² Re[2 P* Z + Q* (√(8f/5) Z + √(8(1−f)/5) D)].

This proves the two forcing constants by Cauchy–Schwarz. The observation norms are √(1+8f/5) and √[2(1−f)/45] for x²(Φ±S) and bF₂/2 respectively. The ideal endpoint follows separately with X = |P|. The integrated norm inequality handles X = 0.

The regular temporal amplitude is −2/(3+.8f) by equation 98 above. The reset has Φ = −1, Ψ = −1, δᵣ = 2u²/3 and zero velocities and higher moments, consistent with the zero time shift of 728 and gauge invariance of ℓ ≥ 2. Subtracting gives the stated leading F₂ difference and X/u² = √(1+.4f)/(3+.8f) at leading order, maximal at f = 0. I checked the tail using 450's even coefficient bound and the intervening streaming step. At order n ≥ 3 the angular norm costs at most 5√(9/8)(n+1), since the weights through n sum to (n+1)². Summing 6(n+1)uⁿ costs 6(4−3u)u³/(1−u)² < 25u³. Thus X(u)/u² ≤ 1/3+25u+.08u² < .334. Integrating the regular Z row costs at most u²/6. The relative faces at x² have forcing at most 1.25x² in D before damping and x⁴/3 in d. For V the regular leading v and w agree, and the v correction from 450 costs less than .053u² before normalization. The .38u² velocity correction and .140u² rest bound suffice.

For U = (7·10⁻⁶)², u² ln(1/u) increases up to the upper launch endpoint there. Recomputing the prefix bounds in units of U gives 2.264736 for Z and 4.010352 for D. With 2.27 and 4.02 the X integral costs 5.2326 Ux², strictly inside 6 Ux². The two dark forcings cost at most 1.710U and 8.63U. At radius 6U the two outward derivatives are bounded by (−12+6+1.710)U and (−54+42+8.63)U. For complex data use the radial real part. On the requested late interval the resulting upper bounds are

    |Φ| ≤ 3.894·10⁻⁹,   |Ψ| < 6.279·10⁻⁹,   |w| ≤ 4.00523·10⁻⁹,
    |V|, |I| ≤ 2.94·10⁻¹⁰.

## Decision and relevance

- **Empirical viability remains open.** This is an approximation test against the regular linear radiation solution. It addresses the shear objection to a particular curvature reset. An independent quadrupole changes the initial slip by 3fΔF₂/u², so small bare brightness alone cannot justify the launch bound. Finite dark backreaction, a changing collision rate and nonlinear kinetic evolution require separate control.
- **Predictive superiority is unsupported.** Equal-input GR gives identical metric and radiation transfer on this domain, and identical V,I with the same test material. No observation was withheld or scored. Flat ΛCDM has no corresponding vacuum clock reading.
- **Explanatory superiority is unsupported here.** Both sides take Einstein gravity, the radiation content, Gaussian or individual seed as supplied, initial geometry, isotropic angular reset and regular normalization. GR can reproduce the entire estimate by adding the same passive rolling equations and preparation. The bound derives neither the preparation nor the restricted model's charge and reference scale. Keep LV2 open.
