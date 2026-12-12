# 729 · The reset transient with an infinite radiation hierarchy

**LV2/P1 and P2.** [Protocol 2f704ad](../predictions/clock-curvature-streaming.md). Retain [728](728-clock-curvature-transient.md)'s x,u,ζ=1, V,I and primes. Put fraction f of ideal radiation into massless collisionless particles at the initial surface, with identical fractional densities and vanishing velocities, shear and all higher multipoles. Keep that fraction fixed. This is a prescribed preparation. [Vishniac](https://adsabs.harvard.edu/pdf/1982ApJ...257..456V#page=14) already identifies the oscillatory threshold 5/32. Use [450](450-collisionless-clock-margin.md)'s multipoles and regular mode scaled by −1/(1.5+.4f), so Φ+w tends to −1. The question concerns the error of a specific finite reset.

## Difference system

In this note **all variables in the evolution inequalities denote reset minus regular**. Write w for the weighted radiation velocity, S=Φ−Ψ=3fF₂/x² and Z=Φ+w. Set b=√[f(1−f)], D=b(wν−wγ) and d=b(δν−δγ)/4. At a single-species endpoint use D=d=0. The constraints of 728 with Φ′+Ψ=2w, the Euler equations and the [streaming hierarchy](494-collisionless-reset.md) give

    Φ′=−3Φ+S+2Z,      Z′=−x²(Φ+S)/6,
    D′=−D+d−bF₂/2,    d′=−x²D/3,
    F₂′=(8/15)x²(w+(1−f)D/b)−3xF₃/5,
    Fℓ′=x[ℓFℓ₋₁−(ℓ+1)Fℓ₊₁]/(2ℓ+1),  ℓ≥3.

Omit the hierarchy for f=0 and omit the D term at f=1. In the leading homogeneous potential and slip sector at fixed Z,D and dropping x times the scaled octupole, the matrix has rows (−3,1) and (−8f/5,−2). Its powers are −5/2±√(1/4−8f/5). The proof below avoids division by the root difference, including at the repeated root. The slip degree is absent in a pure ideal fluid.

## Energy including the tail

Define

    X²=x⁴|Φ|²+(9f/8) Σ_{ℓ≥2}(2ℓ+1)|Fℓ|².

The adjacent streaming terms are skew in this norm. Equivalently compress multiplication by the direction cosine in the orthonormal Legendre basis to ℓ≥2, with the usual Fourier phases. This gives a bounded skew generator, without any terminal condition. The cross terms of x²Φ with F₂ cancel since (45f/8)(8/15)=3f. Discarding the remaining negative square gives

    D⁺X ≤ x²(2.37 |Z|+1.265 |D|),
    x²|Φ±S|≤√2.6 X,     b|F₂|/2≤.211 X.

The first coefficient rounds up √(4+1.6). The relative-velocity coefficient uses √(1−f)≤1. These estimates hold at zero by the integral norm inequality.

At launch Φ tends to −1/(3+.8f) in the difference and F₂/u² tends to (4/15)/(3+.8f). Thus X(u)/u² has leading value √(1+.4f)/(3+.8f)≤1/3. The following loose bounds suffice:

    X(u)≤.36u²,  |Z(u)|≤.3u²,  |D(u)|,|d(u)|,|V(u)|,|I(u)|≤u².

For detail, the regular Φ differs from its limit by less than .08x² up to u, and |Φ+S|<2 there by 450. Integrate the Z equation from zero for the regular mode, since the reset has Z=−1 initially. In its regular hierarchy the tail past ℓ=2 begins at order three. At each n≥3 each moment coefficient has magnitude below 5 and at most n+1 moments occur by 450's recurrence (the odd step divides the preceding streaming and metric coefficients by n). Hence the weighted tail norm including √(9f/8) beyond the leading quadratic term is at most Σ_{n≥3}6(n+1)xⁿ<25x³. This covers the F₂ correction too. In particular |F₂|≤x² there. Integrating the relative velocity and entropy equations from zero gives |D|,|d|≤x² by the outward derivative test. The regular w differs from its limit by less than .38x² using Z−Φ. The v and I coefficient bounds of 450 then give the last two inequalities. The reset itself has zero V,I,D,d.

## Uniform estimates through x=1

Put U=(7·10⁻⁶)². Bootstrap X≤.36u²+6Ux². Since u² ln(1/u)≤11.88U,

    sup |Z| ≤ [.3+.27(.36·11.88+3)]U < 2.27U,
    sup |D| ≤ U + sup |d| + .211·6.36U,
    sup |d| ≤ U + sup |D|/6.

Thus sup |D|<4.02U. Integrating X gives a coefficient of Ux² at most (2.37·2.27+1.265·4.02)/2<6, closing the bootstrap. All these suprema may be taken on the current prefix.

At x≥10000u the bound X/x²≤.36·10⁻⁸+6U gives |Φ|,|Ψ|<6.3·10⁻⁹ and |w|<4.1·10⁻⁹. The dark equations are

    V′=−2V+I+x²(Φ+S)/6,     I′=−9I−(6+x²)V−x²w.

In the first row the force costs below 1.72U and in the second below 8.64U throughout, using x²|w|≤x²|Z|+X. The box |V|,|I|≤6U is invariant by the two inward derivatives. This proves the five requested endpoint tests. The bound also applies between them. It does not bound a new independent initial quadrupole.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-curvature-streaming.md). Collisionless shear changes the transient powers while preserving the specified late linear accuracy. The input spectrum, vanishing angular moments and common long-wave normalization are supplied to both descriptions. Ordinary GR with the same radiation and initial jet gives the identical potential result. ΛCDM requires no dark reading. The nonlinear kinetic preparation, changing radiation content and verified sky response remain open. There is no predictive or explanatory preference.
