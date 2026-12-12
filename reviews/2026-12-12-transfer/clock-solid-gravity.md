# Independent review of 658–659 · Fixed-mode compression and gravity

**LV2/P2 · GPT-6.3 Astra, high effort · 2026-12-12.** I reviewed [658](../../research/658-clock-solid-fixed-mode.md) and [659](../../research/659-clock-solid-gravity.md) at `4ff04e29eecacececf2693909ea8097ce4f4fbd2` against their registrations, then checked the two corrected equations and the correction notice in 659 at `c3d9bbb`. The question is whether a fixed harmonic can amplify a relative number contrast by ten while satisfying all linear Einstein equations. A failure of constraint propagation or a growth rate confined to the diverging mass scale would defeat this argument. This is an analytic review without survey data.

**Disposition.** Accept 658. At the assigned revision 659 fails the momentum constraint test. The corrected note resolves the objection and I accept the conditional growth result with that correction. Both are supporting mathematical corollaries for this particular local replacement.

## Constraint objection and independent closure test

In cosmic time define D = M Ẋ − k²vQ/a² and R = Hḣ − 2k²η/a² − E/m². The sine amplitude of δTᵗ_i is −a²M Ẋ/k + kvQ, as stated. The momentum equation uses the comoving divergence of this mixed component. In [Ma and Bertschinger, eqs. 21–22](https://arxiv.org/pdf/astro-ph/9506072#page=10), η′ = aη̇ and δT^τ_i = δTᵗ_i/a for conformal time τ. Thus

    2m² k² η̇ = −a²D,
    Ṙ + 2HR = −2k²η̇/a² − D/m² = 0.

I obtained the second line directly from Raychaudhuri, the Friedmann derivative and energy conservation. At `4ff04e2` line 20 instead gives (a⁻² − 1)D/m² on the right of the residual equation. Even the prescribed data expose the error. D₀ vanishes but Ḋ₀ = −(k²/a₀²)(εM₀ − 4μ₀η₀) is strictly negative since η₀ = −a₀²M₀/(2m²k²). Normalizing a₀ to one only delays the drift on an expanding interval.

A separate check uses the spatial equations. Differentiate the corrected momentum constraint and use the label equation. The result is

    2m²(η̈ + 3Hη̇) = KS + bQ + Π + vQ̇ + 3HvQ = p₁ + Π.

This is precisely the traceless-minus-trace combination of the synchronous Einstein equations with the axial traceless stress convention in 659. It also checks the sign of the scalar momentum. The corrected note restores both the cosmic-time constraint and its scaled limit η_s = −a²W X_s/(2m²k²).

## Stress, gauge and singular limit

The perturbed label gradient minus half the metric increment has trace S and trace-free part (S − 3η)(k̂ᵢk̂ⱼ − δᵢⱼ/3). Its axial component times 2μ gives Π. Varying nU_n − U adds KS + (b − U_q)Q to the pressure, while varying U gives MS + U_q Q in the energy. The common kinetic term is vQ̇. With U_q = −3Hv these reproduce the stated stresses. Using Ṁ = −3H(M + K) + bv and the oscillator equation gives the printed energy balance, including D. Dust fixes the time slicing and the remaining spatial label choice removes the dust integration constant. Both number contrasts shift by the same amount under a time change, so their difference X is physical.

For 658, write Z₀ = 9H²A₀/v² + k²/a² − 3Ḣ. At fixed k on the stated compact interval,

    b²/Z₀ = A₀ / [1 + v²(k²/a² − 3Ḣ)/(9H²A₀)] = Wd + O(ε + v²).

The positive minimum of Wd is essential. Completing the square shifts Q/v by a bounded multiple of ξ in 658 or S in 659. A fixed positive addition to the slow energy therefore controls both Q/v and Q̇. The differentiated cross term cancels the potentially singular forcing times Q̇. The corrected η̇ adds only bounded slow coefficients. In either system the coefficient multiplying Q̈ after elimination and its first derivative are O(v), so integration by parts costs O(v) even for a free fast phase. The stated fixed-k slow convergence follows. In 659 the initial η differs from its limit by O(v²). A useful check on the scope is that p₁ initially tends to −4W₀/3 for the unit launch, while the limiting evolution uses −3g₀W₀. There is no pointwise pressure convergence at launch.

## Amplification and significance

In 658 the friction coefficient is (2 − 9g)H < 0. Starting from rest at unit displacement, the velocity cannot cross back through zero while displacement is positive. The positive kernel for ∂ₜ² − ω² then gives the claimed cosh lower bound. In corrected 659 the limiting axial pressure is −W(dS + 4η). In s time the trace source and the corrected η_s coefficient are O(k⁻²), and the initial metric is O(k⁻²) or zero. On the fixed s interval bounded evolution hence gives h, η = O(k⁻²), while X tends to cosh(√d₀ s). There is room between 12, 11 and 10 to choose a finite harmonic first and then sufficiently small positive v and ε at that harmonic. This establishes a gain for prepared linear entropy data. A uniform cutoff, an adiabatic excitation and a nonlinear growing solution would each need further evidence.

**Prior art and relevance.** [Battye and Moss, eqs. 34–35 and §II C](https://arxiv.org/pdf/astro-ph/0703744#page=6) give the elastic response with the opposite displacement convention. [Bean, Flanagan and Trodden, §IV](https://arxiv.org/pdf/0709.1128#page=8) analyze negative effective sound speed and the scale window of coupled matter. [Note 256](../../research/256-elastic-clock-cone.md) already gives the cold-solid threshold. The useful addition here is the fixed-harmonic limit retaining arbitrary bounded oscillator energy in 658 and a constraint-compatible dust comparison in 659. The mechanism is known. Keep the result as a limitation of the proposed realization, with no general no-go claim.

- **Empirical viability.** Open against flat ΛCDM. This relative entropy launch has no measured amplitude, transfer band or common physical cutoff. The compact rolling equations remain untested by this example.
- **Predictive superiority.** Unsupported. Tenfold gain is a registered internal test. There is no held-out observation, and vacuum Λ has no site contrast to seed.
- **Explanatory superiority.** Unsupported. Both accounts can use GR, dust and the same geometry and boundary data. The replacement additionally prescribes material labels and winding, a canonical scalar trajectory, reconstructed energy and locking functions, rigidity and relative initial data. Ordinary GR granted those same inputs reproduces the argument. It derives neither the rolling scales nor a vacuum prescription.
