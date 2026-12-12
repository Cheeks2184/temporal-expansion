# 629 · Ordinary massive particles suffice for exterior curvature dependence

**LV2/P3.** [Registration 3a1d10e](../predictions/clock-relic-support.md). Remove the switching interaction and reference fields of [574](574-clock-local-input.md). Use the original compact model on a finite flat torus, with a single minimally coupled Einstein–Vlasov species of mass m>0. The higher velocity moments of massive collisionless stress are standard, see [Nascimento](https://doi.org/10.1103/PhysRevD.104.083535). The question is whether one of them can feed the global multiplier when every initial stress component agrees.

## A compact radial redistribution

Use proper Cartesian coordinates at launch and E=√(m²+|q|²), v=|q|/E. Let b(x)≥0 be a smooth nonzero bump inside a proper ball. On an open momentum annulus choose a smooth nonnegative radial weight w of compact support, positive on a subinterval. Project E v⁴ orthogonally away from span{1,E,E v²} in the measure w d³q, calling the residual l. It is nonzero since E v⁴=E−2m²/E+m⁴/E³ and the span equals that of 1,E,1/E. Set

    f_±(x,q)=f₀(|q|) ± ε b(x) w(|q|) l(|q|).

Normalize the measure consistently in all moments and absorb units in ε. Choose smooth compact radial f₀ strictly positive on the weight support, smooth at zero. Both distributions are positive there for small enough ε>0 and nonnegative everywhere. The particle four-current and the entire stress tensor agree pointwise by orthogonality and isotropy. But with Δ denoting plus minus minus,

    U(x)=∫ E v⁴ Δf d³q=2ε b(x) ∫ w l² d³q,     ⟨U⟩>0.

Keep the homogeneous dark state including K<0, N₀>√A, charge and winding on the regular rolling branch. Use homogeneous normal expansion θ=3H>0 with 3M²H² equal to the total density, M the reduced Planck mass. The flat spatial metric and isotropic extrinsic curvature solve both constraints in either preparation. [516](516-compact-vlasov.md) applies on a common short interval with only finitely many massive shells. Delete the radiation block and its stress throughout that argument, with no limiting operation on its density. The pure gravitational and clock principal matrices are unchanged. The positive Friedmann root and strict speed margins persist. No compensation or additional matter clock is necessary.

## First different derivative

Use u=N₀(φ−φ₀) as in [247](247-delayed-ordinary-pressure.md). The initial spatial metric and lapse have no spatial gradients. The launch transport in covariant q is streaming with velocity q/E. In the trace of spatial stress its derivative integrates to zero by oddness. The instantaneous expansion changes the measure and energy as for a homogeneous redshift. Differentiating a⁻³∫ (|q|²/a²)/√(m²+|q|²/a²) f d³q at a=1 gives

    Δ(tr S)' = −5H Δ(tr S) + H U = H U,     Δρ' = 0.

The derivative of the momentum is also equal since the streaming term takes the divergence of equal stresses. Initially all dark and metric data and first derivatives agree. Raychaudhuri with R_nn=(ρ_total+tr S_total)/(2M²) gives

    Δθ = −H U u²/(4M²) + O(u³).

Indeed Δθ′ initially vanishes, and the differentiated lapse Laplacian vanishes because the initial lapse and its first derivative are common. The lapse equation of [231](231-uniform-winding-lifespan.md) then gives common lapse through second order, as k=∂_φ ln|K| depends algebraically on θ, N and the volume weights. The spatial metric likewise agrees through second order.

## Exterior readout

For h=A/N₀², the ratio of integrals in 231 now gives

    Δk/N₀ = −2h ⟨Δθ⟩ + O(u³),
    Δ ln|K| = h H ⟨U⟩ u³/(6M²) + O(u⁴).

Read R on a geodesic initially normal outside the support at elapsed proper time τ, before light contact. For each multiplier history separately the exterior agrees with its homogeneous prescribed-coefficient development by local domain of dependence. Its initial distribution is f₀. In particular Δθ there is O(u³). Using the exact dark conservation and pressure identities in 247, Δ ln ρ_dark=O(u⁴) and Δ ln|p_dark|=2Δ ln|K|+O(u⁴). Conversion to proper time differs between solutions only at order four. The exterior particle density and pressure depend on local redshift and agree through cubic order. Thus with p₀<0 the launch dark pressure,

    ΔR_ext(τ) = −p₀ h H ⟨U⟩ τ³/M⁴ + O(τ⁴) > 0

for sufficiently small positive τ. This is a finite initial-data difference, with no linearization in ε. A fixed localized numerator dilutes inversely with proper box volume. With m=0 the extra weight collapses to E. In fact isotropic redistributions with identical energy per direction then transport identically in the stress sector since the null trajectories and fractional redshift are energy independent. This argument does not cover general angular changes.

**Judgments.** Conditional proved-math supporting corollary with [independent review](../reviews/2026-12-12-transfer/clock-relic-support.md). A local GR scalar with a common prescribed coefficient and the same massive matter yields exactly zero exterior difference before contact. The compact feedback has a distinct local support cost even without specially coupled material. The prescribed distributions can differ in their earlier history. There is no demonstrated transmitter, detector sensitivity, relic-production law, empirical exclusion or advantage over ΛCDM. An equivalent globally restricted GR representation shares the same dependence.
