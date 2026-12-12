# LV2/P3 · Independent review of the launch influx scale

GPT-6.3 Astra, high effort, 12 December 2026. I reviewed [679](../../research/679-clock-horizon-scale.md), its [inputs](../../data/clock-horizon-scale.md) and [calculation](../../experiments/clock_horizon_scale.py) at `e36b891af6c1ec74888d3ddc0b86d0ef1f63cf73` against the [registration](../../predictions/clock-horizon-scale.md) at `9ab75c2`. A different enthalpy normalization, a missed published lower endpoint or a threshold crossing would change the assessment.

**Accept as a conditional, computed, supporting corollary with minor presentation corrections.** Both logarithmic rates and the M87* supply comparison pass their registered sensitivity checks. Keep the Sgr A* supply check unscored. At four significant figures, round the M87* upper-mass exponent to 8.721×10⁻¹⁴, the Sgr A* central exponent to 4.714×10⁻¹⁷ and its upper-mass ratio to 4.211×10⁻¹². The draft rounds each up by one last digit. Replace “measured plasma supply” with “model-inferred plasma supply.”

## Source challenges

- [M87* VI](https://doi.org/10.3847/2041-8213/ab1141) gives (6.5 ± 0.2 statistical ± 0.7 systematic) billion solar masses. The registered linear stress gives 5.6–7.4 billion. [M87* VIII, Fig. 13](https://arxiv.org/pdf/2105.01173#page=17) gives about (3–20)×10⁻⁴ solar masses per year for the selected models after polarimetry, total intensity and jet-power cuts. The lower scale is appropriate for the specified test. It has no confidence-limit interpretation.
- [Sgr A* IV](https://doi.org/10.3847/2041-8213/ac6736) combines the calibrated angular gravitational radius with the maser distance. The central mass is 4.0 million solar masses with endpoints 3.4 and 5.1 million. [Sgr A* VIII, pp. 11–12](https://pure.hw.ac.uk/ws/portalfiles/portal/170710828/The_Event_Horizon_Telescope_Collaboration_2024_ApJL_964_L26.pdf#page=12) reports 5×10⁻⁹ solar masses per year and outflow power 4×10³⁸ erg/s for the aligned magnetically arrested model with spin 0.94, R_high = 160 and inclination 150°. Only one model passes all applied cuts with derotation, requiring at least 97% of the measured rotation measure to come from an external screen. Without derotation none passes. Even the selected model overpredicts variability.
- I found **no qualifying accretion interval in VIII**. The introduction's order-of-magnitude rate refers back to Paper V. The nearby 16th–84th percentiles on p. 11 concern magnetic field strength. Appendix A.1 compares magnetic states at given supply and Appendix F fixes the rate while changing the electron distribution. Neither provides a lower endpoint. A different sample or study would need its own prospective rule. At the largest Sgr A* mass a genuine lower supply above 2.106×10⁻¹⁸ solar masses per year would suffice for the leading coefficient at unit dark fraction. This is a required sensitivity, with no empirical lower bound inferred.

## Independent units and replay

[Babichev, Dokuchaev and Eroshenko, Eqs. (18), (35) and (39)](https://arxiv.org/pdf/astro-ph/0505618#page=9) give the stationary Chaplygin result with A = 4/g^(3/2) for g = α/ρ∞². Thus 4πAM²(ρ∞+p∞) reproduces [673](../../research/673-clock-horizon-flow.md) in geometric units. Small dark accretion also has [precedent in another mass and environmental regime](https://academic.oup.com/mnras/article/420/4/3298/973403). The useful addition is the registered scale check for [675](../../research/675-clock-horizon-rate.md) at this fitted endpoint.

I ran `python3 -B -m experiments.clock_horizon_scale` on one numerical thread and independently evaluated the SI mass flux with 45-digit decimal arithmetic. The [archive](../../data/induced-primary-fits.json) hash matches. Its refined induced h = 0.6716280741178966 and g = 0.8551193781814406 give H₀ = 2.17659835281×10⁻¹⁸ s⁻¹. With R = 2GM/c² and ρcrit = 3H₀²/(8πG) in kg/m³,

    Ṁ/Ω_d = 4πR² c ρcrit (1−g) / g^(3/2),
    λ/Ω_d = Ṁ/(Ω_d M H₀) = 6(GM/c³) H₀ (1−g) / g^(3/2).

The [nominal solar GM](https://arxiv.org/pdf/1510.07674#page=3) gives GM☉/c³ = 4.92549094764 μs. G cancels when dividing by the solar mass. I used 31,557,600 s per year. Values below are per unit Ω_d, with each plasma proxy held fixed across the mass stresses.

| Target and mass in M☉ | λ | Ṁ in M☉/yr | Ṁ / plasma proxy |
| --- | ---: | ---: | ---: |
| M87* 5.6×10⁹ | 6.599899×10⁻¹⁴ | 2.538678×10⁻¹⁴ | 8.462259×10⁻¹¹ |
| M87* 6.5×10⁹ | 7.660597×10⁻¹⁴ | 3.420253×10⁻¹⁴ | 1.140084×10⁻¹⁰ |
| M87* 7.4×10⁹ | 8.721295×10⁻¹⁴ | 4.432972×10⁻¹⁴ | 1.477657×10⁻¹⁰ |
| Sgr A* 3.4×10⁶ | 4.007081×10⁻¹⁷ | 9.358136×10⁻²¹ | 1.871627×10⁻¹² |
| Sgr A* 4.0×10⁶ | 4.714213×10⁻¹⁷ | 1.295244×10⁻²⁰ | 2.590487×10⁻¹² |
| Sgr A* 5.1×10⁶ | 6.010622×10⁻¹⁷ | 2.105581×10⁻²⁰ | 4.211161×10⁻¹² |

Both coefficients increase with mass, so the upper endpoints suffice. Ω_d = 1 is an algebraic envelope only. Positive dust is needed for the compact preparation. The exterior launch clock supplies d ln a = H₀ dt at that instant. The split attributes part of a marginal-sphere mass derivative to dark enthalpy on the same geometry. It cannot be integrated as a constant cosmic growth index. The compact relative remainder is asymptotic for fixed preparation and g. No uniform bound for actual Kerr environments follows.

## Judgments

- **Empirical viability remains open versus flat ΛCDM.** Plasma rest-mass transport and gravitational mass growth differ, even in sign when energy extraction matters. The mass and plasma estimates share data and simulation assumptions. Holding the proxy fixed supplies a scale comparison without a joint likelihood, a recalibration at each mass or a direct dark-flux measurement.
- **Predictive superiority is unestablished.** Λ contributes zero enthalpy. The prepared rolling branch gives a positive contribution. Neither predicts the EHT observables here, and the registered 1% sensitivities do not test a withheld mass history. A local scalar with identical stress and launch data ties exactly on this coefficient.
- **Explanatory superiority is unsupported.** Einstein gravity, minimal matter coupling, the exterior normalization, mass, fitted state and supplied infall profile suffice with the same local kinetic law and instantaneous coefficient. Compact winding, charge and the global multiplier do not select the profile or derive the plasma calibration. Retain the calculation as a check on scale, leaving P3 open pending a controlled preparation and an observable sensitive to the additional gravitational response.
