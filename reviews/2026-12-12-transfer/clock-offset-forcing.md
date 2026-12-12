# Independent review of note 591 at a77d6924e85cf4cfdd067c50baa183f1ec86208e

GPT-6.3 Astra, high effort. **LV2/P1 · Accept as conditional proved-math, supporting corollary.** I checked [591](../../research/591-clock-offset-forcing.md) against the [protocol at f66ff86](../../predictions/clock-offset-forcing.md). A wrong lapse source, loss of background ordering or a growth estimate increasing with wavenumber could invalidate the proposed margin. I find none. One prescribed longitudinal-gauge mode stays below .00167 of the guaranteed field radius against the .01 requirement on 10⁻¹⁰≤a≤10⁻⁶. P1 remains open.

## Independent action variation

In the [local action](../../research/576-clock-local-tracker.md) write α=1+Ψ for the lapse, γ for the spatial metric determinant, u=∂τY/α and F=1−u²+γⁱʲ∂ᵢY∂ⱼY. Dots denote ∂τ. Varying −α√γ V√F gives the momentum equation

    p = Vu/√F,
    ∂τ(√γ p) = ∂ᵢ(α√γ Vγⁱʲ∂ⱼY/√F) − α√γ V_Y√F.

With s=δu=Ż−vΨ, ρ=V/√G, p_b=ρv and λ=−V_Y/V, the perturbation is δp=ρs/G−p_b λZ. Since δ√γ/√γ=−3Φ, the linearized equation reads

    δṗ + 3Hδp − 3p_b Φ̇
      = ρ[−k²Z/a² + GλΨ + G(λ_Y−λ²)Z − vλs].

Using ṗ_b+3Hp_b=ρGλ and Ż=s+vΨ cancels the λ² and λs terms. The result is

    ṡ + [3H + ∂τ ln(ρ/G)]s
      = G[(λ_Y−k²/a²)Z + λΨ + 3vΦ̇].

Here ∂τ ln(ρ/G)=−3Hv²+2v(λ−3Hv). Conversion to U=s/H adds +ε_H U to U′. This recovers both first-order equations, including the positive growth term and the separate metric sources, without a Ψ′ bound or division by v. Z,U and S have units of time. At Ψ=Φ the second-order equation for Z has source (2λ−6Hv³)Φ+(4−3v²)vΦ̇ after normalizing the acceleration coefficient to one.

## Bounds and attempted counterexamples

* **Ordering.** At a=d, [589](../../research/589-clock-local-offset.md) gives t≥d and P/P_b≥1.196/g(d). In the enlarged box, (P/a³V)²≤r a⁶ exp(1.8)/g(t)². Thus [580](../../research/580-clock-local-basin.md) gives A_w>0 and B_y≥3−E−15h>0 on the required segments. Each zero face points inward or is tangent at the origin. With the upper bounds from 589 this proves ℓ≤t≤1.44ℓ, crucial for the mass and radius estimates.
* **Coefficients.** The larger velocity coefficient is bounded by max(2.404,exp(.9))/.99999<2.46. The dust-to-radiation ratio at t is ≤.0072 and the dark-to-radiation ratio ≤50000t⁴. The physical ratios obey the corresponding bounds at a. Conservation gives 1.99≤E,ε_H≤2. The coefficient of Sx⁴ in λ/H² is at most 6(1.004)(1.44)<8.68. Differentiating λ with dY/d ln t=√h/H_b gives λ_Y=6(3g−E)H_b², so 0≤M≤6(1.01)(1.004)²x⁴<6.11x⁴. The tachyonic sign matters at small k. Since v²<10⁻³⁴ and λ/H≤9√r ℓ³, D>0 and (ln GK²)′=2(ε_H−1)−2v(λ/H−3v)>0 for every k≠0.
* **Uniformity.** In the variables (Z,U/W) the symmetric off-diagonal entry is (μ+M)/(2W)≤√μ and the velocity diagonal is −D−W′/W≤0. This also bounds complex modes and holds almost everywhere across both continuous switches. The source norm is bounded by εSx⁴(2.5+16.5/W). Even at k→0, W≥.1 gives the initial √2 bound in units εS. Up to d the exponent is ≤1.77483 and the integrated source ≤3.93829 in those units, giving exp(1.77483)(√2+3.93829)<31.58. After d the comparison equilibrium for N/(εS) is (2.5+16.5/√6.2)/(5−√6.2)<3.64. With δq=√V Z and [590](../../research/590-clock-offset-interactions.md), the ratio is bounded by 33ε(ℓ/t)⁵/.198≤1/600.
* **Scope.** Set Ψ=Φ=0, s_initial=0 and |Z_initial|=εS_initial. Then k|Z_initial|/a_initial is unbounded over the permitted k already at launch. Thus no uniform control of the derivative expansion, or even a uniformly small nonlinear gradient, follows. The protocol bounds only Φ′, so a perturbatively small metric itself would also require fixing a small integration constant for Φ. The linear equation is insensitive to this constant. Neither qualification changes the registered field test.

## Prior art, relevance and judgments

[Singh, Jassal and Sharma, Eqs. (2.6), (3.1) and (3.12)](https://arxiv.org/pdf/1907.13309v3#page=6) give the equal-potential equation. Substituting the background acceleration reproduces the second-order source above. [Sergijenko and Novosyadlyj](https://arxiv.org/abs/0904.1583) study linear perturbations of reconstructed scalar and tachyon models. I found no corresponding finite-start, all-k field-radius guarantee for this displaced background in these works. Retain the quantitative application of a standard energy estimate. It addresses the long-wave growth risk left by the potential-curvature test in 590.

**Empirical viability.** The local preparation passes an internal field-excursion check. No measurement sets these initial amplitudes or forcing bounds here. A coupled metric solution, a physical spectrum and a controlled momentum band remain necessary for comparison with flat ΛCDM.

**Predictive superiority.** Equal-input GR with the same scalar gives identical forced evolution. No held-out advantage over flat ΛCDM follows. The displaced local orbit has no demonstrated transfer of this bound to the compact model.

**Explanatory superiority.** Unsupported. Both local descriptions supply Einstein gravity, dust and radiation, the same spectator-dependent square-root action and dark scales, one rolling field, the bounded past branch and displacement d, and the mode and metric inputs. Neither the preparation nor the forcing is derived. A vacuum term in flat ΛCDM needs no such scalar preparation.
