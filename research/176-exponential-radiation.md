# 176. Can the late exponential distance optima extend into a radiation era?

**LV2 and LV3.** Both [distance-only exponential endpoints](174-exponential-distances.md) fail the [registered ideal-radiation screen](../predictions/exponential-radiation-transfer.md). The two best located endpoints and the original shared basin are reported separately. This concerns specific late states, each continued after adding an independently specified radiation density. It does not test the whole potential family. Hold the matter fraction, potential slope and present signed scalar speed fixed at the coordinates printed in note 174, absorb the small radiation fraction in V₀, and use flat GR with dust, ideal radiation and the scalar. Natural units and a₀=1 are understood. Ṽ denotes potential in present critical-density units.

| Calibration of the initial fit | Ωᵣ₀ | ρφ/ρᵣ at 10⁻⁴ | ρφ/ρᵣ at 10⁻⁹ | a³χ̇/(√6 M H₀) at 10⁻⁴ |
| --- | ---: | ---: | ---: | ---: |
| Original shared basin | .00006 | 4.830×10⁸ | 4.830×10¹⁸ | −.017023 |
| Original shared basin | .00009 | 3.214×10⁸ | 3.214×10¹⁸ | −.017008 |
| Original shared basin | .00012 | 2.406×10⁸ | 2.406×10¹⁸ | −.016993 |
| Lower shared basin | .00006 | 1.102×10⁹ | 1.102×10¹⁹ | +.025710 |
| Lower shared basin | .00009 | 7.353×10⁸ | 7.353×10¹⁸ | +.025725 |
| Lower shared basin | .00012 | 5.522×10⁸ | 5.522×10¹⁸ | +.025741 |
| Split | .00006 | 3.389×10⁸ | 3.389×10¹⁸ | +.014261 |
| Split | .00009 | 2.263×10⁸ | 2.263×10¹⁸ | +.014271 |
| Split | .00012 | 1.699×10⁸ | 1.699×10¹⁸ | +.014280 |

**Early kinetic domination for either momentum sign.** Both best located endpoints have positive past momentum. The higher shared basin gives a distinct negative-momentum example. [Independent continuation and fit correction](../reviews/2026-12-09-transfer/exponential-and-compact-lift.md) Use P=a³χ̇/(√6 M H₀) and E=H/H₀. The Klein–Gordon equation gives dP/d ln a=√(3/2) λa³Ṽ/E≥0. The kinetic-to-radiation ratio is P²/(Ωᵣ₀ a²). At d=10⁻⁴ a negative momentum implies |P(a)|≥|P(d)| for all smaller a. For positive P(d) bound the entire earlier impulse using E≥√Ωᵣ₀/a² and |d ln Ṽ/d ln a|≤√6 λ. For β=√6 λ<5 the total impulse up to d is at most B=√(3/2) λṼ(d)d⁵/[(5−β)√Ωᵣ₀]. Thus throughout 0<a≤d, |P(a)|≥max(0,−P(d),P(d)−B). Squaring this lower bound puts the kinetic component above radiation throughout the registered interval for all nine cases. There is no intervening crossing of unity. The bound uses the solution at d, and does not require an assumption about its behavior at the singular endpoint. The residual momentum is finite in these examples; its energy grows as a⁻⁶ toward the past.

**Controls and scope.** For Ωᵣ₀=.00009 the restricted scalar background density divided by radiation at 10⁻⁹ is 8.56×10⁻³³ (shared) and 8.06×10⁻³³ (split). The corresponding vacuum ratios are 7.71×10⁻³³ and 7.80×10⁻³³. At 10⁻⁴ each ratio is 10²⁰ times larger to the precision shown. The [script](../experiments/exponential_radiation.py) reports both epochs and all three radiation densities, tests both signs at λ=0 against the exact vacuum-plus-stiff solution, and tightens the ODE tolerance from 10⁻⁹ to 10⁻¹². The two benchmarks separate the ability to fit late distances from the ability to supply a radiation background. Neither establishes the absolute adequacy of nuclear yields, scalar fluctuations or a high-redshift transfer function. There is no new held-out score or explanatory saving. A fit using admissible early data can change the fair distance comparison. [Registered forward witness](../predictions/radiation-regular-distance-witness.md)
