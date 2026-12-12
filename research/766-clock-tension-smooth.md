# 766 · Smooth the multiplier law while retaining the late action

**LV2/P4.** [Protocol aaa4bdc](../predictions/clock-tension-smooth.md). The [abrupt release](765-clock-tension-ultraviolet.md) has a finite impulse even as the kinetic fraction becomes small. Test a smooth resolved alternative without changing the spatial label count. For smooth time-dependent masses on the three-torus see [Castelló Gomar et al.](https://arxiv.org/abs/1211.5176). The number criterion alone would allow divergent energy.

## A single bulk variation

Use the orientation, positive constants and regular clock sector of [761](761-clock-tension-release.md). Replace the dark Lagrangian by λZ−K(λ)P on 0<λ<λ_c. Set K=λ up to λ₀. Above it prescribe

    K′=1+exp(−1/t)/√(1−t),     t=(λ−λ₀)/(λ_c−λ₀),     λ₀<λ_c<Q/W.

Primes here differentiate in λ. K is positive, increasing, convex and smooth on the open domain, finite at the upper limit with diverging slope. The flat join is not real analytic. Ordinary stationarity gives Z=K′P. Invertible labels imply spatially constant λ on each connected clock leaf. With s=√(N²−A)/b, B=∫s dV, E=∫Nθs dV and D=∫N²s dV,

    W=K′B,     ρ=KN/(b²s),     p=−Ks/N,     Q=λW+J,     J=∫Aρ/N dV.

The positive label form K′s dV has the required volume, permitting [compatible maps](175-compact-scalar-lift.md) with free representative choice. As in [178](178-compact-pressure-response.md), conservation gives dB/dφ=2E+(D/A)d ln K/dφ. Hence

    dλ/dφ=−2K′E/[K″B+(K′)²D/(AK)].

The denominator stays positive even at the flat join. In fact differentiating J by the same lapse equation gives dJ/dφ=−KB d ln K/dφ=−W dλ/dφ. No division by K″ or new local clock pair is needed. This preserves a global response and supplies no general nonlinear existence theorem.

## Homogeneous selection and envelope

At proper volume V the squared total energy is

    (ρV)²=(Q−λW)²/A+K²V²/b².

Its stationary condition Wb²(Q−λW)=AKK′V² is precisely the homogeneous winding constraint after eliminating N. The derivative of this squared energy is negative at the lower limit and positive near the upper limit for every V>0. Its second derivative is at least 2W²/A. The unique minimum is smooth in V, tends to λ_c in multiplier value at zero volume, and equals the original λ=QWb²/(W²b²+AV²) when that value is at most λ₀. This happens for V≥V_m with AV_m²/(b²W²)=Q/(λ₀W)−1.

Since K≥λ the minimum is at least the unrestricted original minimum. For V<V_m the trial λ₀ gives exactly the earlier constant-tension energy. Thus [763's entire background bound](763-clock-tension-background.md) transfers at the same V_m, ordinary history and fixed drag convention. It costs a specified function, λ₀ and the cap λ_c, or equivalently a release ratio and a dimensionless width at fixed sector. They must be compatible with the supplied Q,W. The law replaces the separate inequality of 762. No new ordinary coupling or thermal surface enters.

## Energy convergence at fixed width

On a compact smooth prescribed expanding interval with V>0, the homogeneous u and c of 765 are strictly positive. The reconstructed T(ψ)=K(λ(φ))/b is smooth. Nonzero harmonics do not vary the leaf integrals to first order at fixed φ, so the linear fixed-metric comparison uses this prescribed history. With the same acoustic time and v as in 765, U and its first two derivatives are bounded. For large k set ω=√(k²+U), Φ_y=ω. Resolve (v,v_y) into the two columns (1,∓iω) exp(∓iΦ)/√(2ω). Their coefficients satisfy

    α_y=f exp(2iΦ)β,    β_y=f exp(−2iΦ)α,    f=ω_y/(2ω).

Starting at (1,0), both coefficients are bounded by exp(∫|f|dy). Here f and f_y are O(k⁻²). Integrating the second equation once by parts gives endpoint terms bounded by |fα/(2ω)| and an integral bounded by ∫|(fα/2ω)_y|dy. Thus β=O(k⁻³). Including the WKB amplitude derivative shifts each endpoint coefficient by O(k⁻³), and higher adiabatic frequency corrections starting at O(k⁻³) in ω preserve this order. The number and positive excitation energy tails per dyadic shell are at most O(k⁻³) and O(k⁻²), both summable. The constants depend on width and interval. This argument cannot exchange the sharp and ultraviolet limits.

**Judgments.** Conditional draft pending review. The modified action passes this continuum particle test and preserves the direct expansion comparison. Neither renormalized stress, interaction control, physical state preparation nor observational adequacy follows. A reconstructed scalar with the same history and comparison states reproduces the mode argument. Flat ΛCDM requires no release parameters. There is no predictive or explanatory advantage.
