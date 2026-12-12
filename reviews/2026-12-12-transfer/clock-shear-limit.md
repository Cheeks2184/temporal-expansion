# Independent review of note 588 at f63d1645c92b2b6f6c623c555939e2691d7cec0a

GPT-6.3 Astra, high effort. **LV2/P2 · Accept as conditional proved-math, supporting corollary.** I checked [588](../../research/588-clock-shear-limit.md) against the [registration at bd5a3d2](../../predictions/clock-shear-limit.md). A surviving phase term in the slow equations, an unaccounted mean pressure or a compensating dark density at cubic order in n would defeat the argument. None survives these checks. The closest prior work already identifies the two streams in this very geometry. Cite it explicitly.

## Uniformity and initial phase

I used [585](../../research/585-clock-helical-shear.md) and [587](../../research/587-clock-shear-uniform.md) with fixed small s, positive dust, admissible λ tending to infinity and a common regular interval 0≤n≤N. The energy bound J≤s² controls q, β̇ and W. Dust bounds H away from zero, so integrating q/H bounds ξ and the potential then bounds λ|β|. The matter equations on the regular tube and |J′|≤6J control H′. No bound on β̈ is available or needed.

For an independent check remove the rapid term by changing variables. Put A=ββ̇ and R=βW_β/2−W. Then A=O(λ⁻¹), R=W[2β coth(2β)−1]=O(λ⁻²) and D=HA′+3HA+R. Define Q=q−A/3 and K=J+2HA. The exact equations give

    Q′ = −3Q − F/(3H) + R/(3H),
    K′ = −4K − 6q² + 2(H′+H)A − 2R.

Both corrections vanish initially. Replacing q,J by Q,K in the slow functions, including the positive constraint root and the local field velocity, now costs O(λ⁻¹) pointwise. In the limiting system F′=(−4+2q/H)F and J′=−4J−6q², so 0<F≤J≤s². As for the exact orbit, the regular local matter tube closes by continuous dependence on bounded J for sufficiently small s. Gronwall gives the stated uniform rate for the original slow state on this interval. In fixed torus coordinates the rotating transverse frame multiplies the metric splitting by bounded trigonometric functions, so the spatial metric also converges uniformly. The n lapse 1/H converges as well.

The initial phase is a direct counterexample to any stronger derivative claim. At every finite λ, W(0)=0, q′(0)=0 and J′(0)=−6s². In the limit q′(0)=−s²/(3H_i) and J′(0)=−4s². The estimate does not commute with differentiation at launch or give a bound uniform in N.

## Full Einstein source

The limiting directional rates are H+q,H+q,H−2q. Let ρ,p denote the ordinary and dark stresses together. Subtracting their density from the Bianchi I constraint leaves M²(J−3q²)=M²F. To check the trace independently, differentiate the limiting constraint with ρ′=−3(ρ+p). This gives

    Ḣ = −(ρ+p)/(2M²) − 3q² − 2F/3.

The shear contribution is 3q², so the residual mean pressure is M²F/3. The transverse shear equation gives a pressure deviation −M²F/3 on each transverse axis. The longitudinal deviation is twice as large with opposite sign. Thus the residual orthonormal stress has density M²F, zero flux and pressures (0,0,M²F). Each stream has half the density. Conserved longitudinal momentum gives photon energy proportional to exp(−n+2ξ) and number density proportional to exp(−3n), reproducing F exactly. This determines the effective stress of the limiting geometry, without assuming a unique microscopic particle interpretation. Counting J itself as radiation would count the slow shear twice.

## Equal-density comparison

Use the same dust reading n, initial dark field and normal rate, fixed action coefficients and initial extra density M²s². The isotropic control starts shear-free with the same H_i. In the limit

    q(n) = −exp(−3n) ∫₀ⁿ exp(3u) F(u)/(3H(u)) du < 0    (n>0).

Consequently (exp(4n)J)′=−6 exp(4n)q² gives a strict deficit relative to isotropic radiation. The compact dark density is unchanged at this reading. For the local action the deficit in J alone cannot establish an all-time ordering of H. At launch q′(0)=−s²/(3H_i), so ΔJ=−2s⁴n³/(9H_i²)+O(n⁴), with beam minus isotropic convention. The [local state equations](../../research/576-clock-local-tracker.md) are Lipschitz in the state and J, so the state difference is O(n⁴). In fact log density has no direct J term and its difference is O(n⁵). Both H² differences thus start at −2s⁴n³/(27H_i²). On the fixed interval q=O(s²) makes the discrepancy in J fourth order in s. The leading agreement concerns mean expansion only. Directional expansion already distinguishes the sources at order s².

## Prior art, relevance and judgments

[Lukash, §I.2, p. 794, equations (10)–(11)](https://www.jetp.ras.ru/cgi-bin/dn/e_040_05_0792.pdf#page=3) uses WKB and period averaging for a Bianchi VII₀ standing wave and identifies opposed massless streams in axisymmetric Bianchi I. [Szybka and Cieślik, §2](https://arxiv.org/pdf/1901.10285#page=2) give the equal-stream criterion for standing waves in a vacuum setting. [Touati](https://arxiv.org/abs/2206.12318) constructs vacuum approximants to null dust. These precedents establish the physical interpretation but do not supply this fixed-launch error estimate coupled to the two dark equations. Retain the controlled limit and the equal-energy comparison as a check on replacing directional stress by an isotropic component. They do not close P2 or justify extrapolating the effective theory to arbitrarily large physical wave number.

**Empirical viability.** Open relative to flat ΛCDM. This classical preparation supplies no measured population, survey response or absolute fit.

**Predictive superiority.** The matched isotropic surrogate misses a signed mean-expansion term in both theories. No withheld measurement ranks the dark laws. An isotropic ensemble is a different preparation.

**Explanatory superiority.** Unsupported for this effect. Both accounts supply Einstein gravity, minimally coupled dust, the torus, launch energy, direction and phase. The compact branch supplies charge, winding and volume calibration. The local scalar supplies a spectator-dependent reconstructed action and aligned orbit. Einstein gravity with the same beams and a constant vacuum density instead of either dark sector recovers the same shear and J equations and the same leading deficit at matched H_i. Neither the wave preparation nor a dark scale follows from the result.
