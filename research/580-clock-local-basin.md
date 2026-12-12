# 580 · A finite preparation bound through today

**LV2/P1.** [Registration ca619c3](../predictions/clock-local-basin.md). Use the [local scalar](576-clock-local-tracker.md) from a=10⁻⁶ to 1 with supplied positive smooth spectator density S(n), 3≤−S′/S≤4, S(0)≥.1ρ⋆ for n=ln a. The reference H_b²=(S+D)/(3M²) uses exactly the same S as the physical background at each n. This includes separately conserved dust and radiation and allows intermediate equations of state. Keep 0<r≤.4. The [535](535-wigglez-growth-geometry.md) rolling value g(0)=.855119 corresponds to r≈.1694. This is an analytic sensitivity test, without a new fit. Compare [Gorini et al.](https://arxiv.org/abs/astro-ph/0504576) on stability of scalar trajectories.

## Exact logarithmic dynamics

Take y=ψ−n, w=ln(P/P_b), P_b=a³D√h with background functions at n. Write g,h without arguments below at **ψ**, V=ρ⋆g, λ=6√h H_b(ψ), ρ=√(V²+P²/a⁶), G=V²/ρ², Ω=ρ/(S(n)+ρ), E=−(ln H_b)′ at ψ. Restrict first to S defined on the enlarged field range, including offsets .04 beyond the two ends, with the same slope bounds. This extension is required to define the local action near its orbit. Use the [canonical equations](578-clock-local-asymptotic-data.md) to set

    A=ln[(P/a³ρ) H_b(ψ)/(√h H)],     B=ln[(a³ λ V²/(ρH))/(6g(n)P)].

Here P/a³ρ denotes P/(a³ρ). Then y′=exp(A)−1 and w′=6g(n)[exp(B)−1], with both exponents zero at the matched state. At fixed n,

    A_y=−E−3g+(6+3Ω)hG,             A_w=1−(1+Ω/2)(1−G),
    B_y=3−9h−E−6h(1−G)+3ΩhG,       B_w=−1−(1+Ω/2)(1−G).

These derivatives include the actual H response. In particular |A_w|≤1 and B_w≤−1 everywhere. Let b=max(|y|,|w|/2.5). Use upper right derivatives at ties. Each bound on a face follows by integrating these partials from the origin along the straight segment and multiplying by the face sign.

## Early contraction

For a≤.1 and b≤.04, h(ψ)<.000001 and S(ψ)/ρ⋆≥.1(.1 exp(.04))⁻³>88. Hence 1.48<E≤2, A_y≤−4.47 and |B_y|≤1.53. On the y face the signed A is ≤−1.97b. On the w face signed B is ≤−.97b. For either sign an inward exponent of size at least d gives an inward exponential change of at least 1−exp(−d). Using 1−exp(−d)≥d−d²/2 at the stated lower magnitudes, and g(n)>.999999, gives

    D⁺b ≤ −1.8 b.

Indeed the w face gives a coefficient at least 6(.999999)(.97−.97²×.04/2)/2.5>2.2. This closes the early bootstrap and gives b(.1)≤.04×10⁻⁹, where the argument of b here is a.

## Later growth allowance

For .1≤a≤1 bootstrap b≤.001. Then h<.29 and 0≤E≤2. On the y face signed A is at most (−3+12×.29+2.5)b=2.98b. Since 1−15h≤B_y≤3, its magnitude is at most 3.35. Signed B on the w face is at most .85b. The outward rates divided by b are therefore at most 2.98 exp(.00298) and 6×.85 exp(.00085)/2.5. Both are below 4. Consequently b≤.04×10⁻⁹×10⁴=4×10⁻⁷, closing this bootstrap as well. On the finite interval the box stays regular for each fixed r>0. No common positive lower bound on h as r→0 is used.

## Physical size

At fixed scale, ∂_y ln ρ=−6hG and ∂_w ln ρ=1−G. At early times (P/(a³V))²=r a⁶ exp(2w)[g(n)/g(ψ)]²≤1.23r a⁶, while h≤1.28r a⁶. Thus |ln(ρ/D)|≤11r a⁶ b. In particular the initial rectangle has fractional log density error at most .44r×10⁻³⁶. This small absolute energy range reflects the small available kinetic energy. It gives no guarantee for errors fixed independently of r and launch scale. Later |ln(ρ/D)|≤(6×.29+2.5)b. The common spectators imply |ln(H/H_b)|≤|ln(ρ/D)|/2. The bound stays below 10⁻⁶ on both intervals, passing .001. The large suppression at launch does not require subtracting rounded densities in a numerical integrator.

**Judgments.** Conditional proved-math supporting corollary. The [independent finite-launch check](../reviews/2026-12-12-transfer/clock-local-basin.md) confirms the bound with the stated enlarged spectator domain. The local model retains its supplied background to the stated homogeneous tolerance in this particular preparation box. The result requires the same spectator function, a regular two-derivative description, and initial alignment of field and momentum. It neither solves early strong coupling nor establishes a distribution of launch states, inhomogeneous transfer, or comparable survey likelihood. No independent scale or predictive superiority follows.
