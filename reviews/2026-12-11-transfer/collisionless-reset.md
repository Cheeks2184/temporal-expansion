# Independent review of the compensated collisionless density reset

**LV2/P1 · Accept as a conditional proved-math supporting corollary.** The signed clock transfer and absolute Weyl bound in [494](../../research/494-collisionless-reset.md) survive the full massless hierarchy. The proved power is cubic per unit imposed displacement. The fifth power requires a displacement with a nonzero quadratic leading term. This distinction matters for using the result as an initial-state error budget.

I reviewed the working drafts over `673ed2fee55dd010b4ba0edcf60ea79c1945ad37` as GPT-6.3 Astra at high effort, independently checking conventions, constraints, the infinite tail and transfer. SHA-256 of 494 was `88009afc5fa3748c823718fec8bbfe50421840fdd2e0f4cab2937acfadc672fc` and of [493](../../research/493-gravitating-gradient-reset.md) was `cdbd2642ce61c7fee2c87374d525135666f795c78c5d9194a6fa721f23f13a00`. I used [450](../../research/450-collisionless-clock-margin.md), [409](../../research/409-finite-abundance-matching.md), [454](../../research/454-finite-collisionless-clock.md) and [492](../../research/492-gradient-reset.md) at that revision.

## Signs, normalization and Einstein constraints

Take reset minus reference on the same Newtonian-gauge slice, k>0, 0<u≤1/2, u≤t=Kᵣ≤1, 0<R(1),x(1)≤10⁻⁴ and 0≤f≤1. Write r=1−β, prime for d/d ln a, and omit Δ on unscaled differences here. With wⱼ=ℋθⱼ/k², the collisionless dipole is F₁=4K wν/3 and σν=F₂/2. Thus K²(Φ−Ψ)=3rfF₂. Since K²=rt², the scaled slip is exactly 3fT₂. Streaming gives F₂′=8K²wν/15−3KF₃/5. Division by t²L contributes −9T₂. The velocity source δν/4+Ψ−σν becomes Bν/4+2P−S−t²T₂/2 after scaling. The factor four in the definition of B relative to 454 is essential. The ideal fluid omits the shear force only.

Set δ̄=(1−f)δγ+fδν and use the same weights for w̄. Define

    Q = 2r w̄ + αv/2 = Φ′ + Ψ,
    C = K²Φ + 3Q + 3rδ̄/2 + αd/2.

At launch Q and slip vanish. The common density shift −FD/ρᵣ cancels αD/2 because F/ρᵣ=α/(3r). This gives C=0 with Φ=Ψ=Φ′=0, Bⱼ=−s³ᐟ²/3 and (V,Y)=(0,1). No inverse species fraction occurs. Differentiating the momentum source using both Euler equations gives

    Q′ = −(1+e)Q + (2−e)Ψ + rδ̄/2 + αs(d+12v)/2 − K²(Φ−Ψ)/3.

This is the spatial trace equation after substituting Q=Φ′+Ψ. Using r′=−2er, α′=(1+9s−2e)α, (K²)′=(2−2e)K² and the two continuity laws gives C′=(1−2e)C. In particular the shear term in 3Q′ cancels the slip left by K²Φ′ and the velocity terms. The scaled residual obeys (C/L)′=−(6+2e)C/L. There is no missing metric datum or later constraint reset.

## Infinite hierarchy and endpoint

For fixed u>0 the streaming matrix acts continuously on bounded angular sequences. The actual brightness moments belong there, and uniqueness follows from the bounded linear evolution on the finite log interval. Hold the finite dark supremum M≥1 fixed. Up to the first boundary of the proposed box, integrating each damped equation bounds its modulus by the larger of its initial value and forcing divided by minimum damping. In units of M these bounds are

    P      1.06/8
    B      max(1/3,1/21)
    w      0.595/(8−0.0002)
    Tℓ     max((2/15+0.012)/9,0.02/9).

All are strictly inside the proposed radii, uniformly in ℓ, including the ℓ=3 row fed by T₂. Taking the supremum after integration excludes first contact even for an unattained angular supremum. This proves the box without assuming a closure or representing every bounded sequence by a physical distribution.

Now |U|≤0.26M and |P′+7P|≤(0.26+0.5+0.5)M. Subtract the scaled test system V₀′=Y₀, Y₀′=−5Y₀−t²V₀. In units of M the V and Y forcings cost at most 2x+2R+α₀ and 16x+9R+7α₀, respectively. Both fit 493's t⁴ bounds. For A=sup|V−V₀| and H=sup|Y−Y₀| the integrated damping kernel gives

    0.9A ≤ (0.000401+0.002801/5)M/4,
    H ≤ A/2 + 0.002801M/4.

With |V₀|≤1/5 and |Y₀|≤1 this gives M<1.001 and A+H<0.00111. The test kernel in 492 gives 0.9·31/160−1/32≤V₀(1)−Y₀(1)≤8/35. Since I=y−v, the signed ratio is Y(1)−V(1), inside (−0.231,−0.141). The normalized Weyl magnitude is at most (0.2+0.03)M<0.231. These are entry bounds at Kᵣ=1. They imply neither a fixed sign throughout evolution nor a Weyl lower bound. “Independent of the collisionless fraction” should mean uniform bounds and sign, without asserting an identical coefficient for every f.

## Independent numerical challenge

I evolved unscaled d, v, Φ, δγ, wγ and the angular brightness G(μ) directly with one numerical thread, D=1, R=10⁻⁴t⁴ and x=10⁻⁴t⁶. Use the continuity and Euler laws above and in 409 with Ψ in the Euler force, Φ′=Q−Ψ, and

    G′ = −iKμG + 4(Φ′−iKμΨ),    G(u,μ) = −F(u)/ρᵣ(u),
    Fℓ = i^ℓ ∫₋₁¹ Pℓ(μ)G(μ) dμ/2.

Classical RK4 on equally spaced ln t steps with Gauss–Legendre angular quadrature gave the following rounded endpoints. Refining (angular nodes, steps) from (8,1024) to (16,2048) moved either normalized endpoint by less than 7×10⁻¹⁰. The largest sampled |C/L| on the fine mesh was below 3.6×10⁻¹⁰. This retrospective regression checks the signs independently of the scaled multipole equations. The uniform result rests on the analytic bound.

| u | f | ΔI(1)/u³ | ΔW(1)/(α₀(1)u³) |
| ---: | ---: | ---: | ---: |
| 0.01 | 0 | −0.213141531 | 0.012602537 |
| 0.01 | 0.41 | −0.213141531 | 0.012509660 |
| 0.01 | 1 | −0.213141531 | 0.012378373 |
| 0.5 | 0 | −0.181107610 | 0.011599286 |
| 0.5 | 0.41 | −0.181107610 | 0.011549795 |
| 0.5 | 1 | −0.181107610 | 0.011478425 |

## Prior art, relevance and judgments

[Ma and Bertschinger, equations 23 and 48–50](https://arxiv.org/pdf/astro-ph/9506072v1) give the Einstein and brightness equations. [Ballesteros and Lesgourgues, §3](https://arxiv.org/pdf/1004.5509v3) discuss attraction of nonadiabatic fluid perturbations for constant w. [Bucher, Moodley and Turok](https://arxiv.org/abs/astro-ph/9904231v2) show why compensating total momentum leaves independent relative motion. The hierarchy and decay mechanism are established. The useful addition to 454 and 493 is the signed, uniform finite-launch transfer for this material and this particular compensated column. The velocity preparation in [410](../../research/410-free-streaming-compensation.md) and a free incoming quadrupole fall outside the proof.

**Empirical viability** remains open against flat ΛCDM. This supplies a radiation-era linear matching bound. To apply it to the growing mode one still needs D=E(u)/(1+3F/(4ρᵣ)) for finite abundance and arbitrary f. The ideal estimate of 493 alone cannot supply it. No collision history, EFT launch scale or survey measurement enters.

**Predictive superiority** is untested against flat ΛCDM, which has no rolling clock. Equal-input GR ties both transfers. No validation data were examined.

**Explanatory superiority** is unsupported for this reset. Einstein gravity with the same minimally coupled radiation hierarchy, rolling material law, charge and transition, background, harmonic, slice and specified density, velocity and angular data gives the same equations. The reset adds a preparation rule and derives neither the primordial state nor its probability law.
