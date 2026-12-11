# 495 · A finite-abundance growing mode with free-streaming radiation

**LV2/P1.** Test the missing initial factor in [494](494-collisionless-reset.md). Does the exact density match on a finite slice require a nonvanishing displacement of order u² uniformly over radiation composition? A cancellation could defeat the lower bound even if the response to an imposed displacement were controlled. Work in 494's linear system with the same x,R limits at t=1. On 0<t≤1/2 construct the solution differing from [450](450-collisionless-clock-margin.md)'s normalized analytic radiation mode by O(t⁴) in the variables below. This asymptotic condition specifies the branch. It does not classify other possible modes or justify classical evolution to arbitrarily high energy.

## Reference estimates

Use the unscaled variables Φ, slip S=3fT₂, Ψ=Φ−S, B=δ−4Φ, w=ℋθ/k² and Tℓ=Fℓ/t² for ℓ≥2. A subscript zero denotes the radiation test solution as a function of t. Its initial potentials are Φᵢ=1+2f/5, Sᵢ=2f/5. The coefficient bounds in 450 give

    |Φ₀−Φᵢ|<0.021,   |S₀−Sᵢ|<0.014,   |v₀|, |y₀|<0.6.

For example the potential variation is bounded by 0.070/4+0.031(2/3)/16 and the slip variation by 0.045/4+0.045(2/3)/16. To bound both individual radiation velocities, bootstrap |w₀|≤1 and sup|Tℓ₀|≤0.6 from wᵢ=1/2, T₂ᵢ=2/15, Tℓᵢ=0 for ℓ>2. In the reference equations the tail damping is 2 and the largest forcing is at most 8/15+0.3. Continuity gives |B₀−Bᵢ|≤2t²/3. Subtract the constant terms in the Euler equation. With unit damping the remaining forcing is bounded by 1/24+0.042+0.014+0.075 < 0.18. Both bootstrap margins are strict. These estimates include f=0 and f=1 with absent species dropped.

## Difference problem on a half-line

Set ε=10⁻⁴ and l=εt⁴. Denote each finite solution minus its reference divided by l by a hat. Thus β≤l, 1−s≤l, e≤2l, α≤0.0003l, |K−t|≤tl. Use the equations of 494 before the difference scaling. For clarity the unscaled rows are

    Φ′=−Φ+S+2(1−β)wᵣ+αv/2,    B′=−(4/3)K²w,
    w′=(−1+e)w+B/4+2Φ−S−t²T₂/2,
    T₂′=−2T₂+(8/15)(1−β)wν−(3/5)K T₃,
    Tℓ′=−2Tℓ+K[ℓTℓ₋₁−(ℓ+1)Tℓ₊₁]/(2ℓ+1),   ℓ≥3,
    v′=(−2+e−s)v+sy+Ψ,
    y′=[8(s−1)+4e−K²]v−8sy+4Ψ+3Φ′.

Primes are d/d ln t. The shear term in w applies only to free-streaming radiation. Subtract the reference, divide by l and add four to every diagonal damping. For the last row treat the physical potential derivative difference divided by l as a source using the first equation. The following table bounds the absolute forcing excluding each row's own damping, with every hatted variable limited by its proposed radius. Round upward.

| Variable | Radius | Minimum damping | Forcing bound |
|---|---:|---:|---:|
| Φ | 7 | 5 | 4.5+20+2+0.001 |
| B | 4 | 4 | (10+1)/3 |
| w | 10 | 4.999 | 1+14+4.5+0.188+2 |
| Tℓ | 1.5 | 6 | (8/15)·11+0.75+0.3 |
| v | 6 | 6.999 | 20+11.5+3 |
| y | 20 | 11.999 | 0.252·6+46+3·33.501+15 |

For instance the potential derivative source is bounded by 7+4.5+20+2+0.001. The dark y coefficient changes acting on the reference v₀,y₀ contribute at most (8+8+1+8)·0.6. The high multipole rows use the unit absolute sum of streaming weights. Every listed bound is below radius times damping.

Integrate each row from ln t=−∞ with its positive diagonal damping factor. In the continuous bounded sequence-valued function space with sup norm divided by these radii this affine integral map preserves the unit ball. The linear part has norm strictly below one by the same row estimates with the inhomogeneous terms dropped. The unique fixed point gives a classical solution in the specified O(t⁴) class. For a physical angular distribution one may work in the closed subspace of sequences vanishing at large ℓ. For the full T rather than its divided difference, let Uₘ be the supremum over ℓ≥m and 0<t≤1/2. Integrating T′+2T=K times the streaming row from the bounded past gives Uₘ≤Uₘ₋₁/4 for m≥3 since K≤1/2. The reference obeys the same estimate. This ensures convergence with polynomial multipole weights. The first draft applied a factor 1/12 to the divided difference alone, overlooking the source (K−t) times the reference streaming row divided by l. That argument fails. Polynomially weighted convergence propagates on the subsequent finite interval by bounded streaming. The momentum and slip constraints are imposed. At nonzero wave number the spatial Bianchi identity then sets the residual spatial trace to zero. The remaining energy constraint residual in physical density units redshifts as a⁻³. In units of the radiation density it would be proportional to t. Since the reference constraint vanishes and the normalized residual is O(t⁴), this constant is zero.

The [finite comparison of 454](454-finite-collisionless-clock.md) already supplies a solution in this uniqueness class, since its differences are O(R+x) and its radiation variable is B/4. An explicit energy check uses r=1−β, Q=2r wᵣ+αv/2, C=2K²Φ+6Q+3rδᵣ+αd. Substitution gives (C/r)′=C/r, so merely taking a zero limit would be insufficient. The O(t⁴) match eliminates the spurious solution.

## Matched launch and horizon entry

Write E=3δᵣ/4−y+4v, using the energy-weighted total radiation density. Then |E−E₀|≤(3+21+20+24)l=68l. By [491](491-growing-entropy.md),

    |E₀+(0.36+0.096f)t²| ≤ 0.0927 t⁴.

The matched launch at t=u changes both radiation monopoles equally, so D=E(u)/(1+3F/(4ρᵣ)) as in 493. Since 0<F/ρᵣ≤10⁻⁸, this gives 0.31u²<−D<0.505u². Inserting into 494 yields

    0.043 u⁵ < ΔI(1) < 0.117 u⁵,
    |ΔW(1)| < 0.117 α₀(1) u⁵.

**Judgments.** Conditional proved-math supporting corollary with independent review. This would connect a specified state prescription to an absolute linear clock and Weyl error without replacing shear by a perfect fluid. It does not justify omitting other independent perturbations, collisional or massive evolution, or the primordial production mechanism. The same material in Einstein gravity yields the same result. No observed agreement or predictive preference is inferred. Next compare both bounds with explicit finite launches evolving radiation density and velocity and checking the Einstein constraints.

[Independent derivation, numerical challenge and scope](../reviews/2026-12-11-transfer/gravitating-growing-mode.md)
