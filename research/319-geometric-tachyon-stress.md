# Does the geometric tachyon of a probe brane supply the rolling stress?

**LV1/D47.** A D-brane moving on a circle transverse to coincident NS5 branes supplies a positive tension that depends on a physical internal position. The geometric field redefinition and DBI action determine both its clock speed and stress. This addresses the missing material origin more directly than choosing a tension by fitting an expansion history. The [registered test](../ROADMAP.md) at c696dc0 allows an arbitrary conversion to four-dimensional units. Ask whether the resulting homogeneous stress and rest-frame sound speed agree with the restricted material on any open expansion interval. [Kutasov, Eqs. 2.8–2.13](https://arxiv.org/pdf/hep-th/0408073v1)

## Derive the implied expansion rate in ordinary proper time

Use the leading single-probe action with the other transverse coordinates at their stationary locus, and vanishing worldvolume gauge field and external Ramond–Ramond potentials. In the near-fivebrane limit the harmonic function on the circle is proportional to the inverse squared sine of half the angular position. Integrating its square root defines a field ψ with dimensions of time. The position-dependent tension becomes T(ψ)=T₀ sech[(ψ−ψ₀)/ℓ], with ℓ=√(kα′) before any constant change of units and k the integer fivebrane number. Grant fixed compactification moduli and a minimal coupling of this action to a four-dimensional Einstein metric. Bulk backreaction, evolving moduli and probe-induced Ramond–Ramond fields would require further stress terms. The derivation of the probe action in the source uses a prescribed background and does not provide this Friedmann completion.

For a homogeneous history let y=1−ψ̇². Variation of −T√(1+g⁻¹(dψ,dψ)) gives p=−T√y, ρ=T/√y and the short-wavelength rest-frame speed cₛ²=y. The identity cₛ²=−w therefore holds without a cosmological fit. In the [restricted law](131-induced-volume.md), for positive constants ρ★ and aₜ and 0<y<1,

    y=1/[1+(a/aₜ)⁶],      ρ=ρ★√y,      T=ρ★ y,
    ẏ=−6Hy(1−y),          |ψ̇|=√(1−y).

The kinetic normalization fixes this clock coordinate up to sign and origin once ordinary proper time is chosen. A position redefinition must transform the kinetic coefficient as well. Squaring d ln T/dt=(T′/T)ψ̇ on an open rolling interval, where T′²/T²=[1−(T/T₀)²]/ℓ², yields a necessary expansion rate,

    H² = [1−c² y²]/[36ℓ²(1−y)],       c=ρ★/T₀>0.

This allows the maximum tension to exceed the tension reached on the tested interval. Neither the origin of ψ nor an initial velocity adjustment changes this relation once the full stress is matched.

## Test the Einstein constraint on an open interval

Write D and R for the ordinary dust and radiation densities at a=aₜ. In a flat universe with constant vacuum density Λ (in energy-density units), the same Einstein constraint would require

    3M_Pl² H² = Λ + ρ★√y + D√[y/(1−y)] + R[y/(1−y)]^(2/3).

These two analytic functions of y on (0,1) would have to agree identically if they agreed on any open subinterval. Compare their expansions at small positive y as a test of functional identity. The necessary geometric rate is a constant plus O(y). The Friedmann rate has a term (ρ★+D)√y/(3M_Pl²) with strictly positive coefficient for any physical D≥0. No constant Λ, nonnegative radiation, brane width or amplitude removes it. This is a finite-interval obstruction within the named effective actions. It uses analytic continuation of functions, and requires no physical extrapolation of the probe into a strongly coupled fivebrane core. An extra stress reconstructed from their difference would introduce an independent input.

## Which tail could pass a different microscopic test?

Set Λ=0 and assume the regular expanding restricted solution continues with a³ρ_total→B∞>0 finite. Then a³/t²→3B∞/(4M_Pl²), |ψ|/t→1 on an eventual monotone branch, and T=ρ★y requires

    lim[|ψ|→∞] |ψ|⁴ T(ψ) = ρ★ aₜ⁶ [4 M_Pl²/(3 B∞)]².

A candidate geometric tension therefore needs an inverse fourth-power tail in the canonical DBI position to match this regime. The coefficient changes with the independently supplied dust abundance. Matching an exponent alone gives neither the rolling law nor the response to ordinary matter. A fixed positive vacuum would change this expansion history. The displayed limit is a property of the target solution under the stated future assumption.

**Judgments.** The probe genuinely explains the coincidence of −w and the sound speed for its own stress. Conventional Einstein gravity with the same DBI field obtains it at the same cost. The specific sech material fails the joint restricted history test even before a perturbation analysis or a cosmological fit. This gives no observational exclusion of the brane theory or of the phenomenological κ=2 model. Shared inputs include the fivebrane stack and charge, circle, string units and coupling, probe tension and embedding, frozen moduli, initial state, ordinary-matter metric and vacuum matching. An alternative warped-brane realization must retain every source of energy, including form-field couplings in its dimensional reduction. A sound-cone match alone leaves out this stress test.

**A throat with the right exponent.** The [independent referee](../reviews/2026-12-09-transfer/geometric-tachyon-stress.md) finds that a radial D3 in the AdS throat has precisely the inverse-fourth DBI tension. In the specified reduced Einstein action the RR term adds U=±T to the pressure and −U to the density, giving p+cₛ²ρ=(1−y)U for either orientation. Even if a further physical mechanism cancels U, an exact pure inverse fourth power gives H² proportional to √y/(1−y). Multiplying by 1−y and taking the analytic limit y→1 shows incompatibility with the registered dust, radiation, vacuum and rolling density on any open interval. A deformed throat would have to account for the dependence of the late coefficient on ordinary dust and the net additive pressure. [Silverstein and Tong](https://arxiv.org/abs/hep-th/0310221v3)

[Note 129](129-spectator-family.md) already gives a local rank obstruction for a fixed regular minimally coupled single-scalar action across a continuous family of dust abundances. The result here tests a *single* history for each of two concrete tensions and identifies the required dimensionful tail coefficient. A future test across two histories should identify a source with an independent response to the spectator or a demonstrably different state branch.
